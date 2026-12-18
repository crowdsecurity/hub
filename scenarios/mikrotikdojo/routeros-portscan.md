Detects slow port scans against a RouterOS router, from the firewall log of the final `input` drop rule. It builds on the `a1ad/mikrotik-logs` parser (log type `mikrotik_drop`) and is the slow counterpart to `a1ad/mikrotik-scan-multi_ports` (which catches fast bursts).

 - distinct destination ports, leakspeed of 120s, capacity of 10, grouped by source IP
 - counts only **new** connection attempts (and **SYN** for TCP), so response packets dropped by the input chain (e.g. `connection-state:invalid (ACK,FIN)`) never trigger it

Why 120 s: on real routers, scanners often spread their probes over time to stay under fast thresholds. A scan farm probing 14 to 29 ports per source, spread over time, leaked out of shorter buckets and was only caught with a 120 s leak. A single port hammered many times does not trigger this scenario.

The probes are dropped SYNs without a completed handshake, so the source can be spoofed (`spoofable: 2`) and the scenario is low confidence (`confidence: 0`): it weighs less in the community blocklist.
