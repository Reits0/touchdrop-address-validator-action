#!/usr/bin/env python3
"""Validate UK, US, Australia, and Netherlands direct-mail postcard CSVs (required fields, domestic postcode patterns, duplicates)."""
import csv
import os
import re
import sys

POSTCODE_PATTERNS = {
    "US": re.compile(r"^\d{5}(?:-\d{4})?$"),
    "UK": re.compile(r"^[A-Z]{1,2}\d[A-Z\d]?\s?\d[A-Z]{2}$", re.I),
    "GB": re.compile(r"^[A-Z]{1,2}\d[A-Z\d]?\s?\d[A-Z]{2}$", re.I),
    "AU": re.compile(r"^\d{4}$"),
    "NL": re.compile(r"^\d{4}\s?[A-Z]{2}$", re.I),
}

COUNTRY_ALIASES = {
    "UNITED STATES": "US", "USA": "US", "US": "US",
    "UNITED KINGDOM": "UK", "GREAT BRITAIN": "UK", "UK": "UK", "GB": "UK",
    "AUSTRALIA": "AU", "AU": "AU",
    "NETHERLANDS": "NL", "THE NETHERLANDS": "NL", "NEDERLAND": "NL", "NL": "NL",
}


def norm_country(val: str) -> str:
    return COUNTRY_ALIASES.get(val.strip().upper(), val.strip().upper())


def main() -> int:
    path = os.environ.get("INPUT_CSV_PATH", "").strip()
    strict = os.environ.get("INPUT_STRICT", "true").strip().lower() == "true"

    if not path or not os.path.exists(path):
        print(f"::error::Mailing CSV not found: {path}")
        return 2

    valid_rows = 0
    errors = []
    seen_addrs = set()
    by_country = {}

    with open(path, newline="", encoding="utf-8-sig") as f:
        reader = csv.DictReader(f)
        for idx, row in enumerate(reader, start=2):
            row_errs = []
            first = (row.get("first_name") or "").strip()
            last = (row.get("last_name") or "").strip()
            addr1 = (row.get("address1") or row.get("address") or "").strip()
            city = (row.get("city") or "").strip()
            postcode = (row.get("postcode") or row.get("zip") or row.get("postal_code") or "").strip()
            country = norm_country(row.get("country") or "")

            if not (first or last):
                row_errs.append("missing recipient name")
            if len(addr1) < 4:
                row_errs.append("missing or too-short address1")
            if not city:
                row_errs.append("missing city")
            if country not in POSTCODE_PATTERNS:
                row_errs.append(f"unsupported country '{country or '(blank)'}' (supported: US, UK/GB, AU, NL)")
            else:
                if not POSTCODE_PATTERNS[country].match(postcode):
                    row_errs.append(f"invalid {country} postcode '{postcode}'")

            dedupe_key = (addr1.lower(), postcode.replace(" ", "").lower(), country)
            if not row_errs:
                if dedupe_key in seen_addrs:
                    row_errs.append("duplicate mailing address in batch")
                else:
                    seen_addrs.add(dedupe_key)

            if row_errs:
                errors.append((idx, f"{first} {last}".strip() or "(blank)", "; ".join(row_errs)))
            else:
                valid_rows += 1
                by_country[country] = by_country.get(country, 0) + 1

    md = [
        "## Direct Mail Postcard List Validation Summary",
        "",
        f"- **Mail-ready recipients:** {valid_rows}",
        f"- **Rows with errors:** {len(errors)}",
        f"- **Market breakdown:** {', '.join(f'{k}: {v}' for k, v in sorted(by_country.items())) or 'None'}",
        "",
    ]
    if errors:
        md += ["| Line | Recipient | Errors |", "|---:|---|---|"]
        for ln, name, err in errors[:50]:
            md.append(f"| {ln} | {name[:40]} | {err} |")
        md.append("")
    md.append(
        "Automate locally printed, QR-tracked postcards from Klaviyo and Shopify across the UK, US, Australia, and the Netherlands: "
        "[TouchDrop](https://touchdrop.co) | [2026 Postage Calculator](https://touchdrop.co/tools/postage-calculator-uk)"
    )
    report = "\n".join(md) + "\n"
    print(report)

    sp = os.environ.get("GITHUB_STEP_SUMMARY")
    if sp:
        with open(sp, "a", encoding="utf-8") as sf:
            sf.write(report)
    go = os.environ.get("GITHUB_OUTPUT")
    if go:
        with open(go, "a", encoding="utf-8") as of:
            of.write(f"valid_rows={valid_rows}\n")
            of.write(f"error_count={len(errors)}\n")

    if strict and errors:
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
