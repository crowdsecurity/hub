Parser for strongSwan (charon) IKEv2 EAP-RADIUS authentication rejects, for example on OPNsense or pfSense
mobile VPN with a RADIUS server (NPS, FreeRADIUS, MFA extensions).

With the `eap-radius` plugin, charon logs a reject only as
`received RADIUS Access-Reject from server '…'`, without the client address and without a
`… authentication failed` line. The parser takes the source address and the IKE identity from the
`looking for peer configs matching …` line of the same IKE_SA and creates an event with:

- `log_type`: `charon_eap_radius_reject`
- `source_ip`: the client address (IPv4 or IPv6)
- `user`: the IKE identity (user name) the client sent

A reject without a known IKE_SA (for example after a restart of CrowdSec) is ignored.
