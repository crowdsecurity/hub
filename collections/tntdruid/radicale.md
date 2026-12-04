## Radicale collection

Brute-force protection for [Radicale](https://radicale.org), the
CalDAV/CardDAV server:

 * `tntdruid/radicale-logs`: parses Radicale's failed-login warnings,
   directly or behind a reverse proxy (`X-Forwarded-For`)
 * `tntdruid/radicale-bf`: bans IPs that repeatedly fail to log in

Behind a reverse proxy, the client IP is the **last** `X-Forwarded-For`
entry. Radicale must only be reachable through the reverse proxy (bind it to
localhost), and the proxy must append to or overwrite `X-Forwarded-For`;
otherwise a client can choose which IP gets banned.

> Contribution by https://github.com/Tntdruid

## Acquisition template

Radicale run as a systemd service logs to the journal:

```yaml
source: journalctl
journalctl_filter:
  - "_SYSTEMD_UNIT=radicale.service"
labels:
  type: syslog
```

If Radicale writes to a file through syslog instead:

```yaml
filenames:
  - /var/log/radicale.log
labels:
  type: syslog
```

If Radicale runs in Docker:

```yaml
source: docker
container_name:
  - radicale
labels:
  type: radicale
```
