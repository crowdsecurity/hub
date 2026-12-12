Detect clients that repeatedly connect to the RabbitMQ AMQP port without speaking AMQP (HTTP requests, TLS on the plain port, SSH banners, random bytes): more than 3 such connections from the same IP within 30 seconds.

Connections closed by the client or timed out during the handshake are not counted, so TCP health checks from a load balancer do not trigger it.
