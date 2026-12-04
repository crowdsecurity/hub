Parses failed logins of [Radicale](https://radicale.org), the CalDAV/CardDAV
server:

```
radicale[932]: [932/Thread-2605] [WARNING] Failed login attempt from 127.0.0.1 (forwarded for '203.0.113.7'): 'alice@example.com' (dovecot)
radicale[932]: [932/Thread-2606] [WARNING] Failed login attempt from 198.51.100.20: 'bob' (htpasswd)
```

## Client IP and reverse proxies

When Radicale logs an `X-Forwarded-For` header, the client IP is taken from
the **last** `X-Forwarded-For` entry; otherwise the peer address is used.

`X-Forwarded-For` is sent by the client, so this is only safe when:

 * Radicale is only reachable through the reverse proxy (bind it to
   localhost, e.g. `hosts = 127.0.0.1:5232`), and
 * the proxy appends the client address to `X-Forwarded-For` or overwrites
   the header (Apache `mod_proxy` and nginx
   `proxy_set_header X-Forwarded-For $proxy_add_x_forwarded_for;` append).

Otherwise a client can choose which IP gets banned.

## Acquisition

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

> Contribution by https://github.com/Tntdruid
