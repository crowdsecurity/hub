# AppSec Fake Bots

Blocks requests whose user-agent claims to be a well-known bot (Googlebot, Bingbot, GPTBot, facebookexternalhit, ...)
while the source IP cannot be verified as belonging to that bot, and bans the clients that keep doing it.

A bot is verified the same way as in the [appsec-bot-challenge-good-bots](https://app.crowdsec.net/hub/author/crowdsecurity/collections/appsec-bot-challenge-good-bots)
exemptions: against the IP ranges, ASN or forward-confirmed reverse DNS published by the bot operator.

## What it contains

 - [appsec-fake-bots](https://app.crowdsec.net/hub/author/crowdsecurity/waf-configurations/appsec-fake-bots)
   (appsec-config): blocks the request when the user-agent matches a known bot but the source does not.
   Covered bots: googlebot, googleother, bingbot, applebot, amazonbot, yandex, baidu, yahoo, sogou, qwant,
   babbar, duckduckbot, ahrefs, semrush, lumar, seznam, naver, internet-archive, petalbot, mediapartners-google,
   google-adsbot, gptbot, openai-searchbot, openai-chatgpt-user, openai-adsbot, perplexitybot, perplexity-user,
   anthropic, commoncrawl, mistralai-index, mistralai-user, duckassistbot, youbot, meta, discord, telegram,
   twitterbot, pinterest, linkedin, flipboard, iframely.
 - [appsec-fake-bot](https://app.crowdsec.net/hub/author/crowdsecurity/scenarios/appsec-fake-bot)
   (scenario): bans an IP after repeated blocked impersonation attempts.

## Before enabling

 - Tools that deliberately send a crawler user-agent (SEO audit tools set to "Googlebot", your own monitoring
   scripts, ...) will be blocked and eventually banned. Allowlist their IPs if you use them.
 - Bots verified by reverse DNS (Googlebot, Bingbot, Applebot, ...) depend on DNS resolution: if the lookup fails,
   the genuine crawler is treated as a fake one until the negative cache entry expires. The scenario tolerates a few
   such hits before banning.
 - If crowdsec sits behind a reverse proxy or CDN, make sure the remediation component forwards the real client IP,
   otherwise every bot request appears to come from the proxy and is blocked.

## Usage

This collection is not installed by any default collection. Install it, then add the appsec-config to your
AppSec acquisition, alongside your existing configs:

```yaml
appsec_configs:
  - crowdsecurity/appsec-default
  - crowdsecurity/appsec-fake-bots
```
