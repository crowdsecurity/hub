Parser for RouterOS (MikroTik) logs received with the router's native remote syslog (`remote-log-format=syslog`) or replayed from a file, with the acquisition label `type: routeros`.

It extracts:

 - **login failures**, e.g. `login failure for user admin from 203.0.113.66 via winbox` (`log_type: routeros_failed_auth`, with `service` set to the login method and `target_user`)
 - **firewall log lines of the `input` chain**, e.g. `WAN-DROP input: in:ether1 out:(unknown 0), connection-state:new proto TCP (SYN), 198.51.100.15:42496->192.0.2.1:8291, len 40` (`log_type: routeros_input_log`, with `proto`, `dest_port`), IPv4 and IPv6

The log prefix chosen on the router is ignored. RouterOS sends messages without a program tag, so the type label is what routes them to this parser. See the `mikrotikdojo/routeros` collection for the router configuration.
