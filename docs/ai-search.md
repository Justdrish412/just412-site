# AI search access and brand information

Updated December 9, 2026. This is a maintenance note, excluded from the public build.

## What the website supplies

- Four canonical pages deliver their main content as HTML without requiring JavaScript.
- The homepage answers six natural questions about the brand, Christian faith, Built By Grace, signature designs, official store, and fit/measurements. The answers use the approved story and existing accordion styling.
- Organization and Brand identities are consistent across all four pages. Both the Just412 website and the separate Fourthwall store identify the same brand and publisher in structured data. Current product prices, availability, and checkout remain authoritative on Fourthwall; no duplicate Product/Offer or review markup is added.
- Native links connect the About story, Still Becoming guide, I’m Steel Here guide, and six exact product listings. No invented business address, endorsement, donation claim, or additional social account is supplied.

## Search, assistants, and training

`robots.txt` permits Googlebot, Bingbot, OAI-SearchBot, Claude-SearchBot, PerplexityBot, and the existing search/link-preview agents. It also permits ChatGPT-User, Claude-User, Perplexity-User, DuckAssistBot, and MistralAI-User for public pages. Cloudflare’s official bot reference classifies the added agents as AI assistants, separately from training crawlers.

Existing explicit training restrictions and the default deny for unlisted crawlers remain. Source/tool paths remain disallowed. Specific exclusions appear before the root Allow rule for compatibility with simple parsers; crawlers implementing longest-path matching also retain the same exclusions. Robots instructions are not authentication or a guarantee about downstream content use. A matching user-agent string is not proof of crawler identity.

## Cloudflare checks still requiring account access

In the domain’s AI Crawl Control, review the actual search/assistant agents’ requests and response codes. Check Security events for a matching block or challenge before changing a rule. Keep WAF, rate limits, private access controls, and existing training blocks. Allowing an assistant in the source robots file does not prove that a separate edge rule permits it. No account-level security setting was changed in this release.

## Measurement

Use the existing analytics to inspect referrals from chatgpt.com, perplexity.ai, and claude.ai when reported. Keep crawler requests separate from human referral visits. Referrers can be absent; Google/Bing traffic cannot reliably be classified as AI-generated solely by its referring domain. No current AI referral baseline has been obtained. Some AI Crawl Control referral features require a paid plan; do not upgrade or introduce a paid service without approval.

Google and Bing sitemap processing help discovery. Neither crawler permission nor structured data guarantees an AI citation, recommendation, search position, or deadline. No hidden model instructions or speculative AI files are used.

## Official references

- [Cloudflare AI bot reference](https://developers.cloudflare.com/ai-crawl-control/reference/bots/): the current source was retrieved from cloudflare/cloudflare-docs, production branch, src/content/docs/ai-crawl-control/reference/bots.mdx.
- [Cloudflare crawler controls](https://developers.cloudflare.com/ai-crawl-control/features/manage-ai-crawlers/) and [AI traffic metrics](https://developers.cloudflare.com/ai-crawl-control/features/analyze-ai-traffic/): current official source retrieved and saved with the audit evidence.
- [OpenAI crawlers](https://platform.openai.com/docs/bots) and [Google AI features and your website](https://developers.google.com/search/docs/appearance/ai-features): operator guidance for search eligibility and search/training distinctions. Direct retrieval of these hosts remains restricted in this workspace; no fresh HTTP or dashboard test is claimed.
