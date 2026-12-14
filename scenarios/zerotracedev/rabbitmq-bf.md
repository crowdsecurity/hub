Detect bruteforce against the RabbitMQ AMQP listener.

Leaky bucket per source IP with `capacity: 5` and `leakspeed: 10s`: the scenario fires on the 6th refused login in a burst, or when refused logins keep coming faster than one every 10 seconds. Only refused credentials count; a client that authenticated but was refused access to a vhost does not.

Requires RabbitMQ JSON logging (see the `rabbitmq-logs` parser).
