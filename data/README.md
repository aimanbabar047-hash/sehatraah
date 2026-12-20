# Facility data

`facilities.json` is the dataset the app searches. It is a sample of **Faisalabad** facilities collected from Google Maps on 20 Dec 2026.

## Record format

| Field | Type | Notes |
|---|---|---|
| `id` | number | Unique |
| `name` | string | Facility name |
| `type` | string | `lab`, `clinic`, `hospital` or `pharmacy` |
| `address` | string or null | |
| `phone` | string or null | |
| `services` | list or null | Only services stated by the source |
| `hours` | string or null | |
| `source` | string | Where the details came from |
| `verified` | boolean | `true` only if confirmed directly |
| `last_verified` | string or null | Date of last confirmation |

## Rules

- Never guess. Use `null` when a detail is unknown.
- Keep `verified` as `false` until the record is confirmed (website or phone call).
- Always fill in `source`.
- Keep field names unchanged so the backend and apps keep working.
