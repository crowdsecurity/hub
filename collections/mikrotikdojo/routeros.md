## RouterOS (MikroTik) collection

Detects attacks against MikroTik routers from the logs RouterOS sends with its **native remote syslog**, no rsyslog relay or log template needed:

 - `mikrotikdojo/routeros-logs`: parser for login failures and firewall log lines (IPv4 and IPv6)
 - `mikrotikdojo/routeros-bf`: login brute force on any RouterOS service (ssh, winbox, api, api-ssl, web, ftp, telnet)
 - `mikrotikdojo/routeros-portscan`: slow port scans (many distinct ports within a 120 s leak)
 - `mikrotikdojo/routeros-mgmt-probe`: a source knocking on Winbox (8291) or the API (8728/8729) from the outside

## Router side (RouterOS 7)

Send logs to the CrowdSec host with the `syslog` format:

```
/system logging action add name=crowdsec target=remote remote=<crowdsec-host> remote-port=5514 remote-log-format=syslog
/system logging add topics=system,error action=crowdsec
/system logging add topics=firewall action=crowdsec
```

Login failures are logged by RouterOS out of the box. For scans and probes, enable logging on your **final drop rule** for traffic coming from the Internet (keep it the last rule of the `input` chain, and do not log accepted traffic):

```
/ip firewall filter add chain=input in-interface-list=WAN action=drop log=yes log-prefix=WAN-DROP comment="final WAN drop"
/ipv6 firewall filter add chain=input in-interface-list=WAN action=drop log=yes log-prefix=WAN-DROP comment="final WAN drop"
```

The log prefix is free text; the parser does not depend on it.

## Acquisition template

Use a dedicated syslog listener with the `routeros` type, so these lines are not mixed with other syslog sources:

```yaml
source: syslog
listen_addr: 0.0.0.0
listen_port: 5514
labels:
  type: routeros
```

Logs written to a file by a relay also work, as long as the label is `type: routeros`.

## Notes

 - CrowdSec allowlists private ranges by default, so LAN clients are never banned. Add your own public management addresses to an allowlist before enabling remediation.
 - `routeros-portscan` and `routeros-mgmt-probe` are built on dropped TCP SYNs that never complete a handshake, so the source address can be spoofed. Both are labeled `spoofable: 2`; consider running them in simulation first (`cscli simulation enable <scenario>`).
