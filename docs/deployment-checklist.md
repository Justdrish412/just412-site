# Deployment and account handoff

The owner authorized the rollout on December 8, 2026. This checklist also describes future releases, which need their own task authorization.

## Release

1. Review the updated introduction, About mission bridge copy, six brand questions, and two collection guides. Approved testimony, logo, navigation, art Coming Soon section, and checkout remain intact. See [AI search access](ai-search.md) for crawler and assistant distinctions.
2. Fetch `Justdrish412/just412-site`; confirm the latest production branch `just412-preview` and maintained source branch `codex/seo-aeo-geo-audit`. Build from source. Publication commits contain the exact built files at the production branch root; preserve the previous publication commit as parent and do not force-push.
3. Run `python scripts/check_site.py` and `python scripts/build_site.py`. Inspect `dist`, which excludes old prototypes and repository notes.
4. Preserve the existing Cloudflare Pages project `just412-site` and its buildless root publication settings. Publish only the tested `dist` contents at the root of `just412-preview`. Keep development files on the source branch. No dashboard build-setting or DNS change is needed for this release. A future change to a source-build pipeline must be separately coordinated and tested.
5. Publish only after the owner approves the changes and deployment approach. No product prices, visibility, artwork, variants, or checkout are changed by this release.
6. Confirm the resulting deployment references the approved commit. Logged out, require 200 responses and real page content at `/`, `/about`, `/still-becoming`, `/im-steel-here`, plus valid XML at `/sitemap.xml`. None of the public content responses should contain noindex/nofollow headers or meta tags, login pages, or bot challenges.
7. Inspect live `/robots.txt`, including Cloudflare-injected directives. Confirm legitimate verified Googlebot, Bingbot, and OAI-SearchBot are not blocked in bot/security events. A spoofed user-agent test does not verify bot identity. Narrowly correct only a responsible blocking rule after review; do not turn off WAF, rate limits, training restrictions, or private access controls.
8. Check all six product links, current photos/prices/fits, main Shop link, policy links, and product selection through checkout without paying. Check old HTML/prototype redirects and a real 404. Check the Pages hostname has noindex while the custom domain does not. Noindex is not an authentication gate.
9. If both `www` and apex still serve pages, review a permanent `www.just412.com` → `https://just412.com` zone Redirect Rule preserving path/query. Pages `_redirects` does not support domain-level redirects. Test for loops; canonical tags already identify the apex host.
10. Complete search verification and sitemap submission below, then record the observed results. Search engines control indexing and snippets; no update date is guaranteed.

## Search verification and both sitemaps

**Google, main site:** create/use a Domain property for `just412.com` and add Google’s exact DNS TXT value in Cloudflare, or use a URL-prefix property for `https://just412.com/` with its actual HTML meta token. For the latter, `scripts/prepare_verification.py --google TOKEN` prepares source edits. No placeholders are installed. A Domain property covers `www`; separate URL-prefix properties may be needed otherwise.

**Google, Fourthwall:** create a separate **URL-prefix** property for `https://just412-shop.fourthwall.com/`. You do not control the `fourthwall.com` DNS zone. In Fourthwall **Site design → Style → Edit HTML code**, enable header code, add Google’s actual HTML tag while preserving existing code, save, and Verify. Fourthwall recommends HTML tag rather than HTML file verification.

After checking HTTP status and XML, submit each sitemap in its own matching property:

- `https://just412.com/sitemap.xml`: deployed; contains only the four canonical brand pages. The owner reported Bing status Success on December 9.
- `https://just412-shop.fourthwall.com/sitemap.xml`: the owner confirmed Google status Success and supplied a Bing Success screenshot with 13 discovered URLs, zero errors and warnings on December 9. The screenshot of the XML shows the six intended product URLs. These are owner-provided results, not independent workspace HTTP checks or proof that all pages are indexed.

**Bing:** import verified Search Console properties when offered, or verify each site separately. `--bing TOKEN` stages the main site’s real `msvalidate.01` value; the store token belongs in Fourthwall header code. Submit both matching sitemaps and inspect crawl/index status. Improved Bing discovery does not guarantee DuckDuckGo’s snippet or timing.

## Analytics and Merchant Center

- Preserve existing Cloudflare Web Analytics. Check the deployed beacon before adding a duplicate. Export date-filtered visits/pageviews, referrers/devices, and performance data. Visits are not necessarily unique people.
- Use Search Console/Bing for organic impressions, clicks, CTR, queries, and average position. Missing account data is not zero traffic.
- Fourthwall reports Google Analytics is not connected. An owner-controlled free GA4 property is optional and requires authorization. If connecting across both domains, test attribution, cross-domain navigation, consent, checkout events, and duplicates before claiming a conversion funnel. No measurement ID or tracking script has been invented.
- Fourthwall documents a public product feed at `https://just412-shop.fourthwall.com/.well-known/merchant-center/rss.xml`. An owner-controlled Merchant Center account can use it for eligible free listings. Verify its live XML, only intended Public products, currencies, current prices, shipping, and returns first. Do not create a stale duplicate feed or start ads. Fourthwall’s YouTube-managed Merchant Center is a separate mechanism; its absence does not prove the owner has no external account.
- The GitHub Actions workflow runs static checks/builds on PRs and source-branch pushes. It has no schedule, secrets, publishing, or paid service. Weekly monitoring is an optional next step requiring an approved schedule and access.

## Rollback

Keep the previous approved Cloudflare deployment and commit available. Roll back through that existing project if the release breaks navigation or store links; do not change checkout or product settings to compensate. A rollback may restore the old indexing restrictions, so correct the issue and retest before releasing again.
