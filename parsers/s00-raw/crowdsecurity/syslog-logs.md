# Syslog parser

This is a generic linux syslog parser with time-support.
It also supports BusyBox syslogd's `facility.severity` field after the hostname,
as used by Alpine Linux. Use a file acquisition with the `type: syslog` label
(e.g. `/var/log/messages`) for these logs.

Add `datasource_type` and `datasource_path` source and datasource type in the `Meta` object.

rsyslog's `message repeated N times: [ ... ]` summary lines (seen on
Ubuntu 24.04+) are unwrapped to the original message, with the count kept
in the `syslog_repeat_count` meta, so downstream parsers still match the
repeated line instead of dropping it.
