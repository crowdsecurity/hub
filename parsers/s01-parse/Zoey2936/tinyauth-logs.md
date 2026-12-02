Parser for [Tinyauth](https://tinyauth.app) audit logs.

Requires the following Tinyauth configuration:
```
TINYAUTH_LOG_JSON=true
TINYAUTH_LOG_STREAMS_AUDIT_ENABLED=true
```

```yaml
---
source: docker
container_name:
 - tinyauth
labels:
  type: tinyauth
```
