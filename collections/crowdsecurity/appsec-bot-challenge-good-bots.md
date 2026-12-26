# AppSec Bot Challenge — Good bots

Part of the [appsec-bot-challenge](https://app.crowdsec.net/hub/author/crowdsecurity/collections/appsec-bot-challenge)
bundles. It exempts **network-verified** good bots from the challenge — a bot is exempted only when it can
be verified by dns or ip range, so a spoofed user-agent alone is never enough.

## What it contains

Per-family exclusion configs (each declares its datafiles and exempts the matching bots):

 - [appsec-bot-challenge-exclude-search-engines](https://app.crowdsec.net/hub/author/crowdsecurity/waf-configurations/appsec-bot-challenge-exclude-search-engines)
   — googlebot, googleother, bingbot, applebot, amazonbot, yandex, baidu, yahoo, sogou, qwant, babbar,
     duckduckbot, ahrefs, semrush, lumar, seznam, naver, internet-archive, petalbot
 - [appsec-bot-challenge-exclude-ai-crawlers](https://app.crowdsec.net/hub/author/crowdsecurity/waf-configurations/appsec-bot-challenge-exclude-ai-crawlers)
   — gptbot, openai-searchbot, openai-chatgpt-user, openai-adsbot, perplexitybot, perplexity-user,
     anthropic, mistralai-index, mistralai-user, duckassistbot, youbot, commoncrawl
 - [appsec-bot-challenge-exclude-google-ads](https://app.crowdsec.net/hub/author/crowdsecurity/waf-configurations/appsec-bot-challenge-exclude-google-ads)
   — mediapartners-google (AdSense / Ad Manager), google-adsbot (AdsBot-Google, AdsBot-Google-Mobile)
 - [appsec-bot-challenge-exclude-wikimedia-citation](https://app.crowdsec.net/hub/author/crowdsecurity/waf-configurations/appsec-bot-challenge-exclude-wikimedia-citation)
   — wikimedia-citoid (Citoid/WMF), wikimedia-zotero-translation-server (ZoteroTranslationServer/WMF)
 - [appsec-bot-challenge-exclude-google-tools](https://app.crowdsec.net/hub/author/crowdsecurity/waf-configurations/appsec-bot-challenge-exclude-google-tools)
   — google-inspectiontool (Google-InspectionTool), google-site-verification (Google-Site-Verification)
 - [appsec-bot-challenge-exclude-social](https://app.crowdsec.net/hub/author/crowdsecurity/waf-configurations/appsec-bot-challenge-exclude-social)
   — meta, discord, telegram, twitterbot, pinterest, linkedin, flipboard, iframely
 - [appsec-bot-challenge-exclude-monitoring](https://app.crowdsec.net/hub/author/crowdsecurity/waf-configurations/appsec-bot-challenge-exclude-monitoring)
   — uptimerobot, cookiebot, datadog, pagerduty

## Usage

Installed automatically by the [appsec-bot-challenge](https://app.crowdsec.net/hub/author/crowdsecurity/collections/appsec-bot-challenge)
bundle and its [strict](https://app.crowdsec.net/hub/author/crowdsecurity/collections/appsec-bot-challenge-strict) /
[permissive](https://app.crowdsec.net/hub/author/crowdsecurity/collections/appsec-bot-challenge-permissive) variants.
Install it on its own to add just these exemptions, or enable individual family configs if you don't want
them all.
