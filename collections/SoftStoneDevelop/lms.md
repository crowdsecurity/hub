A collection to defend [LMS](https://github.com/epoupon/lms) instance against attacks :
 - LMS bruteforce detection

## Acquisition template

Example acquisition for this collection :

```yaml
---
source: http
listen_addr: 0.0.0.0:8082
path: /crowdsec/lms
auth_type: headers
headers:
  X-Crowdsec-Token: "your_secret_key"
labels:
  type: lms
```

You will need to forward logs from your `LMS` server to an HTTP address. For example, this can be done using `fluent-bit`.
