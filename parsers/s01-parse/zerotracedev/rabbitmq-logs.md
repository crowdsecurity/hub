Parser for [RabbitMQ](https://www.rabbitmq.com/) broker logs (`/var/log/rabbitmq/rabbit@<host>.log`, or the container's stdout).

It extracts two kinds of events, both carrying the client IP:

- `rabbitmq_failed_auth`: an AMQP client failed the handshake. Either the credentials were refused (`state: starting`) or the user was authenticated but has no access to the requested vhost (`state: opening`).
- `rabbitmq_protocol_probe`: a client connected to the AMQP port without speaking AMQP (HTTP request, TLS hello on a plain port, random bytes, AMQP 1.0 without SASL). This is what port scanners and misconfigured clients produce.

Both the default plain-text format and the JSON format (`log.file.formatter = json`) are supported. With JSON logs the username and the refusal reason are available too, because RabbitMQ keeps the multi-line message in one JSON record. With plain-text logs the reason is written on the following line, without the address, so only the address-bearing line is used.

Not covered: failed logins to the management UI/API (`HTTP access denied: user 'x'`). RabbitMQ does not log the client address for those; put the management plugin behind a reverse proxy and use the matching HTTP parser instead.

## Acquisition template

```yaml
---
filenames:
  - /var/log/rabbitmq/rabbit@*.log
labels:
  type: rabbitmq
```

Docker:

```yaml
---
source: docker
container_name:
  - rabbitmq
labels:
  type: rabbitmq
```
