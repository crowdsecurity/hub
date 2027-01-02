Parser for [LMS](https://github.com/epoupon/lms) logs.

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
