Detects password guessing against [Radicale](https://radicale.org)
(CalDAV/CardDAV): more than 5 failed logins from one IP, with one failure
forgiven every 2 minutes (roughly 6 failures within 10 minutes).

Radicale is often set up to authenticate against IMAP, Dovecot or LDAP, so
these failures are usually guesses at mail or directory passwords.

> Contribution by https://github.com/Tntdruid
