Parser for [Mealie](https://mealie.io/) Logs.

It parses failed logins from the container output and from the `mealie.log` file. IPv4 clients reported as IPv4-mapped IPv6 addresses (`::ffff:192.0.2.50`) are stored as plain IPv4.

Mealie logs the first `X-Forwarded-For` entry when the header is present, which the client controls: see the `Jgigantino31/mealie-bf` scenario documentation for the reverse proxy setup it needs.

```yaml
---
filenames:
 - /var/log/mealie.log
labels:
  type: mealie
```

```yaml
---
source: docker
container_name:
 - mealie
#container_id:
# - 843ee92d231b
labels:
  type: mealie
