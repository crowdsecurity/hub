# OWASP CRS 4.31

This collection enables **BLOCKING** [OWASP CRS 4.31](https://github.com/coreruleset/coreruleset/releases):

 - Requests triggering CRS rules will be blocked, and an alert generated.
 - IPs get banned when they make more than 3 blocked requests in a short time (the count goes down by one every 30 seconds).

> The OWASP CRS is a set of generic attack detection rules for use with ModSecurity or compatible web application firewalls. It aims to protect web applications from a wide range of attacks, including the OWASP Top Ten, with a minimum of false alerts.

## Versioning

This collection is pinned to the CRS 4.31.x release line:

 - Patch releases (4.31.x) are delivered through `cscli hub upgrade`.
 - Newer CRS versions are published as separate collections (`crowdsecurity/crs-<version>`), as they can contain breaking changes (for example a different format for variables you may override, such as `tx.allowed_methods`). You only get them by installing them.

Only load one CRS version per mode: this collection loads CRS in-band, so do not also load another in-band CRS appsec-config (such as `crowdsecurity/crs-inband` or another `crs-<version>`) in your WAF acquisition. All CRS versions share the same rule IDs, and the WAF fails to start with a `duplicated rule id` error. Combining the in-band and out-of-band collections is possible, but CRS then evaluates each request twice.

To move to this version from another CRS collection, read the [CRS release notes](https://github.com/coreruleset/coreruleset/releases), adapt your customizations, then:

```bash
cscli collections install crowdsecurity/crs-4.31-inband
cscli collections remove <previous CRS collection>
```

and replace the previous appsec-config by `crowdsecurity/crs-4.31-inband` in your WAF acquisition.

## Enabling OWASP CRS

Add the `crowdsecurity/crs-4.31-inband` appsec-config to your WAF acquisition:

```yaml
appsec_configs:
 - ...
 - crowdsecurity/crs-4.31-inband
labels:
  type: appsec
listen_addr: 127.0.0.1:7422
source: appsec
```
