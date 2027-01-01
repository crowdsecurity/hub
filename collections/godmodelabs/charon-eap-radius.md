## strongSwan IKEv2 EAP-RADIUS collection

Protects a strongSwan (charon) IKEv2 mobile VPN with EAP-RADIUS user authentication (for example
OPNsense or pfSense with a RADIUS server) against password spraying:

- `godmodelabs/charon-eap-radius-logs`: RADIUS rejects with source address and IKE identity
- `godmodelabs/charon-eap-spraying`: ban a source address after rejects for 3 different user names

The collection `darkclip/charon-ipsec` covers charon `authentication failed` and certificate
verification errors. With the `eap-radius` plugin charon does not log these lines for a RADIUS
reject, so both collections can be installed together.

## Acquisition template

Example acquisition for OPNsense:

```yaml
filenames:
  - /var/log/ipsec/latest.log
force_inotify: true
poll_without_inotify: true
labels:
  type: syslog
```

`/var/log/ipsec/latest.log` is a symlink that OPNsense moves to a new file every day. Without
`force_inotify` and `poll_without_inotify` CrowdSec keeps reading the file of the start day.
