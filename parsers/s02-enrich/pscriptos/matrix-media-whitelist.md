## Matrix/Synapse media thumbnail whitelist

Parser whitelist for successful media thumbnail requests to a Matrix/Synapse homeserver.

Matrix clients load the avatars and previews of a room in a burst. The thumbnails are served under `/_matrix/client/v1/media/thumbnail/{serverName}/{mediaId}` without a file extension, so they are not detected as static resources and easily trigger `crowdsecurity/http-crawl-non_statics`.

Only `GET` requests answered with `200` or `304` on exactly this path are whitelisted. Failed thumbnail requests (`4xx`) and any other Matrix path are still processed by all scenarios.

This works the same way as the Nextcloud Photos preview rule in `crowdsecurity/nextcloud-whitelist`. A postoverflow is not suitable here, because `http-crawl-non_statics` only keeps the last 5 events of an overflow (`cache_size: 5`), so it could not verify the whole crawl.

Use it together with `pscriptos/matrix-whitelist` (postoverflow), which covers known `http-probing` false positives.
