# Navidrome

A log parser for [Navidrome](https://www.navidrome.org/).

## Acquisition Examples

### Docker
```yaml
---
source: docker
container_name:
 - navidrome
container_id:
 - 00deadbeef00
labels:
  type: navidrome
```

### Log File
```yaml
---
filenames:
 - /var/log/navidrome/navidrome.log
labels:
  type: navidrome
```

### Loki Query
```yaml
---
source: loki
url: http://loki.domain:3100/
query: |
  {namespace="navidrome", container="navidrome"}
labels:
  type: navidrome
```

Failed logins are tagged `navidrome_failed_auth` for the brute-force
scenario, whether they come through the web UI (`401` on `/auth/login`,
subtype `navidrome_failed_ui_auth`) or through the Subsonic API
(`API: Invalid login`, subtypes `navidrome_subsonic_invalid_user` and
`navidrome_subsonic_invalid_password`). The attempted username is kept in
the `username` meta field when Navidrome logs it.
