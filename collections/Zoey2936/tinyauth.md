A collection to defend [Tinyauth](https://tinyauth.app) instance against common attacks :
 - Tinyauth audit log parser
 - Tinyauth bruteforce detection

## Acquisition template

Example acquisition for this collection :

Directly monitoring Docker
```yaml
---
source: docker
container_name:
 - tinyauth
labels:
  type: tinyauth
```

Requires the following Tinyauth configuration:
```
TINYAUTH_LOG_JSON=true
TINYAUTH_LOG_STREAMS_AUDIT_ENABLED=true
# when running behind a reverse proxy (Traefik, Caddy, nginx...), set its exact IP; a broad CIDR lets hosts in that range spoof their IP
TINYAUTH_AUTH_TRUSTEDPROXIES=<reverse proxy IP>
```
