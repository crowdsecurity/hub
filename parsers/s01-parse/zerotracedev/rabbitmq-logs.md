Parser for [RabbitMQ](https://www.rabbitmq.com/) broker logs in **JSON format**.

It extracts two kinds of events, both carrying the client IP (IPv4 and IPv6):

- `rabbitmq_failed_auth`: an AMQP client's credentials were refused during the handshake (`state: starting` + `… login refused`). A client whose credentials were accepted but has no access to the requested vhost is not counted.
- `rabbitmq_protocol_probe`: a client connected to the AMQP port without speaking AMQP (HTTP request, TLS hello on a plain port, random bytes, AMQP 1.0 without SASL). This is what port scanners and misconfigured clients produce.

## JSON logging is required

Switch RabbitMQ to the JSON formatter in `rabbitmq.conf`:

```ini
log.file.formatter = json
```

For containers that log to stdout:

```ini
log.console.formatter = json
```

The default plain-text format is not supported on purpose: RabbitMQ does not escape newlines in it and repeats the `timestamp [level] <pid>` prefix on every line of a multi-line message, so a client could forge a complete log line through its username and get an arbitrary address banned. The JSON formatter escapes newlines and quotes, so one record is always one line and the address at the start of the message is always the real peer.

Not covered: failed logins to the management UI/API (`HTTP access denied: user 'x'`). RabbitMQ does not log the client address for those; put the management plugin behind a reverse proxy and use the matching HTTP collection instead.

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
