## Immich whitelist

Parser whitelist for false positives caused by legitimate Immich clients (web app and mobile apps) behind a reverse proxy.

While scrolling the timeline, the Immich apps fetch dozens of distinct asset URLs per second. Asset and album IDs are part of the path, so every request of such a burst is a distinct URL.

### `crowdsecurity/http-probing`

The scenario counts 10 distinct paths within 10 seconds (`capacity: 10`) and only counts requests answered with `404`, `403` or `400`. A timeline load exceeds the capacity as soon as a few thumbnails fail:

| Status | Path | Reason |
| --- | --- | --- |
| `404` | `/api/assets/{assetId}/thumbnail` | The thumbnail is missing: the asset was deleted or purged from the trash while clients still reference it, or thumbnail generation has not finished yet. |
| `403` | `/api/assets/{assetId}/thumbnail` | The asset still exists, but access was revoked (e.g. partner sharing was stopped); Immich answers `403`. |

### `crowdsecurity/http-crawl-non_statics`

The scenario counts 40 requests with a distinct last path segment (`file_name`, `capacity: 40`) when they arrive faster than one every 0.5 seconds (`leakspeed: 0.5s`). Album, asset info and original requests end in the UUID itself, so browsing a library is always a distinct-URL burst (57 requests over ~8 seconds in [crowdsecurity/crowdsec#3561](https://github.com/crowdsecurity/crowdsec/issues/3561)):

| Status | Path | Reason |
| --- | --- | --- |
| `200`/`304` | `/api/albums/{albumId}` | The album list and partner timelines fetch every album. |
| `200`/`304` | `/api/assets/{assetId}(/original)?` | Opening the details of an asset and viewing or downloading assets fetches the asset itself and its original. |
| `403`/`404` | `/api/albums/{albumId}`, `/api/assets/{assetId}(/original)?` | Deleted or no longer shared albums and assets answer like any other client request. |

### Safety

- Asset and album IDs are UUIDs: only validly shaped ones are whitelisted, so scanners cannot produce matching URLs without knowing real IDs.
- The query string is restricted to the characters Immich sends (`[A-Za-z0-9_=&-]`, e.g. `?size=preview`, `?key=<share key>` or `?edited=true`); requests carrying encoded payloads such as `?size=%3Cscript%3E` are processed by all scenarios as usual.
- User agents are not checked: an attacker spoofing an Immich user agent still needs a validly shaped UUID to get an event whitelisted.
- Only `GET` requests to Immich's own `/api/assets` and `/api/albums` namespace are affected.

### Not whitelisted on purpose

- Successful (`200`/`304`) thumbnail requests: the last path segment is always `thumbnail`, so they are not distinct for `http-crawl-non_statics` and do not need whitelisting.
- The legacy pre-1.83 endpoint `/api/asset/thumbnail/{id}`.
- `401` responses: they are a sign of failed authentication (e.g. an expired token or a client spraying API keys).
- `400` and `5xx` responses, non-`GET` requests and any other path, including authentication endpoints: brute force detection keeps seeing them.
