## Matrix/Synapse media thumbnail whitelist

Parser whitelist for successful media thumbnail requests to a Matrix/Synapse homeserver.

Matrix clients load the avatars and previews of a room in a burst. The thumbnails have no file extension, so they are not detected as static resources and easily trigger `crowdsecurity/http-crawl-non_statics`.

Whitelisted are only `GET` requests answered with `200` or `304` on one of these endpoints:

| Path | Note |
| --- | --- |
| `/_matrix/client/v1/media/thumbnail/{serverName}/{mediaId}` | current endpoint |
| `/_matrix/media/v3/thumbnail/{serverName}/{mediaId}` | deprecated, still used by clients (e.g. Element) for older media |

The server name, the media ID and the query string are restricted to the characters the spec allows (the endpoint only takes `width`, `height`, `method`, `animated`, `allow_remote`, `timeout_ms` and `allow_redirect`). A thumbnail request carrying anything else, such as a scanner payload in the query string, is processed by all scenarios as usual. The same applies to failed thumbnail requests (`4xx`) and any other Matrix path.

This works the same way as the Nextcloud Photos preview rule in `crowdsecurity/nextcloud-whitelist`. A postoverflow is not suitable here, because `http-crawl-non_statics` only keeps the last 5 events of an overflow (`cache_size: 5`), so it could not verify the whole crawl.

Use it together with `pscriptos/matrix-whitelist` (postoverflow), which covers known `http-probing` false positives.
