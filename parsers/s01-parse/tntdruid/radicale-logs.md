Parses failed logins of [Radicale](https://radicale.org), the CalDAV/CardDAV
server:

```
radicale[932]: [932/Thread-2605] [WARNING] Failed login attempt from 127.0.0.1 (forwarded for '203.0.113.7'): 'alice@example.com' (dovecot)
radicale[932]: [932/Thread-2606] [WARNING] Failed login attempt from 198.51.100.20: 'bob' (htpasswd)
```

Behind a reverse proxy, the client IP is taken from the last
`X-Forwarded-For` entry, the one the proxy added. Configure the proxy to
replace any client-sent `X-Forwarded-For` (Apache:
`RequestHeader unset X-Forwarded-For` in the proxied `<Location>`) for the
most reliable result.

> Contribution by https://github.com/Tntdruid
