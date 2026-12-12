A collection to protect a [RabbitMQ](https://www.rabbitmq.com/) broker exposed on the network:

- RabbitMQ logs parser (plain text and JSON)
- AMQP authentication bruteforce detection
- Non-AMQP protocol probing detection (scanners hitting port 5672)

## Acquisition template

Example acquisition for this collection:

```yaml
---
filenames:
  - /var/log/rabbitmq/rabbit@*.log
labels:
  type: rabbitmq
```

For a container, use the docker datasource with `labels.type: rabbitmq`.

Failed logins to the management UI/API are not covered: RabbitMQ does not log the client address for them. Front the management plugin with a reverse proxy and use its HTTP collection.
