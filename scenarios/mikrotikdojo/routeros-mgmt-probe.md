Detects a source knocking on the RouterOS management ports from the outside: Winbox (TCP 8291), API (TCP 8728) and API-SSL (TCP 8729). These ports should never be reachable from the Internet, so one dropped new SYN is enough to trigger. It builds on the `a1ad/mikrotik-logs` parser (log type `mikrotik_drop`), matching only `connection-state:new` TCP SYNs.

A single spoofable SYN triggers it, so it is low confidence (`confidence: 0`) and **opt-in**: it is not part of any default collection — install it on purpose (`cscli scenarios install mikrotikdojo/routeros-mgmt-probe`).

Why a trigger and not a threshold: sources looking for MikroTik routers usually send one or two SYNs to these ports and move on, so port-scan scenarios with a distinct-port threshold never see them. Over several days on four production routers, sources hitting 8291/8728/8729 were mostly unknown to the community blocklist at the time of the probe.

Things to know before enabling remediation:

 - **Spoofable**: the probe is a single dropped SYN, so the source address can be forged (`spoofable: 2`, `confidence: 0`). Run it in simulation first (`cscli simulation enable mikrotikdojo/routeros-mgmt-probe`) and look at what it catches.
 - **Internet scanners**: research scanners (for example Censys) and cloud hosts show up here too. Allowlist the ones you trust.
 - Only enable it if these ports are really closed from the outside: if you publish Winbox or the API on purpose, every legitimate login attempt would trigger it.
