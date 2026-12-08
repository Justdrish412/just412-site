# Just412™ — Built By Grace

Static HTML/CSS/JavaScript for Just412. Fourthwall handles product options, current prices, checkout, and fulfillment. No store credentials or second checkout live in this project.

## Public pages

- `/`: brand introduction and six public Foundation Drop 001 listings.
- `/about`: Justin’s approved testimony, family, mission, and Find Help section.
- `/still-becoming`: design meaning and the two official hoodie links.
- `/im-steel-here`: design meaning and the four color/fit listing links.

Keep `assets/just412-logo.png` unchanged. WebP derivatives preserve the approved campaign/family/bridge compositions; original photos remain in the repository. Preserve the user-approved front/back photo mappings. Historical prototypes are not current product data.

## Check, package, and preview

Only Python 3 is required; no build packages or API keys.

```sh
python scripts/check_site.py
python scripts/build_site.py
python scripts/serve_preview.py --directory dist --port 8765
```

The preview binds to `127.0.0.1:8765` on that computer and adds a noindex response header. Stop with Ctrl+C. It models local aliases and redirects; it is not a hosted sign-in gate or proof of Cloudflare edge behavior.

`dist/` contains current public pages, required assets, and font licenses. Prototypes, screenshots, source videos, notes, tests, and tools are excluded. Optional read-only HTTP checks after deployment: `python scripts/check_site.py --live`. These do not prove access by verified crawlers.

## Deployment and maintenance

The existing Cloudflare Pages production branch is **`just412-preview`**, despite its name. The maintained source and checks are on **`codex/seo-aeo-geo-audit`**. Build with `python scripts/build_site.py`. The approved static contents of `dist` are published at the root of production branch `just412-preview`, preserving the existing buildless Cloudflare deployment settings. Do not point that publication branch at a `dist` output directory; it contains the compiled files at its root. See [the deployment checklist](docs/deployment-checklist.md).

Homepage starting prices are not a live feed. Recheck Fourthwall and update the site whenever prices, sizes, photos, or visibility change. The guides do not repeat prices or availability; no Product/Offer schema duplicates Fourthwall’s transactional data.

No fake ownership tokens ship. Real Google/Bing public verification tokens can be staged with `python scripts/prepare_verification.py --google TOKEN --bing TOKEN`; omit flags not provided. Check, build, review, and deploy separately.

The crawler policy opens specific search/answer/link-preview bots and retains default-deny and explicit training restrictions. Cloudflare-managed robots content and security settings need separate inspection. Organization schema uses owner-confirmed Instagram/TikTok handles; Facebook share redirects still need resolution. No address, founding date, reviews, ratings, manufacturing location, or charitable affiliation is invented.
