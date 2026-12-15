# TouchDrop Address Validator Action

An open-source GitHub Action for validating postcard mailing CSV exports across Australia (AusPost), the United Kingdom (Royal Mail), the United States (USPS), and the Netherlands (PostNL) before launching direct mail campaigns.

## Links & Free Tools

- **TouchDrop (Shopify & Klaviyo Automated Postcards):** [https://touchdrop.co](https://touchdrop.co)
- **Klaviyo Direct Mail Integration:** [https://touchdrop.co/klaviyo-direct-mail](https://touchdrop.co/klaviyo-direct-mail)
- **Free Direct Mail Postage Calculator:** [https://touchdrop.co/tools/postage-calculator-uk](https://touchdrop.co/tools/postage-calculator-uk)
- **Australian Direct Mail Postage Calculator:** [https://touchdrop.co/tools/postage-calculator-au](https://touchdrop.co/tools/postage-calculator-au)
- **Source Code:** [https://github.com/Reits0/touchdrop-address-validator-action](https://github.com/Reits0/touchdrop-address-validator-action)

## Quick Start

Run automated postal format checks on your recipient CSV:

```yaml
- name: Validate Direct Mail CSV
  uses: Reits0/touchdrop-address-validator-action@v1.0.0
  with:
    csv_path: examples/sample_addresses.csv
```

## Supported Postal Formats

- **Australia:** 4-digit postcodes and state abbreviations (NSW, VIC, QLD, WA, SA, TAS, ACT, NT)
- **United Kingdom:** Standard UK outward and inward postcode patterns
- **United States:** 5-digit ZIP and ZIP+4 formats with 2-letter state codes
- **Netherlands:** 4-digit + 2-letter PostNL postcode formats

To trigger personalized postcards from Shopify and Klaviyo flows with local print and domestic postage, visit [TouchDrop](https://touchdrop.co).
