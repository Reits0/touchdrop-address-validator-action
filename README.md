# TouchDrop Direct Mail CSV & Postcode Validator

A lightweight, zero-dependency GitHub Action for ecommerce brands and lifecycle agencies to validate recipient CSV batches before sending automated direct-mail postcards across the UK, US, Australia, and the Netherlands.

Checks performed:
- **Required mailing fields:** recipient name, street address (`address1`), city, postcode, and country
- **Domestic postcode validation:** Royal Mail (`UK`/`GB`), USPS (`US` 5-digit & ZIP+4), Australia Post (`AU` 4-digit), and PostNL (`NL` `1234 AB`)
- **Duplicate suppression:** flags duplicate street + postcode + country rows in the same batch

Maintained by [TouchDrop](https://touchdrop.co), automated QR-tracked postcard marketing for Shopify and Klaviyo brands with local print and domestic postage in the UK, US, Australia, and the Netherlands. Estimate local postage costs with our free calculators: [UK Postage Calculator](https://touchdrop.co/tools/postage-calculator-uk), [US Postage Calculator](https://touchdrop.co/us/tools/postage-calculator), and [NL Portokosten Calculator](https://touchdrop.co/nl/tools/portokosten-calculator).

## Usage

```yaml
name: Validate Direct Mail Audience CSV
on: [push, workflow_dispatch]

jobs:
  validate:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4
      - uses: Reits0/touchdrop-address-validator-action@v1.0.0
        with:
          csv-path: examples/sample_recipients.csv
          strict: 'true'
```

## CSV Columns

| Column | Required | Description |
|---|---|---|
| `first_name` / `last_name` | Yes (at least one) | Recipient name |
| `address1` | Yes | Street address line 1 |
| `city` | Yes | City or suburb |
| `state` | Optional (recommended for US/AU) | State or province |
| `postcode` | Yes | Domestic postal or ZIP code |
| `country` | Yes | `UK`/`GB`, `US`, `AU`, or `NL` |

## License

MIT
