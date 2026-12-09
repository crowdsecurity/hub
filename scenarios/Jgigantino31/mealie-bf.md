Detect failed mealie authentications:

 - leakspeed of 10s, capacity of 10

**Note:** Mealie prints each failed authentication to the log twice causing each failed log in to count as two failed attempts! This means effective leakspeed is 20s and effective capacity is 5.

**Confidence:** Mealie logs the first `X-Forwarded-For` entry whenever the header is present, and the raw header when it holds a single value, instead of the TCP peer. The client controls that entry, even behind a reverse proxy that appends to the header. A client reaching Mealie directly, or through such a proxy, can therefore put any IP address in the log. This is why the scenario's `confidence` is 1.

Only use this scenario when Mealie sits behind a reverse proxy that overwrites `X-Forwarded-For` with the client address (for nginx, `proxy_set_header X-Forwarded-For $remote_addr;`), and make sure the Mealie port is not reachable without going through it.
