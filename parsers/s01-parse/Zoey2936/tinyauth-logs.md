Parser for [Tinyauth](https://tinyauth.app) audit logs.

Requires the following Tinyauth configuration:
```
TINYAUTH_LOG_JSON=true
TINYAUTH_LOG_STREAMS_AUDIT_ENABLED=true
# when running behind a reverse proxy (Traefik, Caddy, nginx...), set its exact IP; a broad CIDR lets hosts in that range spoof their IP
TINYAUTH_AUTH_TRUSTEDPROXIES=<reverse proxy IP>
```

```yaml
---
source: docker
container_name:
 - tinyauth
labels:
  type: tinyauth
```
