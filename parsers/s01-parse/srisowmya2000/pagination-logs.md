# Application Pagination Logs

This parser extracts structured pagination events from application-generated JSON logs to support the detection of excessive anonymous browsing and bulk data collection.

## Requirements

Applications must generate one JSON object per log line and provide the following fields.

| Field | Description |
|-------|-------------|
| `ts` | Event timestamp in RFC 3339 format |
| `source_ip` | Client IP address obtained from a trusted source |
| `host` | Requested hostname |
| `route` | Normalized application endpoint |
| `auth` | Server-determined authentication state |
| `status` | HTTP response status code |
| `page_key` | Stable identifier for a distinct result page |
| `items` | Number of records returned in the response |

## Example log

```json
{"ts":"2026-12-15T10:00:00Z","source_ip":"192.0.2.10","host":"shop.example","route":"/catalog","auth":"anonymous","status":200,"page_key":"shoes-page-15","items":40}
```

## Acquisition configuration

```yaml
filenames:
  - /var/log/application/pagination.log
labels:
  type: pagination
```

## Considerations

- Authentication state should be determined by the application.
- Client IP addresses should be obtained from trusted network infrastructure.
- Page identifiers should remain consistent across repeated requests for the same result page.
- Item counts should reflect the actual number of records returned.
- Avoid logging raw session tokens, credentials or personally identifiable search terms.
- Standard web server access logs may require additional application instrumentation to provide these fields.
