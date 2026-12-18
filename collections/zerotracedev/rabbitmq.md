A collection to protect a [RabbitMQ](https://www.rabbitmq.com/) broker exposed on the network:

- RabbitMQ JSON logs parser (IPv4 and IPv6)
- AMQP authentication bruteforce detection
- Non-AMQP protocol probing detection (scanners hitting port 5672)

## JSON logging is required

In `rabbitmq.conf`:

```ini
log.file.formatter = json
```

or, for containers logging to stdout, `log.console.formatter = json`. The plain-text format is not supported because a client can forge log lines through its username (see the parser documentation).

## Acquisition template

```yaml
---
filenames:
  - /var/log/rabbitmq/rabbit@*.log
labels:
  type: rabbitmq
```

For a container, use the docker datasource with `labels.type: rabbitmq`.

Failed logins to the management UI/API are not covered: RabbitMQ does not log the client address for them. Front the management plugin with a reverse proxy and use its HTTP collection.
