Parses the [OpenCloud](https://opencloud.eu) proxy access log (JSON) and finds failed logons to the built-in identity provider.

A failed logon is a `POST` to `/signin/v1/identifier/_/logon` with status `204`.
The client address comes from the `remote-addr` field.

Use the label `type: opencloud` in the acquisition.
