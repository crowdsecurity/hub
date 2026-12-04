## Radicale collection

Brute-force protection for [Radicale](https://radicale.org), the
CalDAV/CardDAV server:

 * `tntdruid/radicale-logs`: parses Radicale's failed-login warnings,
   directly or behind a reverse proxy (`X-Forwarded-For`)
 * `tntdruid/radicale-bf`: bans IPs that repeatedly fail to log in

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
