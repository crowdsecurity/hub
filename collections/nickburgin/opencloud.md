A collection to defend an [OpenCloud](https://opencloud.eu) instance against brute-force attacks on the login form of its built-in identity provider (lico):
 - OpenCloud parser
 - OpenCloud bruteforce detection

The identity provider logs nothing when a logon fails. The OpenCloud proxy
access log records every request to the logon endpoint
`POST /signin/v1/identifier/_/logon`. The endpoint answers `204 No Content` when
the credentials identify no user, and `200` with a JSON body on success. The
parser turns each `204` into a failed logon. The access log does not hold the
username, so this collection cannot detect user enumeration.

The access log is written at log level `info` (the default). OpenCloud logs JSON
to standard output.

## Client address behind a reverse proxy

The parser takes the client address from the `remote-addr` field. Behind a
reverse proxy, OpenCloud reads it from `X-Forwarded-For` (or from the header in
`OC_CLIENT_IP_HEADER`) when the request comes from a trusted proxy. By default
OpenCloud trusts the loopback and private ranges. Set `OC_TRUSTED_PROXIES` to
the address of your reverse proxy, otherwise all events show the proxy address.

## Acquisition template

Example acquisition for this collection, when OpenCloud runs in Docker:

```yaml
---
source: docker
container_name:
  - opencloud
labels:
  type: opencloud
```

When the OpenCloud output is written to a file (for example by systemd or a
process supervisor):

```yaml
---
filenames:
  - /var/log/opencloud/opencloud.log
labels:
  type: opencloud
```
