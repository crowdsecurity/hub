# Kamal Proxy access logs

Use this parser when Kamal Proxy receives connections directly from clients.
It reads JSON `Request` events and preserves the raw query string for HTTP scenarios.

The source IP is `client_addr`, the TCP peer. Kamal Proxy can populate
`remote_addr` from `X-Forwarded-For`, which a client can supply. Events without
a valid `client_addr` are skipped. Behind a CDN or load balancer, the peer may
be the proxy itself. Verify attribution before enabling bans in that topology.

## Docker acquisition

On the Docker host, give CrowdSec access to the Docker API and add
`/etc/crowdsec/acquis.d/kamal-proxy.yaml`:

```yaml
source: docker
container_name:
  - kamal-proxy
labels:
  type: kamal-proxy
```

Install `crowdsecurity/base-http-scenarios` for HTTP detection. Validate with
`crowdsec -t`, reload CrowdSec, then make a request and check `cscli metrics show acquisition parsers`.
