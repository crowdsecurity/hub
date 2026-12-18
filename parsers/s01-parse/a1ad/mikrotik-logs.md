Parser for [Mikrotik](https://mikrotik.com/) (RouterOS) Logs.

It handles both the rsyslog file format (`ISO-timestamp host topics …`) and RouterOS's native remote syslog (`<pri>Mmm dd hh:mm:ss host …`), so the same RouterOS firewall-drop and login-failure messages are parsed whether they arrive through an rsyslog file or straight from the router to a CrowdSec syslog listener. Both setups use the `type: mikrotik` label — see `collections/a1ad/mikrotik.md`.

The message patterns are anchored at both ends so a client-chosen username cannot inject a second `from <ip>` and get an arbitrary address banned (the real, router-appended address is always taken).

For the rsyslog file setup: there is no crowdsec client on the Mikrotik, so log parsing is done on the rsyslog server.
Do not forget to set the "Firewall" flag in the remote log settings and create a drop rule with logging active.
For user authentication you need to set the "error" flag.

```yaml
---
filenames:
 - /var/log/rsyslog/10.10.10.1/syslog.log
labels:
  type: mikrotik
```
