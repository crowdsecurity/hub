## Mikrotik collection

A collection to defend [Mikrotik](https://mikrotik.com/) firewall against portscanning and brute force attempts
- Mikrotik parser
- Mikrotik portscan scenario
- Mikrotik brute force scenario

You need to set up a remote syslog server. There is no crowdsec client on the Mikrotik, so log parsing needs to be done on the rsyslog server.
Do not forget to set "Firewall" flag in the remote log settings and create a drop rule with logging active.
For brute force detection you need to set the "error" flag.

As bouncer you can use the [cs-mikrotik-bouncer](https://hub.crowdsec.net/author/funkolab/bouncers/cs-mikrotik-bouncer)

## Acquisition template

Example acquisition for this collection :

```yaml
---
filenames:
 - /var/log/rsyslog/10.10.10.1/syslog.log
labels:
  type: mikrotik
```

### RouterOS native remote syslog (no rsyslog file)

The parser also reads RouterOS's own remote syslog format (`<pri>Mmm dd hh:mm:ss host …`, no rsyslog topics prefix), so you can point the router straight at a CrowdSec syslog listener instead of writing to an rsyslog file. Use the same `type: mikrotik` label:

```yaml
---
source: syslog
listen_addr: 127.0.0.1
listen_port: 4242
labels:
  type: mikrotik
```

On the router, send the firewall-drop and login-failure topics to that listener, e.g.:

```
/system logging action add name=crowdsec target=remote remote=<crowdsec-ip> remote-port=4242 bsd-syslog=yes
/system logging add topics=firewall,info action=crowdsec
/system logging add topics=error action=crowdsec
```

As with the rsyslog setup, enable the `Firewall` flag on a logged drop rule, and the `error` flag for login failures.
