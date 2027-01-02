A collection to defend a [Seerr](https://github.com/seerr-team/seerr) instance against brute-force attacks. Seerr is the merged successor of Jellyseerr and Overseerr, and it writes the same log format, so this collection uses the existing Jellyseerr items:

 - `LePresidente/jellyseerr-logs`: parses failed sign-in attempts
 - `crowdsecurity/jellyseerr-whitelist`: stops normal browsing of movies, series and requests from triggering the HTTP crawl scenarios
 - `LePresidente/jellyseerr-bf`: detects brute force and user enumeration

Behind a reverse proxy, turn on "Enable Proxy Support" in the Seerr network settings. Without it, Seerr logs the address of the proxy, not the client.

## Acquisition template

Example acquisition for the container log:

```yaml
---
source: docker
container_name:
 - seerr
labels:
  type: jellyseerr
```

Example acquisition for the log file, which Seerr writes to `config/logs/` with one file per day:

```yaml
---
filenames:
  - /path/to/seerr/config/logs/seerr-*.log
labels:
  type: jellyseerr
```
