Detect clients that repeatedly connect to the RabbitMQ AMQP port without speaking AMQP (HTTP requests, TLS on the plain port, SSH banners, random bytes, AMQP 1.0 without SASL).

Leaky bucket per source IP with `capacity: 3` and `leakspeed: 30s`: the scenario fires on the 4th such connection in a burst, or when they keep coming faster than one every 30 seconds. Confidence is 2 because a legitimate client with a broken TLS configuration that keeps retrying triggers it as well.

Connections closed by the client or timed out during the handshake are not counted, and a bare TCP connect/close (load balancer health check) is not logged at all.

Requires RabbitMQ JSON logging (see the `rabbitmq-logs` parser).
