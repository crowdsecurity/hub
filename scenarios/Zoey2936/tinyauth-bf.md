Detect failed tinyauth authentications:

 - leakspeed of 20s, capacity of 5 on same source IP
 - leakspeed of 1m, capacity of 5 unique distinct users

`confidence` is set to 2: behind a reverse proxy, the source IP comes from `X-Forwarded-For` (trusted via `TINYAUTH_AUTH_TRUSTEDPROXIES`), so a client that can reach Tinyauth from a trusted address can choose the banned IP.
