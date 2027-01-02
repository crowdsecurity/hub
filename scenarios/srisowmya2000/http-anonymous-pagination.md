# High-volume anonymous pagination

This opt-in scenario looks for bursts of successful anonymous page reads. Install
the `srisowmya2000/pagination-logs` parser and supply its application JSON logs.
Ordinary access logs generally lack authentication state and returned item counts.

Events must have status 200, explicit anonymous authentication, a host, a route,
a stable page key and a positive item count of up to seven digits. Grouping uses
the trusted client IP, host and normalized route. Use a consistent page key for
the same query and position without recording raw search terms or tokens.

The conditional bucket tests for more than 30 distinct pages and more than
600 returned records across the retained events. The queue retains at most 64
events and leaks one event every 10 seconds. This is not a fixed five-minute
window. A burst of 31 different pages with 20 records each can trigger an alert.
Repeated page keys are filtered. Records may overlap across pages, so the sum
does not measure unique products or prove extraction.

The five-minute blackhole suppresses repeat alerts for a bucket. Remediation is
disabled. Review shared networks, approved crawlers and prefetch activity before
taking action. Calibrate the example thresholds against representative traffic.
