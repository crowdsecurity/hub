Detects port scans against a RouterOS router, from the firewall log of the final `input` drop rule.

 - distinct destination ports, leakspeed of 120s, capacity of 10, grouped by source IP

Why 120 s: on real routers, scanners often spread their probes over time to stay under fast thresholds. A scan farm probing 14 to 29 ports per source, spread over time, leaked out of shorter buckets and was only caught with a 120 s leak. A single port hammered many times does not trigger this scenario.

The probes are dropped SYNs without a completed handshake, so the source can be spoofed (`spoofable: 2`).
