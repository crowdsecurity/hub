Detects login brute force against a RouterOS router on any service that logs a `login failure`: ssh, winbox, api, api-ssl, web (WebFig/REST), ftp, telnet.

 - leakspeed of 20s, capacity of 5, grouped by source IP

The failure is logged after the TCP session is established, so the source cannot be spoofed.
