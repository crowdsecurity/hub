## NPMpro collection

A collection to defend [NPMpro](https://github.com/TheBlackBush/NPMpro) against common attacks:
 - NPMpro log parser (access log in the classic or JSON format, stream log, the TLS handshake log, and the `limit_req` lines of the error log)
 - NPMpro web UI login bruteforce
 - NPMpro bad requests (400, and 444 from the default site)
 - NPMpro TLS probes (the TLS handshake log) and TLS stream probes (stream log status 500)
 - base http scenarios (crawl, 404 scan, bf)
 - nginx request limit exceeded (needs the error log)
 - appsec virtual patching and generic rules
 - alert context: the NPMpro request id (`request_id`, the access log field) in AppSec alerts
 - appsec-config `TheBlackBush/npmpro-bot-exempt`: leaves out bot detection for the proxy hosts and locations where it is turned off in NPMpro (only used when you add it to the acquisition)

## Acquisition template

Example acquisition for this collection:

```yaml
filenames:
  - /opt/npmpro/nginx/logs/access.log
  - /opt/npmpro/nginx/logs/error.log
  - /opt/npmpro/nginx/logs/stream.log
  - /opt/npmpro/nginx/logs/tls.log
labels:
  type: npmpro
---
listen_addr: 0.0.0.0:7422
appsec_config: crowdsecurity/appsec-default
name: appsec
source: appsec
labels:
  type: appsec
```

notes:
 -  NPMpro writes the access log to disk when Write log files (`LOGROTATE=true`) or traffic statistics are turned on, and the error log only with Write log files
 -  The error log is only needed for `crowdsecurity/nginx-req-limit-exceeded`, you can leave it out. Failed basic auth is read from the access log (the 401 line)
 -  The stream log is only needed for `TheBlackBush/npmpro-stream-tls-probe`, and only exists when you use streams
 -  The TLS handshake log is only written when the NPMpro setting TLS handshake log is on (it needs Write log files); without it `TheBlackBush/npmpro-tls-probe` sees nothing
 -  Both log formats (Log format setting in NPMpro) use the same `type: npmpro`, and a file may even hold both
 -  Depending on your configuration, paths to log files might change
 -  Clients of a host that is disabled, deleted or fails its nginx config keep calling its name, which is then unknown: with the default site set to No Response (444), apps that keep polling it can be banned by `TheBlackBush/npmpro-tls-probe` and `TheBlackBush/npmpro-bad-requests`. Whitelist them, or keep the host answering until they have moved
 -  The tests and notes assume private ranges are not banned: `crowdsecurity/whitelists` (part of the `crowdsecurity/linux` collection that a CrowdSec install has) covers them
 -  The collection includes the WordPress scenarios and AppSec rules (`crowdsecurity/wordpress`, `crowdsecurity/appsec-wordpress`), since WordPress sites are a common upstream of NPMpro; they do nothing for other sites
 -  The web UI login scenario matches the admin UI by its host id `npmpro` (any `NPM_PORT`), and the default port 81 for older NPMpro lines without a host id, see `TheBlackBush/npmpro-login-bf`
 -  The request id in AppSec alerts needs an NPMpro image that sends `X-Npmpro-Request-Id` to the AppSec; other alerts carry no request id. The context reads the AppSec request (`req`), which needs CrowdSec 1.6.4 or newer, like `crowdsecurity/appsec_base` that the AppSec collections already bring
 -  If you use CrowdSec's bot detection (`crowdsecurity/appsec-bot-challenge`, CrowdSec 1.8.0 or newer) and turn it off for single hosts in NPMpro, update the collection first (`cscli hub update`, `cscli hub upgrade`), then replace the `appsec_config` line with this list. Keep this order: CrowdSec does not start when a listed config is missing. Before you restart CrowdSec, run `crowdsec -t`: it must end without an error such as `no appsec-config found`. Without the last line of the list the check stays on for those hosts
    ```yaml
    appsec_configs:
      - crowdsecurity/appsec-default
      - crowdsecurity/appsec-bot-*
      - TheBlackBush/npmpro-bot-exempt
    ```

    Add this config only with an NPMpro release newer than 2026.12.1: older releases pass a client's own header on, so a bot could skip the check. Before going back to such a release, take the line `- TheBlackBush/npmpro-bot-exempt` out of the acquisition file and restart CrowdSec

    Put `TheBlackBush/npmpro-bot-exempt` only into the acquisition of an NPMpro install: there NPMpro's bouncer sets or removes the header `X-Npmpro-Bot-Detection` on every AppSec request, so a client cannot use it, but other bouncers may pass a client's header on
 -  please read more [here](https://github.com/TheBlackBush/NPMpro/wiki/CrowdSec)
