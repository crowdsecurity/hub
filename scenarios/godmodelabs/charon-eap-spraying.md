Detects password spraying against a strongSwan (charon) IKEv2 mobile VPN that authenticates users
with EAP-RADIUS.

- groups the RADIUS rejects of `godmodelabs/charon-eap-radius-logs` by source address
- counts different IKE identities (user names) only (`distinct`)
- triggers at the 3rd different identity; leakspeed 12h, so slow spraying (a few attempts per
  address and hour, changing addresses in the same network) is detected too

A real user with a wrong saved password sends the same identity again and again and is not banned.

Spraying sources often come back days later. A longer ban than the default 4h is a good idea, for
example with a profile:

```yaml
name: charon_eap_spraying_7d
filters:
  - Alert.Remediation == true && Alert.GetScope() == "Ip" && Alert.GetScenario() == "godmodelabs/charon-eap-spraying"
decisions:
  - type: ban
    duration: 168h
on_success: break
```
