# Blog plan: buffermint.com/articles

Research lane `t-20261029-blog-research-seo`, 2026-10-29. Topics 33–47 and the plan check come from `t-20261031-blog-topics-research`, 2026-10-31. The article lanes (`t-20261029-blog-articles-1`, `-2`), the refresh lane (`t-20261029-blog-refresh-old-posts`) and the scheduled post lanes (`company/templates/blog-post.md`) all work from this file. **Replanned 2026-12-01 by lane `t-20261201-landing-blog-replan-evergreen-research-l` on the owner's new bar (rules below): open topics scored against it, failures parked with a reason, topics 48–60 added, and a [ranked queue](#ranked-queue-2026-12-01) that the scheduled post takes from.** **Update the topic's `Status:` when you start (`writing`) and when you publish (`published <date>`).** `tests/posts.test.mjs` enforces the mechanical half of the rules below on every post dated 2026-10-29 or later, and on every post with `updated:`.

## Editorial rules (the owner's, 2026-12-01; every lane and review holds to them)

The owner, 2026-12-01: "this is new info but not sure if anyone cares about it. We need to write better evergreen blogs but no ai slop and nothing useless. There has to be some research angle and new thing shared." The posts that prompted it were rule explainers (GST on exports, EU VAT, e-invoicing, sender rules). The full workflow is `company/blog-workflow.md`, "The bar for a topic".

**The bar: a topic is written only if it passes all four tests, checked before research starts.** One miss: take the next topic in the [ranked queue](#ranked-queue-2026-12-01).
1. **Someone cares.** A question many people keep asking, shown by demand evidence quoted in `research.md`: Content studio's keyword research (`keywords.json`), the stats of our own tools and posts, questions people ask in public. A rule or news item few readers act on is not a topic, however new it is.
2. **Evergreen.** Still worth reading in two years with small updates. News, a deadline, a rule for one country or a price list that dates in months fails, unless the lasting question is the post and the dated part is one updatable section.
3. **A research angle of our own.** Something we measured, tested, counted or worked out: a benchmark, an experiment, a data set we gathered, a calculation readers can check. A summary of other people's pages is not research, however many sources it has.
4. **Something new shared.** The reader leaves with a finding, number, method or file they could not get from the pages already ranking. Write it as one sentence in `research.md` (`## New angle`) before drafting; if that sentence could sit in any other post on the topic, stop.

Every open topic below carries a **Bar** line with the four verdicts, and every topic from 48 on names its lasting question, demand, experiment and expected finding. The review lane rejects a post that misses any of the four; it doesn't patch it.

**Writing rules:**
- **No AI slop.** No filler intro, no padding to reach a length, no list of obvious tips, no section that restates the one before it, no "in today's fast-paced world". A shorter post that is all finding beats a longer one. Lead with the finding.
- **Show the work.** Say what we measured, on what, with which tool and version, and on what date; publish the script, data file or calculation where it fits, so a reader can rerun it. Numbers carry the argument.
- **Never copy.** No passage longer than a sentence from any source: paraphrase and cite. Quotes stay under 25 words, attributed and linked. Never invent a number, quote, study, company or person. Every fact links to its source in the text and again in `## Sources`. Sources back the facts around the finding; they never stand in for it.
- **For the readers.** Concrete steps, real numbers, examples a small team or a tools user can act on.
- **Public copy stays neutral.** We're "BufferMint, we build useful software". Link the free tools where they genuinely help the reader. Write about third-party examples, never about our own plans, and mention only what is already public on buffermint.com. In this plan, another tool site is "a competitor"; a post may name what it tested.
- **Dates.** Write what's true on the publish date, and say "as of <month year>" for prices and stats. Keep anything that dates fast in one section that a refresh can replace.

### What `tests/posts.test.mjs` checks (so a lane can't merge a thin post)
- Title ≤ 65 characters, and `seo_description` 70–160 characters.
- At least 700 words of body, not counting `## Sources`: a floor against stubs, not a target. It was 1,200 until 2026-12-01; it came down with the owner's "no ai slop" rule so that no post pads to reach it. The review judges whether every section earns its place.
- A `## Sources` section linking at least 4 distinct external sites (subdomains of one publisher count once).
- At least 2 internal links to distinct pages, outside Sources.
- Alt text on every image (`![alt](…)`, `<img alt>`, `<x-image alt|caption>`).
- No lorem/TODO/TBD/XXX/`[insert …]`/`{{SLOT}}` placeholders. ("Coming soon" in prose is allowed: a vendor's roadmap can say it; the review catches a stub section.)
- A `keyword:` front-matter field, and no two posts (old ones included) share a title or a keyword.
- Every `/tools/` link in a post or an open topic is live and not hidden (`tests/blog-plan.test.mjs`, against `../buffermint-tools`; skipped, with the reason, when that checkout isn't there).
- `tests/blog-plan.test.mjs` checks the plan: every open topic has a Bar line, every parked one a reason, topics from 48 on name their lasting question, demand, experiment and expected finding, and the ranked queue holds at least 5 `todo` topics, each once (the brief tops it back up to 15 when fewer than 10 are left).
- The test can't judge whether the angle is new, whether the sources say what the post claims, or copying. The review lane checks those by hand, per the "Review" section of each task.

### Front matter for a new post
```yaml
---
title: "…"                 # ≤ 65 chars
seo_description: "…"       # 70–160 chars
keyword: compress pdf to 100kb   # the topic's target keyword below; unique across posts
featured_image: assets/img/uploads/<file>.jpeg      # ≤1600 px, with a .webp copy next to it
featured_thumbnail: assets/img/uploads/<file>.jpeg
author: Rishabh Pandey
show_meta: true
section: postContent
published: true
date: 2026-11-02
category: startup_ideas    # optional: idea_validation | startup_ideas (config.php)
extends: _layouts.post
---
```
A refresh adds `updated: <date>` and keeps `date:`. Updating shows "Updated on …" under the publish date and drives the JSON-LD `dateModified`, `article:modified_time`, the feed's `<updated>` and the sitemap `lastmod`.

### Voice (from the current home, about and post copy)
- Plain, short sentences in first person plural ("we"). Concrete before abstract: say what we did and what happened.
- No hype words ("revolutionary", "game-changer", "ultimate"), and no exclamation marks. Titles state the finding or the question, not "The Ultimate Guide to …".
- Numbers carry the argument, each with its date and source. Where a number is ours, say how we measured it.
- British and American spelling both appear in old posts. New posts use American spelling (the readers are mostly US/global).
- Headings start at `##`; the layout renumbers old `###` starts, but new posts should be right in the source.

## Readers and what they use

1. **SaaS founders**: indie and small teams, often solo or non-technical. They are pricing, launching, staying compliant and paying for AI. The old posts (2021) speak to them in generic terms.
2. **People who use the free tools**: 752 in-browser tools (693 listed; `buffermint-tools/TOOL-STATUS.json`, 2026-10-28) across PDF, photo, video/audio, text, dev, SEO, business calculators and AI. Most visitors come for one task (compress a PDF, convert HEIC) and leave.

**Our own traffic (GoatCounter, read from `/var/log/caddy/stats.log`, 23–29 Oct 2026, our own and headless traffic excluded):**
- 530 counted pageviews in 7 days. The site is new to search, so the blog has to win long-tail queries first.
- Home 29; top tool pages: `/tools/dev/dummy-file-generator/` 13, `/tools/dev/binary-to-text/` 8, `/tools/files/unzip/` 4, `/tools/math/foot-pounds-to-newton-meters/` 4, `/tools/seo/product-schema-generator/` 4, `/tools/pdf/compress-pdf-to-100kb/` 3 (+ 8 use events: file, run, download).
- Blog: `/articles` 3; the busiest posts got 3 views each (10-predictions, how-to-get-successful-startup-ideas, why-speed-to-market, the-4-types-of-products).
- The API token (OWNER-TODO 3) would give referrers and per-day data; until then, rerun the log count (`python3 -I` over `stats.log`, `/count?p=` hits with status 2xx, no `b=` bot flag).

## How demand was measured

Our keyless keyword tooling (the workspace evidence CLI: `node planner.mjs assess --idea <file> --json --evidence`, METHOD.md §1; run 2026-10-29, cache `PLANNER_CACHE_DIR`):
- **Autosuggest level 1–5** (Google, Bing, YouTube): 5 = the whole phrase is suggested after typing only its first word on every engine; 4 = suggested from a shorter prefix on 2+ engines; 3 = on one engine; 2 = the phrase has completions but isn't suggested from a prefix; 1 = no trace. It proves people type the phrase, not how many. One-word head terms ("dmarc", "peppol") can't score above 2 by construction.
- **HN mentions**: stories + comments containing the exact phrase in the last 24 months (Algolia API). A founder/developer interest signal.
- **Wikipedia**: average monthly views of the matching article over the last 3 full months. Topic interest, not search volume. Shown only where the article really matches the topic.
- **Not available yet:** absolute search volume. Bing Webmaster keyword research and Search Console need the owner's setup (the evidence CLI's NEXT-STEPS A2–A4). When they exist, rerun `node planner.mjs demand` for each `now`/`next` keyword and put the volumes here.
- Full table: [Appendix A](#appendix-a-demand-evidence-2026-10-29).

## Topics (ranked)

### Ranked queue (2026-12-01)

The scheduled post takes the **first `todo` topic in this list**, best first; a topic stays listed when it moves on to `writing`, `published` or `parked`. When fewer than 10 `todo` topics are left here, the lane that notices adds new ones that pass the bar until 15 are left. Every one passes the four tests (its **Bar** line says how). Order = demand × how cheap and clean the experiment is on the VPS × how new the finding is. The `now`/`next`/`later` tags on the headings below are the 2026-10 bands, kept for history; this list replaces them. **2026-12-11:** 61–63 (candidates J, K, L of `company/research/blog-topics-2026-12b.md`) went in after 55, ahead of the older todo topics: that round ranks them its top three to write first, each has Content studio band high (100) with a wider cluster than 33, 34 or 51 got in Appendix C/D, and each experiment needs only what the VPS has (63: Pillow in a venv). **2026-12-30:** 64–66 (candidates Q, S, T of `company/research/blog-topics-2026-12c.md`, BM-1913) went in after 63, ahead of the older todo topics: that round ranks them its top three to write first (Q sleep cycle, S most common birthday, T how many emojis), each has Content studio band high (100) with a wide cluster (37, 79 and 31 ideas; 15 of T's 31 name a brand and are left out), and each experiment runs on open data with what the VPS has (Python stdlib; 65 also needs the England and Wales births table; 66's render test needs the older Noto Color Emoji releases, a download, and Playwright Chromium, installed, since HarfBuzz is not).

1. **48** How many pages is 1,000 words? We typeset it 48 ways
2. **53** How big is a 1-minute video, and which format is smallest
3. **55** PNG vs JPG file size, measured on four kinds of image
4. **61** How many time zones are there? We counted them in tzdata
5. **62** Does opening a CSV lose leading zeros? We tested 500 files
6. **63** Why is my .xlsx or .docx so large? We unzipped 300
7. **64** How long is a sleep cycle? Measured in 153 recorded nights
8. **65** What is the most common birthday? 21 years of US births
9. **66** How many emojis are there? We counted each way
10. **49** How many words is a 5-minute speech? Timed from 100 speeches
11. **52** OCR accuracy: what scan quality does to the error rate
12. **33** PDF to Word: what survives the conversion, measured
13. **34** Redacting a PDF: four methods tested with pdftotext
14. **51** How long to crack a password: the table, worked from benchmarks
15. **50** 128 vs 320 kbps: what an objective listening test hears
16. **54** How many photos fit in 1 GB? Counted on real camera files
17. **56** JPEG quality loss: what saving the same photo 100 times does
18. **35** UUIDv4 vs UUIDv7 in Postgres 18: our benchmark, reads included
19. **60** How 50 SaaS founders got their first 10 customers
20. **58** SaaS pricing page examples: what 100 small SaaS show
21. **57** How to find an available domain name: we checked 5,000
22. **38** Flesch Reading Ease: one text, different scores in every checker
23. **29** Testing file upload limits with dummy files (reframed: what a "25 MB" limit really holds)
24. **30** Transcribing audio privately: Whisper in the browser vs the cloud APIs
25. **36** Are AI detectors accurate? (with our own false-positive run)
26. **59** Micro-SaaS ideas: where 50 that make money got theirs
27. **37** Do QR codes expire? Static vs dynamic, and the fine print
28. **31** A privacy policy for a small SaaS: what GDPR Art. 13 asks and what generators miss
29. **45** Passport photo sizes by country, from each government's own page
30. **39** Compress a video for Discord: the math for the 20 MB limit
31. **44** Free trial conversion rates: why the benchmarks disagree
32. **21** LTV for a SaaS under a year old (only with the months-to-settle finding)

**Not in the queue:** 12 (EXIF, tested) passes but needs logged-in accounts on 8 apps; 20 (churn) is written: held by the owner 2026-12-01, released 2026-12-04 and dated 2026-11-28, it goes live when its review merges; 46 (AI bots in our logs) needs request logs for buffermint.com, which is served by Cloudflare Pages (the VPS Caddy logs only hold the preview host and GoatCounter hits). **Parked 2026-12-01 by the review**: 47 (weak demand, fails test 1 like 32). **Parked 2026-12-01** (Status says why): 22, 23, 24, 25, 26, 27, 32, 40, 41, 42, 43, 47. A parked topic comes back only with a new angle that passes all four tests.

**How the new topics were found (2026-12-01).** Content studio's keyword research, one `keywords.ideas` run per candidate ([Appendix D](#appendix-d-demand-evidence-2026-12-01)); our own article views, 23 Oct–4 Nov 2026 (GoatCounter, from the parent session's handoff): of 1,012 page views 87 were articles, almost all on 2021 founder posts (`when-is-the-right-time-to-launch-an-mvp` 8, `how-to-get-successful-startup-ideas` 7), while each new rule explainer had 2. Readers come for lasting questions (launching, ideas) and for tools, not for rules. Each candidate also had to have an experiment a lane can run on the VPS with open tools and our own.

**Where our tools fell short (each is a Later task in the handoff):**
- Content studio returned no keywords for long question seeds ("does saving a jpeg reduce quality", "how long to get first customer saas") and for "saas annual discount"; a shorter seed worked. It also matched the wrong Wikipedia article three times ("how long should a free trial be" → "Trial of Sam Bankman-Fried"; "how big is a 1 minute video" → a song; "best jpeg quality setting" → "JPEG XL"), so Wikipedia views are quoted only where the article matches.
- Content studio gives a band and a score, not search volume, like the older autosuggest levels; absolute volume still needs Search Console or Bing (owner setup).
- GoatCounter in `/var/log/caddy/stats.log` has 4,549 counted hits in total and only 0–3 views for most tool pages a new topic would link, too few to rank topics by; the dashboard at stats.buffermint.com (owner only) has the later paths.
- product-planner's demand data is for SaaS ideas, not blog questions; it gave nothing for these topics beyond what Appendix A and C already hold.

### 1. Compress a PDF to 100 KB without wrecking it · `now`
- **Keyword:** `compress pdf to 100kb`. Autosuggest level 4 (suggested after "compress pdf to" on Google, Bing and YouTube; 9/12/2 completions). Also `pdf compressor` (level 4, 21 Bing completions). Our page is one of the most-used tools (3 views + 8 use events in our first week of counting).
- **Reader / question:** someone whose upload portal (job, visa, exam, government form) rejects a PDF over 100 KB. Which setting gets under the limit and stays readable?
- **New angle:** our own benchmark (`buffermint-tools/QUALITY-DOCUMENTS.md`): to 100 KB, an 8-page photo PDF came out at 90 KB with SSIM 0.761, against Ghostscript's best of 100 KB at 0.676. A 10-page text report reached 97 KB with every word still extractable, where Ghostscript couldn't get under 150 KB. Show the trade-off (dpi vs. image quality vs. text) with before/after crops, and say which kinds of PDF can't reach 100 KB at all (scans with many pages).
- **Sources:** Ghostscript pdfwrite docs (ghostscript.com/docs), Adobe Acrobat help on reducing PDF size (helpx.adobe.com), the PDF Association on image compression in PDF (pdfa.org), qpdf manual (qpdf.readthedocs.io), and 2+ official portals that state a 100 KB limit in their instructions (e.g. Indian exam/visa portals; cite the page itself).
- **Internal links:** /tools/pdf/compress-pdf-to-100kb/, /tools/pdf/compress-pdf-to-size/, /tools/pdf/compress-pdf/, /tools/photo/compress-image-to-100kb/, /tools/pdf/grayscale-pdf/.
- **Status:** published 2026-10-23 (dated; went live 2026-10-30) → `/articles/compress-pdf-to-100kb` (own Ghostscript 10.06 resolution sweep on the benchmark corpus, KB per page at 36–150 dpi; font hinting measured at 81% of the report's font bytes)

### 2. Are online PDF converters safe? We watched where the file goes · `now`
- **Keyword:** `are online pdf converters safe`. Level 4 (suggested after "are online pdf" on Google and Bing).
- **Reader / question:** a tools user with a contract, payslip or ID scan. Does the file leave my computer, and what happens to it?
- **New angle:** a repeatable test. Open DevTools → Network on 6 popular PDF sites and on ours, run the same task, and record whether the file is uploaded (request size), to which host, and what each privacy policy says about retention. Put the findings next to the documented incident: Cybernews found 89,062 user files exposed by two PDF services in 2024 (check the original report). Readers get a 2-minute check they can run on any tool.
- **Sources:** the Cybernews research article (cybernews.com; find the original), TechRadar coverage (techradar.com/pro/security/two-top-pdf-tools-have-been-found-leaking-user-documents-and-data-online, found 2026-10-29), BGR (bgr.com/tech/online-pdf-converters-leaked-thousands-of-user-uploaded-documents, found 2026-10-29), each tested site's privacy policy (dated), MDN on the File API (developer.mozilla.org), the UK NCSC or CISA guidance on handling sensitive documents.
- **Internal links:** /tools/pdf/, /tools/pdf/redact-pdf/, /tools/pdf/protect-pdf/, /tools/photo/exif-stripper/, post 2 ↔ topic 12.
- **Status:** published 2026-10-08 (dated; went live 2026-10-30) → `/articles/are-online-pdf-converters-safe` (own Playwright run 29 Oct 2026, one per site: iLovePDF, Smallpdf, PDF24 and Sejda uploaded 0.8–2.5 s after the file was chosen; FreeConvert after Compress, 224 hosts contacted; Adobe refused the headless browser; ours no upload)

### 3. The EU AI Act for a small SaaS that calls an LLM API · `now`
- **Keyword:** `eu ai act` (level 4; HN 349 mentions/24 mo; Wikipedia "Artificial Intelligence Act" 10,986 views/mo), `eu ai act small business` (level 3).
- **Reader / question:** a 1–5 person SaaS with an AI feature built on a third-party model, selling to EU users. What applies to me, and from when, now that the Digital Omnibus has changed the dates?
- **New angle:** the sources disagree. Early-2026 commentary says the 2 August 2026 transparency duties hold; later reports say the omnibus (adopted June 2026) moved Annex III high-risk duties to 2 December 2027 and gave systems already on the market until 2 December 2026 for marking. Reconcile them from the Official Journal text, then give a dated checklist for the "deployer of a general-purpose model" case: Art. 4 AI literacy (in force since Feb 2025), Art. 50 disclosure, what does *not* apply. Show which sources were right and why the others went wrong (they predate the final text).
- **Sources:** Regulation (EU) 2024/1689 on EUR-Lex, the omnibus amending act in the Official Journal (eur-lex.europa.eu), the European Commission AI Act Service Desk / FAQ (digital-strategy.ec.europa.eu), DLA Piper (knowledge.dlapiper.com, found 2026-10-29), Stephenson Harwood (perspectives.stephensonharwood.com/post/102msaw, found 2026-10-29), JD Supra (jdsupra.com/legalnews/eu-legislators-agree-to-delay-for-high-5617765, found 2026-10-29).
- **Internal links:** /tools/ai/pii-redactor/, /tools/ai/llm-cost/, /articles/how-ai-and-machine-learning-is-changing-the-saas-space, topic 6.
- **Status:** published 2026-10-15 (dated; went live 2026-10-30) → `/articles/eu-ai-act-small-saas-llm-api` (proposal vs. final Regulation (EU) 2026/1744 table, dated checklist, SME fine table)

### 4. Does the European Accessibility Act apply to your small SaaS? · `now`
- **Keyword:** `european accessibility act` (level 4; Wikipedia 1,080 views/mo; HN 20). The longer `european accessibility act saas` has no autosuggest trace (level 1), so target the head term and answer the SaaS question in the H2s.
- **Reader / question:** a small SaaS selling to EU consumers. Am I exempt as a microenterprise, and if not, what do I fix first?
- **New angle:** (a) a decision tree built from the directive text. Sources disagree on which article holds the microenterprise exemption (Art. 4(5) vs. Art. 22 in different guides) and on whether both tests (<10 staff *and* ≤€2M) apply, so settle it from EUR-Lex. (b) Our own fix log: axe-core on buffermint.com went from 76 to 0 violations across 29 pages (light and dark), plus what the violations were (heading order, contrast, landmarks, an aside in main) and what each fix took (`buffermint-landing/STATUS.md`, 2026-10-25).
- **Sources:** Directive (EU) 2019/882 on EUR-Lex; Ireland's CCPC microenterprise guidelines (ccpc.ie, found 2026-10-29); the European Commission EAA page; W3C WAI on WCAG 2.1 and EN 301 549 (w3.org/WAI); Level Access on 2026 enforcement (levelaccess.com/blog/eaa-compliance-in-2026…, found 2026-10-29). Treat fine figures from vendor blogs as unverified.
- **Internal links:** /tools/design/contrast-checker/, /tools/design/color-blindness/, /tools/seo/heading-checker/, /tools/health/color-blind-test/, topic 26.
- **Status:** published 2026-10-25 (dated; went live 2026-10-30) → `/articles/european-accessibility-act-small-saas` (decision tree from Art. 2, 3(23), 3(30), 4(5), 14, 32; the exemption is Art. 4(5) with the definition in 3(23), both tests apply; ACM's 61% webshop finding; our axe fix log)

### 5. Merchant of record fees at $9, $29 and $99 a month, worked out · `now`
- **Keyword:** `merchant of record` (level 4; HN 84), `paddle vs stripe` (level 4).
- **Reader / question:** a founder choosing how to take payments and handle sales tax. What does each provider keep from my actual price, and what do I get for it?
- **New angle:** most comparisons online are written by one of the competitors (Dodo's blog writes most of the search results). We work out a neutral table from each provider's own pricing page: fee per sale and per $1,000 of revenue at $9, $29 and $99. It includes the small-ticket penalty (Paddle's 5% + 50¢ is 10.6% of a $9 sale; Paddle asks under-$10 sellers to contact them for pricing, *read 2026-10-29*), tax filing coverage, payouts to India, and when plain Stripe + Stripe Tax is cheaper.
- **Sources:** paddle.com/pricing *(read 2026-10-29)*, lemonsqueezy.com/pricing, polar.sh docs on fees, dodopayments.com/pricing, creem.io pricing, stripe.com/pricing and Stripe Tax pricing, flaviocopes.com/payment-provider-fees (found 2026-10-29; an independent calculation to compare with). Date every price "as of <month year>".
- **Internal links:** /tools/business/mrr-calculator/, /tools/business/profit-margin-calculator/, /tools/business/vat-calculator/, /tools/business/pricing-tier-calculator/, topic 18.
- **Status:** published 2026-10-05 (dated; went live 2026-10-30) → `/articles/merchant-of-record-fees` (six pricing pages read 29 Oct 2026; fee per sale at $9/$29/$99 for US and non-US cards; $2,900 MRR example incl. Stripe Tax Complete; break-evens)

### 6. What an AI feature really costs per user · `now`
- **Keyword:** `llm cost calculator` (level 4), `llm api pricing` (level 3; HN 7), `token counter` (level 3; HN 37).
- **Reader / question:** a founder adding AI to a $19/month plan. What will one user cost me per month, and where does the margin go?
- **New angle:** three common feature shapes (summarize a 10-page PDF, answer a support ticket with 5 help articles as context, classify 1,000 short texts). Count the tokens with our token counter, price them from the official pages of 3 providers (input, output, cached input, batch), and show cost per user at light/median/heavy use against a $19 plan. Then show what prompt caching and a smaller model change. Nobody publishes this per-feature with measured tokens.
- **Sources:** anthropic.com/pricing, openai.com/api/pricing, ai.google.dev/pricing (all dated), the GitHub blog post on Copilot's 1 June 2026 move to usage billing (found 2026-10-29), Monetizely or PricingSaaS on AI pricing models (found 2026-10-29).
- **Internal links:** /tools/ai/llm-cost/, /tools/ai/token-counter/, /tools/ai/context-planner/, /tools/business/unit-economics-calculator/, /articles/how-ai-and-machine-learning-is-changing-the-saas-space.
- **Status:** published 2026-10-18 (dated; went live 2026-10-30) → `/articles/ai-feature-cost-per-user` (o200k token counts on a 10-page report, the W-9, five help pages and 752 catalogue descriptions; priced from the Anthropic/OpenAI/Google pages read 29 Oct 2026; cost per user at light/median/heavy vs a $19 plan; Gemini's 4,096-token caching minimum; Argon doubling 1 Dec)

### 7. AI Overviews and zero-click search: why the studies disagree, and what still gets clicks · `now`
- **Keyword:** `ai overviews` (level 2: a one/two-word head term; HN 501; Wikipedia "AI Overviews" 9,129 views/mo), `zero click searches` (level 2; Wikipedia "Zero-click result" 1,289/mo).
- **Reader / question:** a founder deciding whether SEO and a blog are still worth it in 2026.
- **New angle:** put the main studies side by side with sample, dates and method, and explain the gaps:
  - Ahrefs found a 34.5% CTR drop on 300k keywords (Mar 2024 vs Mar 2025 data, *read 2026-10-29*), and 58% in its 2026 rerun.
  - Seer measured 0.61% vs 1.62% organic CTR.
  - Pew measured 8% vs 15% of users clicking.
  - An SSRN randomized trial (not yet peer-reviewed) measured −39.8%.
  - SparkToro/Similarweb measured 68% zero-click searches.

  Then list which query types still send clicks (transactional, tool, brand, local), with our own split: in our first counted week, tool pages got far more views than articles (GoatCounter).
- **Sources:** ahrefs.com/blog/ai-overviews-reduce-clicks *(read 2026-10-29)* and its 2026 rerun, seerinteractive.com, pewresearch.org, the SSRN paper, sparktoro.com (via searchengineland.com/google-zero-click-searches-2026-study-479717, found 2026-10-29), Google Search Central blog on AI features.
- **Internal links:** /tools/seo/serp-preview/, /tools/seo/title-length-checker/, /tools/seo/meta-tag-generator/, topic 24.
- **Status:** published 2026-10-30 (dated; went live 2026-10-30) → `/articles/ai-overviews-zero-click-studies` (seven measurements side by side; Seer's Feb 2026 AIO gap equals the Agarwal & Sen RCT's 38%; our GoatCounter week 23–29 Oct: 518 views, 84% tools, all 37 search-referred views on tool pages)

### 8. Vibe-coded SaaS security: the holes every scan keeps finding · `now`
- **Keyword:** `supabase row level security` (level 4; HN 8), `vibe coding security` (level 2; HN 13; Wikipedia "Vibe coding" 42,898/mo).
- **Reader / question:** a non-technical founder who built on Lovable/Bolt/Supabase. Is my app leaking data, and how do I check in 15 minutes?
- **New angle:** six scans with different methods (Symbiotic: 1,072 apps; Escape: 2k vulnerabilities; CVE-2025-48757 with 170+ apps; The Register's 18k-user case; smaller audits), normalized into one table by hole type (RLS off, keys in client code, missing auth on functions, open storage buckets). Then a self-check with exact commands: query a table with the public anon key and see what comes back. Explain why scan numbers differ (definitions, samples).
- **Sources:** symbioticsec.ai/blog/we-scanned-1-072-vibe-coded-apps-98-had-security-flaws (found 2026-10-29), escape.tech/blog/methodology-how-we-discovered-vulnerabilities-apps-built-with-vibe-coding (found 2026-10-29), theregister.com/2026/02/27/lovable_app_vulnerabilities (found 2026-10-29), nvd.nist.gov CVE-2025-48757, supabase.com/docs/guides/database/postgres/row-level-security, OWASP Top 10.
- **Internal links:** /tools/dev/jwt-decoder/, /tools/privacy/password-generator/, /tools/dev/hash/, /articles/launching-a-saas-product-as-a-non-technical-founder, topic 28.
- **Status:** published 2026-10-10 (dated; went live 2026-10-30) → `/articles/vibe-coded-app-security-scans` (Palmer, Escape, The Register case, Symbiotic by hole type; our PostgreSQL 18.6 reproduction: anon that can read 0 rows can still blind-update/delete with `using (true)` policies; 15-minute self-check)

### 9. Credits, seats or usage: how 12 SaaS tools define a "credit" · `now`
- **Keyword:** `credit based pricing` (level 2; HN 18), `saas pricing` (level 2; HN 48). Weak autosuggest but a live trend (GitHub Copilot moved to usage billing on 1 June 2026; one index counts 79 credit-priced companies, +126% year over year, *found 2026-10-29*, check at the source).
- **Reader / question:** a founder pricing an AI feature, and a buyer comparing tools. What does a credit actually buy?
- **New angle:** read the public pricing pages of 12 tools small founders use (e.g. GitHub Copilot, Cursor, Lovable, Bolt, Replit, Notion AI, Zapier, Intercom Fin, Clay, ElevenLabs, Midjourney, Canva), all on the same date. Tabulate how a credit is defined, its price, and how many one typical task burns. Close with what we'd copy and what confuses buyers.
- **Sources:** the 12 pricing pages (dated), PricingSaaS (pricingsaas.com), the GitHub blog / docs on Copilot billing, Growth Unhinged (Kyle Poyar) on credit pricing, dev.to/heysash/credit-based-vs-classic-saas-pricing… (found 2026-10-29).
- **Internal links:** /tools/business/pricing-tier-calculator/, /tools/business/price-increase-calculator/, /tools/business/mrr-calculator/, topics 5 and 6.
- **Status:** published 2026-10-20 (dated; went live 2026-10-30) → `/articles/credit-based-pricing-12-tools` (12 pricing pages read 29 Oct 2026: Copilot, v0, Replit, Lovable, Bolt, Cursor, Notion, Zapier, Intercom Fin, Clay, ElevenLabs, HeyGen; Canva and Midjourney refused our fetcher; 6 of 12 + Clay in part let a buyer price a task; four kinds of credit)

### 10. Remove a background in the browser: 6 open models measured · `now`
- **Keyword:** `remove background from image` (level 4; suggested after "remove" on Google and Bing), `background remover` (level 3; HN 63).
- **Reader / question:** a tools user or a founder adding cut-outs to an app. How good are free, private (in-browser) models compared with the paid services, and which licence lets me ship one?
- **New angle:** our own benchmark (`buffermint-tools/QUALITY-MEDIA.md`, re-measured 2026-10-22). On 8 CC0/CC-BY cut-outs on plain, busy and similar-colour backgrounds:
  - mask IoU, boundary F and hair-edge error for ORMBG, BiRefNet-lite (our 68 MB int8 build), full BiRefNet, BEN2, isnet and u2net;
  - model size, speed (2.0 s per 12 MP warm) and memory (1.04 GB peak);
  - remove.bg's free tier caps output at 0.25 MP;
  - the licence trap: RMBG-1.4/2.0 are non-commercial.
- **Sources:** BiRefNet paper and GitHub repo, the Hugging Face model cards (ORMBG, BEN2, briaai RMBG licence), transformers.js docs (huggingface.co/docs/transformers.js), ONNX Runtime Web WebGPU docs (onnxruntime.ai), remove.bg pricing page.
- **Internal links:** /tools/photo/background-remover/, /tools/photo/remove-white-background/, /tools/photo/product-photo-studio/, /tools/photo/image-compress/.
- **Status:** published 2026-10-28 (dated; went live 2026-10-30) → `/articles/remove-background-browser-models` (our bench: rembg CPU reference + browser pipeline, 8 ground-truth cut-outs; IoU hides edge differences; rembg's default model is the non-commercial RMBG-2.0; WebGPU/quantization lessons)

### 11. HEIC to JPG: when to convert and what you lose · `next`
- **Keyword:** `heic to jpg` (level 5, the strongest in this set; HN 11).
- **Reader / question:** an iPhone user whose upload form rejects HEIC.
- **New angle:** measured quality (our converter: SSIM 0.982/0.970 on real iPhone HEICs, QUALITY-MEDIA.md) and file sizes before/after on 10 photos. Add a table of which big platforms accept HEIC, each from its own help page.
- **Sources:** Apple support on HEIF/HEVC, the MPEG HEIF spec page / Nokia HEIF docs, caniuse.com for HEIC/AVIF support, 2+ platform help pages (Google Photos, Windows/Microsoft Store HEIF extension).
- **Internal links:** /tools/files/heic-to-jpg/, /tools/files/heic-to-png/, /tools/photo/resize-image/, topic 13.
- **Status:** published 2026-10-13 (dated; went live 2026-10-30) → `/articles/heic-to-jpg-what-you-lose` (own sweep 30 Oct 2026: 5 HEICs (iPhone 13 Pro HDR sample, 3 Apple-encoded 12 MP NASA photos, libheif example) decoded with libheif 1.23.5, MozJPEG q60–100: q92 = 1.17–1.70× the HEIC at SSIM ≥0.989 on the 4 Apple-encoded files (0.66× / 0.985 on the libheif example); 5 photos, not the planned 10; topic 13 link added when it ships; PNG 2.6–10.4×; HDR gain map and tiles shown with ExifTool; 10-place acceptance table from each help page; US visa 240 kB worked example)

### 12. Your photos carry your location: which apps strip EXIF (tested) · `next`
- **Keyword:** `remove exif data` (level 4; Wikipedia "Exif" 7,697/mo), `exif viewer` (level 4).
- **New angle:** upload one geotagged test photo to 8 apps and sites (WhatsApp, Telegram as file vs photo, Slack, Gmail, Discord, X, Facebook, Google Drive), download it again, and read the EXIF with our viewer. A dated table nobody keeps current.
- **Sources:** the platforms' own help pages, the CIPA EXIF spec, EFF on photo metadata, a news case of location leaked through EXIF.
- **Internal links:** /tools/photo/exif-stripper/, /tools/photo/exif-viewer/, topic 2.
- **Blocker:** the test needs logged-in accounts on 8 apps, which a lane doesn't have (skipped 2026-11-02). Take the next `todo` until someone can run it.
- **Bar:** cares ✓ (`remove exif data` level 4; Wikipedia "Exif" 7,697/mo) · evergreen ✓ (the method lasts; the table is rerun yearly) · own research ✓ (upload, download, read the EXIF) · new ✓ (a dated platform table nobody keeps). Blocked: needs logged-in accounts.
- **Status:** todo

### 13. WebP on a real site: 3.78 → 2.20 MB and what it did to LCP · `next`
- **Keyword:** `convert images to webp` (level 4; Wikipedia "WebP" 10,119/mo), `image compressor` (level 4; HN 47).
- **New angle:** quality sweep on our 65 JPEGs, then JPEG vs WebP vs AVIF on one build. The old figures (LCP 10.3 → 7.0 s, 8.5 → 5.0 s) did not reproduce when split by commit: don't reuse them, here or in topic 14.
- **Sources:** Google's WebP docs (developers.google.com/speed/webp), web.dev on LCP, caniuse WebP/AVIF, Cloudflare or Jake Archibald on AVIF vs WebP, the HTTP Archive Web Almanac (media chapter).
- **Internal links:** /tools/photo/jpg-to-webp/, /tools/photo/png-to-webp/, /tools/photo/image-compress/, /tools/photo/resize-image/, topic 14.
- **Status:** published 2026-11-03 (dated; goes live after its review merges) → `/articles/webp-avif-real-site-lcp/` (format moved post LCP 0.3-0.6 s, home LCP not at all; a 504 KB logo cost 2.4 s simulated, 0.15 s DevTools)

### 14. Core Web Vitals on a small marketing site: what actually moved ours · `next`
- **Keyword:** `core web vitals` (level 4; HN 68).
- **New angle:** our before/after log: vendor.js 479 → 104 KB, Vue removed (main.js 123,549 → 18,741 B), Lighthouse home 65 → 67, post 63 → 68, About 66 → 76. Those Lighthouse runs (2026-10-25) predate the Vue removal (2026-10-28), so rerun Lighthouse before crediting it. Include what didn't help. Every number is from STATUS.md with its date and tool version.
- **Sources:** web.dev Core Web Vitals, the Chrome UX Report docs, the Lighthouse scoring docs, HTTP Archive Web Almanac (performance chapter), Google Search Central on page experience.
- **Internal links:** /tools/dev/minifier/, /tools/dev/js-minifier/, /tools/photo/image-compress/, topic 13.
- **Status:** published 2026-11-05 (dated; written 2026-11-04 by lane t-20261104-blog-post, goes live after its review merges) → `/articles/core-web-vitals-small-site/` (7 builds from git history, 105 simulated + 36 DevTools Lighthouse 13.5.0 runs: the image-LCP post fell by half in both modes (DevTools 6.36 → 3.12 s); text LCP on home/About flat in DevTools mode (2.49 → 2.37 s) while simulated said 6.1 → 1.9 s; TBT to ~50 ms from the vendor trim and Vue removal; width/height made lazy card images actually lazy; CLS never an issue)

### 15. Cookieless analytics for a small SaaS: GoatCounter vs Plausible vs Umami · `next`
- **Keyword:** `cookieless analytics` (level 4), `plausible analytics` (level 4; HN 44).
- **New angle:** we run GoatCounter self-hosted. Give the real setup, server footprint (measure RAM/disk on the VPS) and what it can't tell you. Compare with Plausible and Umami's documented features and prices, and state the consent rules: the CNIL exemption conditions for audience measurement, and what the ePrivacy Directive says.
- **Sources:** goatcounter.com docs, plausible.io docs + pricing, umami.is docs, CNIL guidance on audience measurement (cnil.fr), the ePrivacy Directive on EUR-Lex.
- **Internal links:** /tools/seo/utm-builder/, /tools/seo/privacy-policy-generator/, topic 31.
- **Status:** published 2026-11-14 (dated; written by lane t-20261106-blog-post, goes live after its review merges) → `/articles/cookieless-analytics-small-saas/` (our GoatCounter 2.7.0 on the VPS: 33.3 MB, peak 83.4 MB, ~0.1% of a core, 2,261 hits in 23 days at 3.1 ms median; one visitor = 8 h / 1 day / 1 month in GoatCounter / Plausible / Umami; scripts 1.3–4.1 KB gzipped; EDPB 2/2023 v2.0 keeps cookieless JS in Art. 5(3) scope, CNIL exemption conditions, UK statistical exception since 5 Feb 2026)

### 16. Gmail, Yahoo and Outlook sender rules for a SaaS's email · `next`
- **Keyword:** `gmail bulk sender requirements` (level 4), `dmarc` (level 2 head term; HN 690; Wikipedia 16,517/mo).
- **New angle:** one checklist reconciled from the three providers' own pages. Check the much-quoted 0.3% spam-rate figure at its source: search found it only in vendor blogs. Add the DNS records a typical small SaaS needs, with transactional and marketing mail on separate subdomains.
- **Sources:** Google's sender guidelines (support.google.com/a/answer/81126), Yahoo Sender Hub (senders.yahooinc.com), the Microsoft Defender/Outlook announcement for high-volume senders (techcommunity.microsoft.com), RFC 8058 and RFC 7489, Red Sift guide (redsift.com/guides/bulk-email-sender-requirements, found 2026-10-29).
- **Internal links:** /tools/privacy/email-header-analyzer/, /tools/business/cold-email-template/, /tools/seo/email-subject-tester/.
- **Status:** published 2026-11-17 (dated, owner's answer; written 2026-11-15 by lane t-20261115-blog-post, goes live after its review merges; fact-checked, edited and approved 2026-11-17 by t-20261115-blog-post-review) → `/articles/gmail-bulk-sender-requirements/` (rules table from the Google, Yahoo and Microsoft pages; the 0.3% figure found in Google's own guidelines and FAQ, with 0.1% as the target; our DNS survey of 163 Show HN product domains from Oct 2026: 42 of 117 mail domains (36%) without DMARC, 40 at p=none, 1 with two SPF records, 22 forward-only, a live DKIM key at a common selector on 56 of 112; record table with transactional and newsletter subdomains and a custom MAIL FROM; RFC 9989 changes)

### 17. E-invoicing in 2026–27: what a small SaaS selling into the EU must do · `next`
- **Keyword:** `e invoicing france` (level 4), `e invoicing belgium` (level 3), `peppol` (level 2; HN 50; Wikipedia 1,135/mo).
- **New angle:** a dated country table from government sources: Belgium B2B since 1 Jan 2026, France receiving from 1 Sep 2026 (now past: confirm at impots.gouv.fr that it started as planned; search on 2026-10-31 found no post-launch source) and SME issuing from Sep 2027, Germany receiving since 2025, Poland KSeF (large taxpayers 1 Feb 2026, others 1 Apr 2026, micro from Jan 2027, per https://vatit.com/?p=90235, found 2026-10-31; confirm at the Ministry of Finance), and ViDA 2030. Most mandates are domestic B2B, so say which ones touch a non-EU SaaS selling cross-border, and which don't.
- **Sources:** Belgian FPS Finance (einvoice.belgium.be), the French impots.gouv.fr e-invoicing pages, the German BMF letter on E-Rechnung, the European Commission ViDA page, OpenPeppol.
- **Internal links:** /tools/everyday/invoice-generator/, /tools/business/vat-calculator-belgium/, /tools/business/vat-calculator-france/, topic 18.
- **Status:** published 2026-11-21 (dated; written by lane t-20261116-blog-post, goes live after its review merges) → `/articles/eu-e-invoicing-2026-small-saas/` (dated table from the French, Belgian, German, Polish and EU pages with a "seller without an establishment" column: out of scope in all four; Peppol Directory 21 Nov 2026: BE 2,177,076 entries vs DE 18,174 (Germany accepts email), FR 5,923,824; Peppol BIS 3.0.22 counted: 979 + 165 checks, 420 fatal; worked €49 Belgian e-invoice checked against 54 re-implemented fatal rules, and the 2 a normal SaaS invoice fails: buyer reference and buyer Peppol ID; France's e-reporting for non-established sellers that charge French VAT)

### 18. EU VAT on SaaS: OSS, the €10,000 threshold and when a merchant of record is simpler · `next`
- **Keyword:** `eu vat digital services` (level 3), `oss vat` (level 2). Note: `vat on saas eu` has no autosuggest trace, so don't target it.
- **New angle:** two worked examples (a non-EU founder selling to EU consumers; the same founder selling B2B with reverse charge). Count the filings, cost and work each way against an MoR's fee from topic 5.
- **Sources:** European Commission OSS pages (vat-one-stop-shop.ec.europa.eu), Council Directive 2006/112/EC (EUR-Lex), HMRC on digital services (gov.uk), Stripe Tax docs on EU VAT, Paddle's tax docs.
- **Internal links:** /tools/business/vat-calculator/, /tools/business/vat-calculator-germany/, topic 5.
- **Status:** published 2026-11-23 → /articles/eu-vat-digital-services-saas/ (written on lane t-20261118-blog-post 2026-11-21, dated 2026-11-23 because topic 17 holds 11-21; fact-checked, edited and approved by its review lane 2026-11-30). Found: VIES showed Belgium and Finland unavailable in all 24 checks over two hours; population-weighted EU rate 21.27%; on the VAT-inclusive charge an MoR costs about the same as Stripe with Tax Basic for consumers (about $13/yr less at 1,200 × $29) and about $205/yr more for a B2B-only seller.

### 19. GST on SaaS exports from India: LUT, zero-rating and FIRA · `next`
- **Keyword:** `gst on export of services` (level 4; Wikipedia "Goods and Services Tax (India)" 16,572/mo).
- **New angle:** the steps with dates and forms (LUT on the GST portal, invoice wording, FIRA/FIRC from the payout provider). Show how Stripe/Paddle payouts map to each step, and the cost of getting it wrong (18% IGST), as a worked example.
- **Sources:** CBIC circulars (cbic-gst.gov.in), the IGST Act s.2(6) on export of services (indiacode.nic.in), the GST portal LUT help, RBI on FIRA, Stripe India docs.
- **Internal links:** /tools/business/gst-calculator-india/, /tools/business/income-tax-calculator-india/, topic 5.
- **Status:** published 2026-11-30 (dated; written by lane t-20261123-blog-post; fact-checked, edited and approved by t-20261123-blog-post-review 2026-11-30) → `/articles/gst-export-of-services-saas-india/` (worked example at ECB ₹93.00/$: ₹20 lakh threshold with exports = about 62 customers at $29; ₹1,74,766 a month of IGST locked without an LUT, 90% back about three weeks after filing; $4.42 GST in each $29 from an Indian customer; the five s.2(6) conditions mapped to Stripe and Paddle; rule 96A deadline tied to FEMA since July 2024 and 15 months since Nov 2025; rule 46 endorsement wording since July 2017). The plan's gst-calculator-india link is live; Stripe India is invite-only.

### 20. One data set, three churn numbers: why Stripe, ChartMogul and Baremetrics disagree · `next`
- **Keyword:** `churn rate` (level 4; HN 81; Wikipedia 1,728/mo).
- **New angle:** take one public or self-made sample subscription data set (say so), compute logo and revenue churn with each vendor's *documented* formula, and show the spread and why.
- **Sources:** Stripe Billing analytics docs, ChartMogul's churn docs, Baremetrics' metric docs, ProfitWell/Paddle research on churn benchmarks, a SaaS benchmarks report (e.g. KeyBanc/SaaS Capital).
- **Internal links:** /tools/business/mrr-calculator/, /tools/business/clv-calculator/, /tools/business/unit-economics-calculator/, topic 21. (`churn-rate-calculator` is hidden; add it back when it is listed.)
- **Bar:** cares ✓ (`churn rate` level 4; HN 81) · evergreen ✓ (vendor formulas change rarely; one dated table) · own research ✓ (one sample month run through each documented formula; a calculation readers can check) · new ✓ (the same customers give 5.00% to 8.26%). Passes as written; one change advised: publish the sample month as a file readers can rerun.
- **Status:** published 2026-11-28 (dated by the owner's answer 2026-12-01, "Backdate to 28 Nov"; written 2026-11-30 by lane t-20261130-blog-post, held by the owner 2026-12-01 ("Hold it"), released 2026-12-04 ("Yes, release it"); goes live after its review merges) → `/articles/saas-churn-rate-formulas/` (keyword `churn rate formula`; one invented month, $5,000 MRR, 200 customers, run through each vendor's documented formula (`churn-math.py`): ChartMogul Standard 5.00%, textbook 6.50%, Baremetrics 7.00–8.00%, ChartMogul legacy daily 7.86%, Stripe 8.26%; failed cards churn now (Stripe `unpaid`), after 30 days (Baremetrics) or on cancellation (ChartMogul default); growth table: 0 → 200 new customers moves Stripe 7.50 → 10.50% and Baremetrics read literally 5.00 → 18.50% while ChartMogul stays 5.00%; Stripe's LTV $500 vs $303; Recurly's 3.22% labelled annual on its page, monthly in its docs; SaaS Capital's 91% GRR ≈ 0.78% a month).

### 21. LTV for a SaaS under a year old: why the formula lies, and what to use instead · `next`
- **Keyword:** `ltv calculator` (level 4).
- **New angle:** a sensitivity table. With 6 months of data, a churn estimate of 3% vs. 5% changes LTV by 67%. Show cohort-based alternatives from the sources.
- **Sources:** SaaS Capital on LTV, a16z on 16 startup metrics, ChartMogul docs, Christoph Janz's SaaS metrics posts.
- **Internal links:** /tools/business/clv-calculator/, /tools/business/unit-economics-calculator/, /tools/business/payback-period-calculator/.
- **Bar:** cares ✓ (`ltv calculator` level 4) · evergreen ✓ · own research ✓ (a sensitivity calculation on simulated cohorts, published as a sheet) · new ✓ only if it states how many months of data LTV needs before it settles within ±20%; without that number it fails test 4.
- **Experiment (2026-12-01):** Simulate 1,000 cohorts of a $29 plan with a known true churn, estimate LTV from 3, 6, 9 and 12 months of data, and report how far off the estimate is at each age; publish the sheet.
- **Status:** todo

### 22. Startup runway when your costs are in dollars and your bank is not · `later`
- **Keyword:** `startup runway calculator` (level 4).
- **New angle:** a runway model with FX and price-change scenarios, worked through for an INR-based founder paying USD tools (our own stack's cost categories, no private amounts).
- **Sources:** RBI reference rates, the Stripe/Paddle payout FX docs, Carta or Pilot on runway, YC's "default alive" (paulgraham.com).
- **Internal links:** /tools/business/startup-runway-calculator/, /tools/business/break-even-calculator/, /tools/business/self-employment-tax-calculator/.
- **Status:** parked 2026-12-01: a calculator walk-through with no data of our own and no finding a reader could not get from the calculator; fails tests 3 and 4.

### 23. Programmatic SEO after the March 2026 spam update: what we noindexed and why · `later`
- **Keyword:** `programmatic seo` (level 4; HN 46).
- **New angle:** our decision rule for 752 tool pages: 59 hidden until they reach grade A, and an index list of about 150 (buffermint-tools `ops/SEO-INDEX-PROPOSAL.md`, `src/hidden.json`). Explain the criteria, and where sources disagree on what the update targeted.
- **Sources:** Google Search Central spam policies (scaled content abuse), the Search Status Dashboard entry, Search Engine Roundtable, Ahrefs or Semrush volatility data, Lily Ray / Glenn Gabe analyses.
- **Internal links:** /tools/, /tools/seo/sitemap-generator/, /tools/seo/robots-txt-generator/, topic 7.
- **Status:** parked 2026-12-01: tied to one search update (news); our noindex rule is ours, but there is no outcome data until Search Console exists. Reopen as a case study with before/after impressions.

### 24. Getting cited by ChatGPT and AI search: what the citation studies actually measured · `later`
- **Keyword:** `get cited by chatgpt` (level 3).
- **New angle:** the studies contradict each other. One synthesis says only 4% of citations come from the brand's own site; Ahrefs data says homepages hold 23.8%; Muck Rack says 84% are earned media; Yext says 47.6% for retail. Line up their definitions and samples, and explain why each is right about something different.
- **Sources:** Ahrefs, Muck Rack Generative Pulse, Yext, Previsible's AI traffic study (via searchengineland.com/chatgpt-ai-referral-traffic-sessions-data-481630, found 2026-10-29), SE Ranking (seranking.com/blog/chatgpt-referral-traffic-may-2026, found 2026-10-29).
- **Internal links:** /tools/seo/schema-generator/, /tools/seo/organization-schema-generator/, topic 7.
- **Status:** parked 2026-12-01: a summary of other people's citation studies, with nothing measured by us; fails test 3.

### 25. FAQ and HowTo schema in 2026: what still shows in Google · `later`
- **Keyword:** `faq schema` (level 3; Wikipedia "Schema.org" 1,654/mo).
- **New angle:** *(rewritten 2026-10-31)* FAQ rich results are gone: Google's docs changelog says they stopped appearing on 7 May 2026, and the documentation was removed by 15 June. So the post is now "what FAQ schema still does". Google's 2023 limits, then the 2026 end. Secondary reports say Google still reads the markup and that the Rich Results Test dropped it, so check both in the current docs. Say what our generator's output earns today, and which types still show.
- **Sources:** https://developers.google.com/search/docs/appearance/structured-data/faqpage *(read 2026-10-31; the changelog)*, Google Search Central structured data docs + the Aug 2023 blog post, schema.org, Bing Webmaster guidelines, https://jsonld.com/google-faq-rich-results-deprecated/ (found 2026-10-31).
- **Internal links:** /tools/seo/faq-schema-generator/, /tools/seo/article-schema-generator/, /tools/seo/product-schema-generator/ (one of our most-visited tools).
- **Status:** parked 2026-12-01: news: FAQ rich results ended in May 2026, so the post would explain a removed feature; fails tests 1 and 2.

### 26. Making PDFs accessible: the ADA Title II dates and what a small office can fix itself · `later`
- **Keyword:** `make pdf accessible` (level 2; Wikipedia "PDF/UA" 1,047/mo).
- **New angle:** the dates after the DOJ's 20 April 2026 interim final rule (26 April 2027 for 50k+ population, 26 April 2028 for smaller ones and special districts, per https://www.reedsmith.com/articles/doj-extends-digital-accessibility-compliance-dates-under-title-ii-of-the-ada/ and other law-firm notes found 2026-10-31; check the Federal Register text), plus a checklist of what can be done without paid software (title, language, tags, reading order, alt text) and what can't.
- **Sources:** the Federal Register doc 2026-07663, ada.gov, W3C WCAG 2.1, the PDF Association on PDF/UA, HHS Section 504 rule.
- **Internal links:** /tools/pdf/pdf-metadata/, /tools/pdf/ocr-pdf/, topic 4.
- **Status:** parked 2026-12-01: a US rule with deadlines (one country, dated); fails test 2. The PDF accessibility how-to could return as a measured test of free tagging tools.

### 27. Should your SaaS ship an MCP server? · `later`
- **Keyword:** `mcp server` (level 4; HN 5,505; Wikipedia "Model Context Protocol" 38,585/mo). `mcp server for saas` has no trace (level 2), so target the head term with a founder angle.
- **New angle:** count which tools small SaaS depend on now ship official MCP servers (Stripe, Xero, Intuit, Etsy…, from each vendor's docs). Give the build cost from the spec and SDKs, and the security issues documented so far.
- **Sources:** modelcontextprotocol.io spec, the official MCP registry, vendor MCP docs (3+), a security write-up on MCP prompt injection (e.g. Invariant Labs or Simon Willison).
- **Internal links:** /tools/ai/tool-schema/, /tools/dev/json-to-json-schema/, topic 6.
- **Status:** parked 2026-12-01: a count of vendor MCP servers dates in months, and we would measure nothing; fails tests 2 and 3.

### 28. Building a SaaS without code in 2026: Lovable, Bolt and Replit by price and limits · `later`
- **Keyword:** `build an app without coding` (level 4), `lovable vs bolt` (level 4).
- **New angle:** a dated table of plans, credits and what a typical build burns, plus the security baseline from topic 8. This is the **refresh of** `how-to-leverage-ai-and-build-an-app-without-coding` (keep its URL; see old posts).
- **Sources:** the three pricing pages, their docs on deployment/export, a 2026 hands-on review from an independent publisher, The Next Web on the Lovable exposure (found 2026-10-29).
- **Internal links:** /articles/launching-a-saas-product-as-a-non-technical-founder, topic 8, /tools/dev/json-formatter/.
- **Status:** published 2026-10-29 (refresh lane) → `/articles/how-to-leverage-ai-and-build-an-app-without-coding` (dated plan table from the Lovable docs, Bolt and Replit pages; Lovable credits per change worked out from its documented examples; Escape and The Register on the security side). No independent hands-on review was used; the security sources stand in for it.

### 29. Testing file upload limits with dummy files: the real limits of 12 services · `later`
- **Keyword:** `dummy file generator` (level 4). Still our most-visited tool page: 13 views in the first counted week, 20 by 31 Oct (`/var/log/caddy/stats.log` from 23 Oct, same count as above).
- **New angle:** a table of documented upload/attachment limits (Gmail, Outlook, Slack, WhatsApp, Discord, Google Forms, Typeform, S3 single PUT, Cloudflare Workers request body…), each from the vendor's docs. Add how to test the edges (exactly at the limit, 1 byte over) with generated files.
- **Sources:** each vendor's docs page (dated), MDN on File/Blob, RFC 9110 on 413 responses.
- **Note:** Discord's limit moved to 20 MB on 13 Aug 2026 (see topic 39): read every limit fresh.
- **Internal links:** /tools/dev/dummy-file-generator/, /tools/dev/file-checksum/, /tools/files/file-type-checker/.
- **Bar:** cares ✓ (our most-visited tool page, 20 views by 31 Oct) · evergreen ✓ (encoding overhead never changes) · own research ✓ (encode generated files and measure) · new ✓ (how much file a "25 MB" attachment limit really holds).
- **Experiment (2026-12-01):** Reframed 2026-12-01 to pass test 3: a table of vendor limits is a summary. The research: generate files with our dummy file generator at set sizes, encode each as an email attachment (MIME base64, Python `email` package) and measure the message size, so the post can state how big a file fits under a 10, 20 and 25 MB message limit; then test the 1-byte-over edge where we can do it without an account (our own Cloudflare Pages Function body limit). Vendor limits stay one dated table.
- **Status:** todo

### 30. Transcribing audio privately: Whisper in the browser vs the cloud APIs · `later`
- **Keyword:** `whisper transcription` (level 3; HN 26; Wikipedia 3,599/mo). `transcribe audio offline` is weak (level 2).
- **New angle:** Whisper base/small in-browser was *unmeasured* in QUALITY-MEDIA.md. Measure word error rate and speed on 3 clips (CC-licensed) for our tool vs. 2 cloud APIs, and their per-minute prices.
- **Sources:** the Whisper paper (arXiv), the openai/whisper repo, transformers.js docs, cloud STT pricing pages (2), a CC audio corpus page (e.g. LibriSpeech / Common Voice).
- **Internal links:** /tools/media/transcribe-audio/, /tools/media/auto-subtitle-generator/, /tools/media/subtitle-editor/.
- **Bar:** cares ✓ (`whisper transcription` level 3; Wikipedia 3,599/mo) · evergreen ✓ (the method; the model list is one section) · own research ✓ (word error rate measured on CC clips) · new ✓ (in-browser vs cloud WER on the same clips).
- **Status:** todo

### 31. A privacy policy for a small SaaS: what GDPR Art. 13 asks and what generators miss · `later`
- **Keyword:** `privacy policy generator` (level 4: suggested after "privacy policy" on all 3 engines).
- **New angle:** run 4 free generators (ours included) with the same inputs, and score each output against an Art. 13/14 checklist. Ours gets the same treatment and the same honesty.
- **Sources:** GDPR on EUR-Lex, the EDPB transparency guidelines, the ICO's privacy notice guidance (ico.org.uk), CNIL, the generators' pages.
- **Internal links:** /tools/seo/privacy-policy-generator/, topic 15.
- **Bar:** cares ✓ (`privacy policy generator` level 4) · evergreen ✓ (GDPR Art. 13 is stable since 2018) · own research ✓ (4 generators scored on one checklist, ours included) · new ✓ (which items free generators leave out).
- **Status:** todo

### 32. Raising SaaS prices: notice periods and grandfathering, from 15 public announcements · `later`
- **Keyword:** `saas price increase` (level 2, unchanged 2026-10-31). Weak autosuggest: measure in Bing first, and drop it if it stays weak. Bing's data still needs the owner's setup, so it stays last in the queue.
- **New angle:** a table of 15 public price-increase announcements (notice given, grandfathering, discount offered), each linked, plus what the research says about churn after increases.
- **Sources:** the 15 announcements (vendor blogs/changelogs), Paddle/ProfitWell pricing research, Patrick Campbell's talks, OpenView or Kyle Poyar on pricing changes.
- **Internal links:** /tools/business/price-increase-calculator/, /tools/business/pricing-tier-calculator/, topic 9.
- **Status:** parked 2026-12-01: weak demand (level 2, unchanged) and the Bing check it waits on still needs the owner; fails test 1.

### 33. PDF to Word: what survives the conversion, measured · `next`
- **Keyword:** `pdf to word without losing formatting` (level 4; HN 0). `pdf to word` (level 5; HN 6) and `pdf to excel` (level 4; HN 10) are the tool pages' terms, for context only. Evidence: [Appendix C](#appendix-c-demand-evidence-2026-10-31).
- **Search intent:** a how-to with a problem behind it. The reader's converted file looks wrong, and they want to know why and what to use instead. The tool page keeps the plain "pdf to word" query; the post answers this follow-up.
- **New angle:** our benchmark (`buffermint-tools/QUALITY-DOCUMENTS.md`): a bank statement kept word recall and precision of 1, 3 of 3 tables with all 335 cells exact and 18 bold runs; a scan goes through OCR first. Add a test on 4 document types (text report, table-heavy, multi-column, scan), scored the same way against Word's own PDF Reflow. Say what we can't claim: there is no LibreOffice layout reference in that benchmark, so run one or state the gap.
- **Sources:** https://support.microsoft.com/en-us/word/opening-pdfs-in-word (found 2026-10-31; it doesn't list what is lost, so find Microsoft's fuller page), https://www.github.com/camelot-dev/camelot/wiki/Comparison-with-other-PDF-Table-Extraction-libraries-and-tools (found 2026-10-31; the maintainers' own comparison), https://kb.itextpdf.com/itext/does-a-pdf-file-have-styles-headers-and-footers (found 2026-10-31; iText, a PDF library's maker, on why a page holds glyphs and paths and no paragraphs or tables), https://www.compdf.com/blog/compdfkit-pdf-conversion-sdk-v3-0-test-report (found 2026-10-31; a vendor's own test, a claim to compare with ours). The PDF Association's site (403 to our fetcher) is worth a look in a browser for a standards-body page on tagged PDF.
- **Internal links:** /tools/pdf/pdf-to-word/, /tools/pdf/ocr-pdf/, /tools/pdf/pdf-to-excel/, /articles/are-online-pdf-converters-safe.
- **Bar:** cares ✓ (`pdf to word without losing formatting` level 4; `pdf to word` level 5) · evergreen ✓ · own research ✓ (4 document types scored) · new ✓ (what survives, item by item).
- **Status:** published 2026-12-24 (lane t-20261221-blog-post, dated 2026-12-22, the nearest free date; goes live when its review merges) → `/articles/pdf-to-word-without-losing-formatting` (15 test PDFs with a known structure, 9 tagged text PDFs in 3 layouts × 3 fonts + 3 scans + 3 OCR'd, through LibreOffice 26.8.4, pdf2docx 0.5.13 and our PDF to Word, scored item by item: words 98.5–100% everywhere; no Word list, running header or page number from any converter although the PDFs' tags named them; faux bold lost in 2 of 3; LibreOffice 1,371 text boxes for 23 pages; pdf2docx ignores an OCR text layer)

### 34. Redacting a PDF: four methods tested with pdftotext · `next`
- **Keyword:** `how to redact a pdf` (level 4; HN 1; Wikipedia "Redaction" 2,591/mo). `redact pdf` (level 4; HN 3) is the tool page's term, for context only. Evidence: [Appendix C](#appendix-c-demand-evidence-2026-10-31).
- **Search intent:** how-to with a safety worry. Someone must hide a name, account number or SSN before sending a PDF, and needs a method that actually removes it.
- **New angle:** a repeatable test on one sample PDF with a planted string. White text, a drawn black rectangle, a black box in Word exported to PDF, and true redaction; check each with `pdftotext`, `qpdf` and a metadata read. Include our tool's real trade-off from `QUALITY-DOCUMENTS.md`: the secret is gone from text, streams and metadata, but the redacted page becomes an image (0 characters kept, 74 → 628 KB). Disclose that next to Acrobat Pro's removal under the box only.
- **Sources:** https://www.mnd.uscourts.gov/sites/mnd/files/Best_Practices-Redaction_of_Information.pdf *(read 2026-10-31: names white text and word-processor black boxes as methods not to use)*, https://daringfireball.net/linked/2025/12/23/trump-doj-pdf-redactions (found 2026-10-31; accounts of this incident conflict, so use it only if a primary source settles it), https://www.dccourts.gov/sites/default/files/COA-efiling-cases-online-PDFs/Tips%20for%20Redacting%20Briefs.pdf (found 2026-10-31), https://helpx.adobe.com/acrobat/using/removing-sensitive-content-pdfs.html (403 to our fetcher, open in a browser).
- **Internal links:** /tools/pdf/redact-pdf/, /tools/pdf/pdf-metadata/, /tools/pdf/flatten-pdf/, /articles/are-online-pdf-converters-safe.
- **Bar:** cares ✓ (`how to redact a pdf` level 4) · evergreen ✓ · own research ✓ (four methods tested with pdftotext and qpdf) · new ✓ (which methods leave the text recoverable, shown).
- **Status:** published 2026-12-25 (lane t-20261224-blog-post; dated 2026-12-20, the nearest free date; goes live when its review merges) → `/articles/how-to-redact-a-pdf` (one two-page letter with a planted name, account number and e-mail in 6 visible and 4 hidden places, redacted 11 ways and searched in 7 places with pdftotext, PyMuPDF 2.3 and a raw byte scan: boxes, black highlight, white text and both print-to-PDF engines kept 6/6 copies as text; PyMuPDF redaction removed all 6 but left title, bookmark, comment and an orphaned link, its scrub left bookmark, comment and link; an incremental save kept the whole original one revision back; only flattening to images (print as image, our tool) left nothing, at 0% of the other text and 5–7× the size; the gap after a redacted number is exactly its width)

### 35. UUIDv4 vs UUIDv7 in Postgres 18: our benchmark, reads included · `next`
- **Keyword:** `uuid v7` (level 4; HN 69; Wikipedia "Universally unique identifier" 31,225/mo). Also `uuid generator` (level 5; HN 18), `uuid vs ulid` (level 4). Evidence: [Appendix C](#appendix-c-demand-evidence-2026-10-31).
- **Search intent:** a technical decision. A developer starting a table asks which ID to use, and whether v7's timestamp is a risk.
- **New angle:** published results range from 22–35% to "10×", and search found no read benchmark on Postgres 18. Run our own on PostgreSQL 18 in a throwaway cluster (lanes have no role on the server's cluster and must not touch it: `/usr/lib/postgresql/18/bin/initdb` in a temp folder, `pg_ctl` on its own port, deleted afterwards), through `bin/heavy` because the VPS is shared: 1M and 10M rows, insert time, index size, point lookups, range scans and join reads, each on a stated machine, with the script published in the post. Add the privacy trade-off: RFC 9562 says the embedded timestamp reveals creation order and recommends v4 for security uses.
- **Sources:** https://www.rfc-editor.org/rfc/rfc9562.html *(read 2026-10-31)*, https://www.postgresql.org/docs/current/functions-uuid.html *(read 2026-10-31; it makes no ordering guarantee on this page, so check the release notes before repeating "monotonic")*, https://dev.to/umangsinha12/postgresql-uuid-performance-benchmarking-random-v4-and-time-based-v7-uuids-n9b (found 2026-10-31), https://www.depesz.com/tag/uuidv7/ (found 2026-10-31), https://thenile.dev/blog/uuidv7 (found 2026-10-31).
- **Internal links:** /tools/dev/uuid-v7-generator/, /tools/dev/uuid/, /tools/dev/ulid-generator/, /tools/dev/sql-playground/.
- **Bar:** cares ✓ (`uuid v7` level 4; HN 69) · evergreen ✓ (v7 is in RFC 9562) · own research ✓ (our Postgres 18 benchmark, script published) · new ✓ (read numbers; search found none on Postgres 18).
- **Status:** todo

### 36. Are AI detectors accurate? Vendor claims vs independent tests · `next`
- **Keyword:** `are ai detectors accurate` (level 4). Also `ai detector` (level 4; HN 229; Wikipedia "Artificial intelligence content detection" 6,573/mo). Evidence: [Appendix C](#appendix-c-demand-evidence-2026-10-31).
- **Search intent:** checking a claim. A student, teacher, editor or hiring manager has a score and wants to know whether to trust it.
- **New angle:** a claim-against-test table, plus a base-rate calculation most articles skip: for a given share of AI text, how many flags are wrong at a 1%, 5% and 18% false positive rate. Primary anchors: the Liang et al. paper (seven detectors, 91 TOEFL essays, average false positive rate 61.22%) and the FTC on Workado (98% advertised, 53% in testing, per the complaint). Treat the 2026 vendor-blog figures in search results as leads only, and say we don't offer a detector.
- **Sources:** https://arxiv.org/abs/2304.02819 *(read 2026-10-31; published in Patterns)*, https://www.ftc.gov/node/88167 *(read 2026-10-31: the April 2025 proposed order)*, https://www.crowell.com/en/insights/client-alerts/ftc-cracks-down-on-ai-models-ai-detection-claims (found 2026-10-31; the final order, August 2025), https://aibusiness.com/responsible-ai/openai-quietly-shuts-ai-plagiarism-detector-tool (found 2026-10-31; find OpenAI's own note, and don't repeat its 26%/9% figures until it's read).
- **Internal links:** /tools/seo/readability-checker/, /tools/ai/text-similarity/, /tools/ai/ai-output-cleaner/.
- **Bar:** cares ✓ (`are ai detectors accurate` level 4) · evergreen ✓ (the base-rate maths never dates; the detector list is one section) · own research ✓ (our false-positive run, below, plus the base-rate calculation) · new ✓ (how many flags are wrong at a given share of AI text).
- **Experiment (2026-12-01):** Our own false-positive run: 50 human-written texts published before 2019 (public domain or CC), each 300–600 words, through 4 free detectors on one date; count how many are flagged as AI. Then the base-rate table. Say plainly that we don't offer a detector.
- **Status:** todo

### 37. Do QR codes expire? Static vs dynamic, and the fine print · `next`
- **Keyword:** `do qr codes expire` (level 4). Also `dynamic qr code` (level 4; HN 10), `qr code generator` (level 4; HN 114; Wikipedia "QR code" 235,202/mo). Evidence: [Appendix C](#appendix-c-demand-evidence-2026-10-31).
- **Search intent:** a pre-print worry, or a broken code. A small business about to print 5,000 menus, or one whose code just stopped working.
- **New angle:** show that a static code is only the data: decode one offline and print the URL it holds. Then read the terms of 8 popular generators on one date and tabulate what happens to dynamic codes when a trial or plan ends. Search found only one press release on this, so the dated table is the new part. Add a size-and-scan test (error-correction level against print size) and a short note on fake codes pasted over real ones.
- **Sources:** https://stocks.observer-reporter.com/observerreporter/article/businesnewswire-2026-3-28-the-subscription-trap-how-qr-code-platforms-weaponize-your-printed-materials (found 2026-10-31; a syndicated press release, a lead and not evidence), https://www.nbcnewyork.com/news/national-international/watch-out-before-you-scan-the-hidden-dangers-of-qr-codes/4985836/ (found 2026-10-31; find the FTC's own alert, as our first URL guess returned 404), the generators' terms pages (dated), https://www.wjhg.com/2024/10/30/alerts-issued-over-rise-qr-code-scams-known-quishing (found 2026-10-31), the ISO/IEC 18004 summary from https://www.qrcode.com/en/ (Denso Wave).
- **Internal links:** /tools/privacy/qr-generator/, /tools/privacy/wifi-qr-code/, /tools/privacy/qr-scanner/, /tools/privacy/bulk-qr-code-generator/.
- **Bar:** cares ✓ (`do qr codes expire` level 4) · evergreen ✓ (static codes never expire; the terms table is one section) · own research ✓ (decode test and size-and-scan test, below) · new ✓ (the smallest print size per error-correction level that still decodes).
- **Experiment (2026-12-01):** Encode one URL at error-correction levels L, M, Q and H, render each at shrinking module sizes with blur and JPEG noise (a printed-and-photographed proxy), decode with zbar and OpenCV, and report the smallest size that still decodes per level. Also decode a static code offline to show it holds only the URL.
- **Status:** todo

### 38. Flesch Reading Ease: one text, different scores in every checker · `next`
- **Keyword:** `flesch reading ease` (level 5; HN 1; Wikipedia "Flesch–Kincaid readability tests" 11,053/mo). Also `readability score` (level 4; HN 8). Evidence: [Appendix C](#appendix-c-demand-evidence-2026-10-31).
- **Search intent:** informational. A writer or marketer wants the formula, what a good score is, and why their tools don't match.
- **New angle:** our own finding (`buffermint-tools/QUALITY-TEXT-CALC.md`): our readability checker gave FRE 31.5 where the reference syllable counter gave 27.5, and the notes put that gap down to syllable counts. Sentence counting is a separate risk: our word counter broke on "p.m." and "U.S." (the same notes), so test whether the checker does too, and whether that fix shipped, before saying so. Run 5 passages through Word, 3 free online checkers and ours, then show the spread and which step causes it.
- **Sources:** https://pubmed.ncbi.nlm.nih.gov/18867058/ (found 2026-10-31; Flesch 1948, *J Appl Psychol* 32(3):221–33), https://readabilityformulas.com/learn-about-the-flesch-reading-ease-formula/ (found 2026-10-31), https://askem.com/glossary/flesch-reading-ease/ and https://metricgate.com/calculator/text-readability-flesch (found 2026-10-31; two more published versions of the formula to compare), Microsoft's readability statistics help page, the Kincaid 1975 Navy report (DTIC).
- **Internal links:** /tools/seo/readability-checker/, /tools/seo/headline-analyzer/, /tools/seo/keyword-density/.
- **Bar:** cares ✓ (`flesch reading ease` level 5) · evergreen ✓ (a 1948 formula) · own research ✓ (5 passages through 5 checkers) · new ✓ (which step causes the spread).
- **Status:** todo

### 39. Compress a video for Discord: the math for the 20 MB limit · `next`
- **Keyword:** `compress video for discord` (level 4). Also `discord file size limit` (level 4; HN 1), `compress video` (level 4; HN 14). Evidence: [Appendix C](#appendix-c-demand-evidence-2026-10-31).
- **Search intent:** do it now. Discord rejected a clip, and the reader wants the limit and the setting that fits.
- **New angle:** the limit changed: 25 → 10 MB in September 2024, then 20 MB on 13 August 2026 per Dexerto, so most guides are out of date. Confirm it on Discord's own page (403 to our fetcher; open it in a browser). Give a table of target bitrate for 20 MB at 15, 30, 60 and 120 seconds, and which resolution still looks acceptable at each, measured with `buffermint-tools/bench/video-size`. State our encoder gap honestly: on one clip ours gave 1,199 KB at SSIM 0.975 where x264 gave 818 KB at 0.982 (`QUALITY-MEDIA.md`).
- **Sources:** https://www.dexerto.com/entertainment/discord-raises-free-upload-limit-to-20mb-after-lowering-it-two-years-ago-3398251/ *(read 2026-10-31)*, https://support.discord.com/hc/en-us/articles/25444343291031-File-Attachments-FAQ (403 to our fetcher), https://dexerto.com/tech/discord-lowers-free-upload-limit-to-10mb-storage-management-is-expensive-2887809 (found 2026-10-31), https://techradar.com/computing/social-media/discord-changes-course-and-lowers-free-upload-limit-to-10gb-how-will-that-affect-you (found 2026-10-31), FFmpeg's H.264 encoding guide (https://trac.ffmpeg.org/wiki/Encode/H.264).
- **Internal links:** /tools/files/video-compressor/, /tools/files/video-trimmer/, /tools/photo/discord-image-resizer/.
- **Bar:** cares ✓ (`compress video for discord` level 4) · evergreen ✓ only through the bitrate maths (size = bitrate × time), with the Discord limit in one dated section · own research ✓ (measured with `bench/video-size`) · new ✓ (the bitrate table that fits a limit at 15–120 s).
- **Status:** todo

### 40. What Stripe really takes from a $29 subscription · `next`
- **Keyword:** `how much does stripe charge` (level 4; HN 0). Also `stripe processing fees` (level 4; HN 2), `stripe fees` (level 2; HN 27; Wikipedia "Stripe, Inc." 36,541/mo). We have no Stripe calculator, so `stripe fee calculator` (level 4) is not a target. Evidence: [Appendix C](#appendix-c-demand-evidence-2026-10-31).
- **Search intent:** a factual question with a sum behind it. A founder pricing a plan wants the net per sale, beyond the headline 2.9% + 30¢.
- **New angle:** the line items the headline leaves out, stacked for one $29 sale: card fee, Billing's 0.7%, international cards, currency conversion, Stripe Tax, plus the three separate dispute charges and what one lost dispute does to a month's margin. Work it for a US, an EU and an Indian buyer. It goes one level deeper than `/articles/merchant-of-record-fees` (its sibling, so link it and don't repeat its table). Both stripe.com pricing URLs served Canadian rates to our fetcher, so read the US figures in a browser.
- **Sources:** https://stripe.com/us/pricing *(read 2026-10-31, CA$ version: 2.9% + CA$0.30, +0.8% international, +2% conversion, Billing 0.7%, three CA$15 dispute charges)*, https://www.chargeback.io/fr/blog/stripe-chargeback-fee (found 2026-10-31; a vendor), https://swipesum.com/insights/guide-to-stripe-fees-rates-for-2025 (found 2026-10-31; a vendor), https://priceworld.com/merchant-fees/stripe/ (found 2026-10-31; to cross-check the US rates).
- **Internal links:** /tools/business/profit-margin-calculator/, /tools/business/unit-economics-calculator/, /tools/business/mrr-calculator/, /articles/merchant-of-record-fees.
- **Status:** parked 2026-12-01: a price list that dates in months, and it repeats much of the published merchant-of-record post; fails tests 2 and 4.

### 41. Supabase vs Firebase: the bill at 1,000, 10,000 and 100,000 users · `later`
- **Keyword:** `supabase vs firebase` (level 5; HN 1; Wikipedia "Firebase" 4,065/mo). Also `supabase pricing` (level 4). Evidence: [Appendix C](#appendix-c-demand-evidence-2026-10-31).
- **Search intent:** a commercial comparison. A founder choosing a backend wants a monthly number, not a feature list.
- **New angle:** one sample app with stated usage per user, priced at three sizes from each pricing page. The two bill different things: Supabase bills compute, disk and egress on a plan ($25 Pro, $10 compute credit, 100,000 MAU, 250 GB egress, 8 GB disk), while Firestore bills reads and writes per day (free to 50K reads and 20K writes). The result will depend on the read pattern, so show the read-heavy case where the winner flips, if it does.
- **Sources:** https://supabase.com/pricing *(read 2026-10-31)*, https://firebase.google.com/pricing *(read 2026-10-31)*, https://makerkit.dev/pricing-calculator/supabase (found 2026-10-31; an independent calculator to compare with), https://schematichq.com/blog/supabase-pricing (found 2026-10-31).
- **Internal links:** /tools/business/unit-economics-calculator/, /tools/business/break-even-calculator/, /articles/vibe-coded-app-security-scans.
- **Status:** parked 2026-12-01: a price list that dates in months; without running a real sample app we only reprice two pricing pages; fails tests 2 and 3.

### 42. Cloudflare Pages vs Vercel vs Netlify: the bill at 2 TB · `later`
- **Keyword:** `cloudflare pages vs vercel` (level 4). Also `vercel pricing` (level 4; HN 13; Wikipedia "Vercel" 21,830/mo). Evidence: [Appendix C](#appendix-c-demand-evidence-2026-10-31).
- **Search intent:** a commercial comparison. A small team asks when a free or $20 host stops being that.
- **New angle:** the search results disagree on Netlify ($20 vs $55 per 100 GB) because it moved to credits. Work the bill from today's pages at three traffic levels. For example, 2 TB is $20 + 1,000 GB × $0.15 = $170 on Vercel Pro, 20 credits per GB on Netlify, and $0 for static assets on Cloudflare, whose paid part is Functions. Note that Vercel's Hobby plan is non-commercial. Check what Netlify does when credits run out: its pricing page doesn't say.
- **Sources:** https://vercel.com/pricing *(read 2026-10-31)*, https://www.netlify.com/pricing/ *(read 2026-10-31)*, https://developers.cloudflare.com/pages/functions/pricing/ *(read 2026-10-31)*, https://dev.to/lazydev_oh/vercel-vs-netlify-vs-cloudflare-pages-2026-deep-comparison-with-real-numbers-8pl (found 2026-10-31; to cross-check).
- **Internal links:** /tools/photo/image-compress/, /tools/business/unit-economics-calculator/, /tools/dev/minifier/.
- **Status:** parked 2026-12-01: a price list that dates in months; fails tests 2 and 3.

### 43. Resend vs Postmark vs Amazon SES: cost at 10k, 100k and 1M emails · `later`
- **Keyword:** `resend vs postmark` (level 4). Also `transactional email` (level 2; HN 98). Evidence: [Appendix C](#appendix-c-demand-evidence-2026-10-31).
- **Search intent:** a commercial comparison. A founder picks a sender for password resets and receipts.
- **New angle:** a neutral cost table from the three pricing pages, explaining why roundups disagree on SES: $0.10 per 1,000 is à la carte and $0.16 is the Essentials tier. At 100,000 emails a month that's about $10–16 on SES, $35 on Resend, and on Postmark, from the 10,000-email tier's overage rates, $15 + 90 × $1.80 = $177 on Basic, $16.50 + 90 × $1.30 = $133.50 on Pro and $18 + 90 × $1.20 = $126 on Platform. Use the cheapest plan that fits in the table, and check the page's 100,000-email tier, which may be lower still. Search found no independent inbox-placement test, so say so plainly and don't rank deliverability. It pairs with topic 16's DNS checklist.
- **Sources:** https://resend.com/pricing *(read 2026-10-31)*, https://postmarkapp.com/pricing *(read 2026-10-31)*, https://aws.amazon.com/ses/pricing/ *(read 2026-10-31)*, https://devtoollab.com/blog/best-email-api-providers (found 2026-10-31; to cross-check).
- **Internal links:** /tools/privacy/email-header-analyzer/, /tools/seo/email-subject-tester/, /tools/business/unit-economics-calculator/.
- **Status:** parked 2026-12-01: a price list that dates in months, and no deliverability test is possible from a lane; fails tests 2 and 3.

### 44. Free trial conversion rates: why the benchmarks disagree · `later`
- **Keyword:** `free trial conversion rate` (level 4; HN 1). Also `freemium vs free trial` (level 4; HN 1; Wikipedia "Freemium" 9,102/mo). Evidence: [Appendix C](#appendix-c-demand-evidence-2026-10-31).
- **Search intent:** a benchmark lookup. A founder wants to know whether their rate is good, and whether to ask for a card.
- **New angle:** the published numbers use different denominators. Line up each study's sample and definition, then convert to visitor-to-paid. First Page Sage's own organic table gives 8.5% × 18.2% = 1.55% for no-card trials against 2.5% × 48.8% = 1.22% with a card, so the "48.8%" winner loses per visitor. It also counts one paid month as a conversion, so model what retention does to the comparison. Check ChartMogul's figures at the source: search shows them only second-hand.
- **Sources:** https://www.firstpagesage.com/seo-blog/saas-free-trial-conversion-rate-benchmarks/ *(read 2026-10-31)*, https://visionary-marketing.co.uk/blog/saas-free-trial-conversion-statistics-2026 (found 2026-10-31), https://userpilot.com/blog/free-trial-conversion-rate/ (found 2026-10-31), ChartMogul's own report (https://chartmogul.com/reports/).
- **Internal links:** /tools/business/conversion-rate-calculator/, /tools/business/sample-size-calculator/, /tools/business/ab-test-calculator/, /articles/credit-based-pricing-12-tools.
- **Bar:** cares ✓ (`free trial conversion rate` level 4) · evergreen ✓ · own research ✓ (a calculation readers can check: every benchmark converted to visitor-to-paid) · new ✓ (the "48.8%" card-up-front winner loses per visitor).
- **Status:** todo

### 45. Passport photo sizes by country, from each government's own page · `later`
- **Keyword:** `passport photo size` (level 4). Also `passport photo maker` (level 3; HN 3; Wikipedia "Passport" 14,180/mo). Evidence: [Appendix C](#appendix-c-demand-evidence-2026-10-31).
- **Search intent:** a lookup, then do it now. An applicant wants the exact size for their country, and why an upload was refused.
- **New angle:** one table of print size, pixel size, file-size limit and head height, each cell from the government's page and dated (third-party guides disagree, and search shows UK pixel limits only on non-official sites). Add our measured output from `QUALITY-MEDIA.md`: US 600×600, UK 900×1157, India 630×810, Schengen 413×531, each printing at its document size. Don't suggest a free photo guarantees acceptance.
- **Sources:** https://www.gov.uk/photos-for-passports/digital-photo-rules (found 2026-10-31), https://www.canada.ca/en/immigration-refugees-citizenship/services/canadian-passports/photos.html (found 2026-10-31), https://travel.state.gov/content/travel/en/passports/how-apply/photos.html (found 2026-10-31; blocks our fetcher, the HEIC post used the adoption.state.gov mirror; its 600×600 digital spec is on the visa pages, so check what applies to passports), https://photogov.net/knowledge/requirements/canada-passport-photo-requirements/ (found 2026-10-31; a vendor, to compare with the official page), ICAO Doc 9303 (find the current URL; our guess returned 404).
- **Internal links:** /tools/photo/passport-photo-maker/, /tools/photo/us-passport-photo/, /tools/photo/uk-passport-photo/, /tools/photo/india-passport-photo/, /tools/photo/compress-image-to-50kb/.
- **Bar:** cares ✓ (`passport photo size` level 4) · evergreen ✓ (specs change rarely; one dated table) · own research ✓ (a table gathered from each government page, plus our measured output) · new ✓ (pixel, file and print specs in one place, each from the official page).
- **Status:** todo

### 46. llms.txt and robots.txt: what AI bots actually read · `later`
- **Keyword:** `llms txt` (level 3; HN 66). Also `block ai crawlers` (level 2; HN 27), `gptbot` (level 2; HN 110; Wikipedia "Robots.txt" 12,172/mo). Evidence: [Appendix C](#appendix-c-demand-evidence-2026-10-31).
- **Search intent:** a decision. A site owner asks whether to add llms.txt, and whether a robots.txt block stops AI bots.
- **New angle:** the adoption figures clash because the samples do: 28% of Ahrefs' 137,210 domains (an upper bound, by its own note), 10.13% of SE Ranking's 300,000, 7.4% of the Fortune 500, and 36,120 files in Originality.ai's 3M sites. Reconcile them, then pair the file with what bots did: 97% of files had zero requests in May 2026, AI retrieval bots made 1.1% of the requests, and SE Ranking found no link to citations. For robots.txt, use Kim et al.'s table: GPTBot 1.000 and ClaudeBot 1.000 on disallow-all, Bytespider 0.000 (all Table 6; its Table 7 gives Bytespider 0.02, unexplained). Table 5's 0.307 is the "Directive average" for disallow-all, a figure across bot categories whose formula the paper doesn't give, so don't call it the average bot, and don't mix it with Table 6. It feeds topic 24.
- **Sources:** https://ahrefs.com/blog/llmstxt-study/ *(read 2026-10-31)*, https://www.searchenginejournal.com/llms-txt-shows-no-clear-effect-on-ai-citations-based-on-300k-domains/ *(read 2026-10-31; find SE Ranking's original)*, https://ppc.land/llms-txt-adoption-rises-8-8x-but-97-of-files-get-zero-ai-requests/ *(read 2026-10-31)*, https://originality.ai/blog/llms-txt-tracking-study (found 2026-10-31), https://arxiv.org/html/2505.21733v2 *(read 2026-10-31; a preprint)*.
- **Internal links:** /tools/seo/robots-txt-generator/, /tools/seo/robots-txt-tester/, /tools/seo/sitemap-generator/.
- **Bar:** cares ✓ (`llms txt` level 3; HN 66) · evergreen ✓ (the question "do bots read it" lasts; the numbers are rerun) · own research ✓ (our own server logs, below) · new ✓ (what AI bots fetched on a real site, by user agent).
- **Experiment (2026-12-01):** Count, from buffermint.com's own access logs over at least 8 weeks, fetches of `/robots.txt`, `/llms.txt` and `/tools/llms.txt` by AI crawler user agents (GPTBot, ClaudeBot, PerplexityBot and others, verified by their published IP ranges where possible), and whether disallowed paths were fetched anyway. The logs are on the VPS; the coordinator may need to give the lane read access, so ask before assuming it.
- **Blocker:** buffermint.com is served by Cloudflare Pages, so its requests never reach the VPS (`/var/log/caddy/buffermint.log` covers only the noindex preview host, `stats.log` only GoatCounter hits). Needs Cloudflare request logs or a Pages Function that logs bot fetches before the experiment can run (review, 2026-12-01).
- **Status:** todo

### 47. Launching on Hacker News: what 12 months of Show HN scores show · `later`
- **Keyword:** `hacker news launch` (level 2; HN 2; Wikipedia "Hacker News" 5,900/mo). Also `product hunt launch` (level 4; HN 63). `show hn` is level 2, and its HN count is meaningless because every Show HN contains the phrase. Weakest search demand in this batch: ranked here for the founder audience and the data. Evidence: [Appendix C](#appendix-c-demand-evidence-2026-10-31).
- **Search intent:** how-to. A founder about to launch wants to know the odds and what a good post looks like.
- **New angle:** the most-cited numbers are from 2014 (Minimaxir, a dataset of about 20,000 Show HN posts: on average 19.33% of a day's Show HN posts hit the front page in the months before the Show HN section launched, 16.37% after; there is no single overall figure), and search found no recent study. Pull 12 months from the Algolia API and report score distribution, title patterns, and link type (repo, site, demo). A first query for 1 Oct 2025 – 30 Sep 2026: 3,799 posts at 10+ points and 767 at 100+ (both exact counts). The total came back as an estimate we don't trust, so page through for the denominator. Say which traffic results come from founders' own write-ups, not from us.
- **Sources:** https://hn.algolia.com/api (the data), https://minimaxir.com/2014/07/show-hn/ *(read 2026-10-31)*, https://www.amplifypartners.com/blog-posts/what-gets-to-the-front-page-of-hacker-news (found 2026-10-31), https://www.lucasfcosta.com/blog/hn-launch (found 2026-10-31), https://www.indiehackers.com/post/front-page-of-hn-the-full-postmortem-traffic-lessons-surprises-cbe9e0a7f6 (found 2026-10-31).
- **Internal links:** /articles/launch-your-micro-saas-product, /articles/when-is-the-right-time-to-launch-an-mvp, /tools/seo/headline-analyzer/.
- **Bar:** cares ~ (weak search, level 2, but founders ask it; kept for the data) · evergreen ✓ (rerun yearly) · own research ✓ (12 months of Show HN from the Algolia API) · new ✓ (a 2025–26 distribution; the most-cited one is from 2014).
- **Status:** parked 2026-12-01: weak demand (level 2), so it fails test 1, as topic 32 does; it comes back with stronger demand evidence.

### 48. How many pages is 1,000 words? We typeset it 48 ways · `next`
- **Keyword:** `how many pages is 1000 words` (Content studio band high, score 100, Google and Bing; 38 ideas, 10 high, most of them the same question with "single spaced", "double spaced", "MLA", "APA", "handwritten"). Evidence: [Appendix D](#appendix-d-demand-evidence-2026-12-01).
- **Lasting question:** a student or writer with a word limit wants to know how many pages it fills, and why the answers online differ.
- **Demand:** the band above, and the long tail of format variants shows people ask it for their own setup. We also have a tool that answers it (`/tools/education/words-to-pages/`), so the post can test our own estimate.
- **Search intent:** a quick answer, then "for my format".
- **Experiment:** cut 3 public-domain texts (Project Gutenberg: a novel, an essay, a technical manual) to exactly 1,000 words, typeset each with LibreOffice headless in 4 metric-compatible fonts (Liberation Serif = Times New Roman, Liberation Sans = Arial, Carlito = Calibri, Caladea = Cambria) × 11 and 12 pt × single, 1.5 and double spacing, on US Letter and A4, plus the MLA and APA presets; count pages from the PDFs. Then run the same texts through our words-to-pages tool and report how far its estimate is from the measured count.
- **Expected finding:** one sentence like "1,000 words runs from about 1.6 to 4.3 pages; spacing moves it 2×, the font up to 20%, and the text itself (dialogue vs dense prose) about 10%", with the exact numbers from the run.
- **Sources:** https://style.mla.org/formatting-papers/ (to open), https://apastyle.apa.org/style-grammar-guidelines/paper-format (to open), https://github.com/liberationfonts/liberation-fonts (metric compatibility, to open), https://help.libreoffice.org/latest/en-US/text/shared/guide/start_parameters.html (headless conversion, to open), https://www.gutenberg.org/ (the texts).
- **Internal links:** /tools/education/words-to-pages/, /tools/text/word-counter/, /tools/text/word-frequency-counter/.
- **Bar:** cares ✓ · evergreen ✓ (fonts and page sizes don't change) · own research ✓ (48+ typesetting runs) · new ✓ (a measured range by font, spacing and text type; ranking pages give one rule of thumb).
- **Status:** published 2026-12-04 (lane t-20261202-blog-post; goes live when its review merges) → `/articles/how-many-pages-is-1000-words` (153 PDFs typeset with LibreOffice 26.2: 3 texts × 48 setups + MLA/APA/Word 2013 presets; essay 2.66 pages at 12-pt Times double on Letter, dialogue 3.36; text type +26% vs font +9.5%; our calculator 32% high on the essay)

### 49. How many words is a 5-minute speech? Timed from 100 speeches · `next`
- **Keyword:** `how many words is a 5 minute speech` (Content studio band high, score 100, Google and Bing; 28 ideas, 8 high; Wikipedia "Words per minute" 4,101/mo). Evidence: [Appendix D](#appendix-d-demand-evidence-2026-12-01).
- **Lasting question:** someone writing a talk, toast or video script wants to know how many words fit in their time.
- **Demand:** the band above; the variants (3–5, 5–7 minutes, "on average") show the same question at other lengths.
- **Search intent:** a number to write to.
- **Experiment:** build a data set of 100 speeches with an official transcript and a known running time (US presidential addresses from the American Presidency Project, TED talks with transcripts, UK parliamentary speeches with video timestamps). Count words with our word counter, divide by time, and report words per minute by setting (scripted address, talk, debate), with the median and the 10th–90th percentile range. Compare with text-to-speech defaults.
- **Expected finding:** "a 5-minute speech is about N words, but real speakers range from A to B wpm; scripted addresses run slower than talks", with N, A and B from the data, and whether the common 130 wpm rule holds.
- **Sources:** https://www.presidency.ucsb.edu/ (transcripts, to open), https://www.ted.com/talks (transcripts and durations, to open), https://hansard.parliament.uk/ (to open), https://en.wikipedia.org/wiki/Words_per_minute (the rule of thumb to test).
- **Internal links:** /tools/text/teleprompter/, /tools/text/word-counter/, /tools/text/text-to-speech/.
- **Bar:** cares ✓ · evergreen ✓ · own research ✓ (a timed data set) · new ✓ (a measured spread by setting, not one quoted rate).
- **Status:** published 2026-12-10 (lane t-20261209-blog-post; goes live when its review merges) → `/articles/how-many-words-is-a-5-minute-speech` (211 timed speeches: 100 random TED talks, 61 Supreme Court arguments of OT2023 via Oyez, 50 State of the Union addresses 1964–2026; median wpm on the clock 152 / 176 / 105, so 5 minutes = 762 / 882 / 523 words; 84 of 100 TED speakers faster than 130 wpm. Planned Hansard and TTS comparison not run: Hansard times are per minute, browser voices differ by device)

### 50. 128 vs 320 kbps: what an objective listening test hears · `next`
- **Keyword:** `128 vs 320 kbps` (Content studio band high, score 100, Google and Bing; 18 ideas, 6 high, including "is 128 or 320 kbps better"). Evidence: [Appendix D](#appendix-d-demand-evidence-2026-12-01).
- **Lasting question:** is a 320 kbps file worth twice the space of 128, and at what bitrate does the difference stop being audible?
- **Demand:** the band above.
- **Search intent:** a decision with a reason.
- **Experiment:** take 10 CC-licensed music clips across genres (Free Music Archive, licences noted), encode with LAME at 96, 128, 192, 256 and 320 kbps CBR and V0/V2, and with AAC at 96–256; score each against the lossless original with ViSQOL (Google, Apache-2.0) and record each encode's lowpass cutoff from a spectrogram. Report score against size, and the cutoff against published hearing thresholds by age.
- **Expected finding:** "scores plateau at about X kbps for MP3 and Y for AAC; 128 kbps MP3 cuts everything above ~16–17 kHz, which most adults over Z can't hear", with the numbers from the run.
- **Sources:** https://github.com/google/visqol (to open), https://lame.sourceforge.io/using.php (to open), https://www.itu.int/rec/R-REC-BS.1534 (MUSHRA, the listening-test standard, to open), https://freemusicarchive.org/ (clips and licences).
- **Internal links:** /tools/files/m4a-to-mp3/, /tools/files/video-to-mp3/, /tools/files/mp3-to-wav/.
- **Bar:** cares ✓ · evergreen ✓ (MP3 and AAC are fixed formats) · own research ✓ (encodes scored with an open metric) · new ✓ (where the score stops rising, per codec, on stated clips).
- **Status:** published 2026-12-28 (lane t-20261228-blog-post; goes live when its review merges) → `/articles/128-vs-320-kbps` (11 lossless clips × 18 encodes scored with ViSQOL 3.3.3: 128 vs 320 kbps MP3 median 4.30 vs 4.70; with both sides cut at 16 kHz 4.67 vs 4.73, so 85% of the gap is sound above 16 kHz; lossless cut at 16 kHz alone 4.35)

### 51. How long to crack a password: the table, worked from benchmarks · `next`
- **Keyword:** `how long to crack a password` (Content studio band high, score 65, Google; 18 ideas, 5 high; "how long to crack a password calculator" scores 100 on both engines; Wikipedia "Password cracking" 2,995/mo). Evidence: [Appendix D](#appendix-d-demand-evidence-2026-12-01).
- **Lasting question:** how long does my password need to be, and does the widely shared cracking chart apply to me?
- **Demand:** the band above; "by length", "chart" and "calculator" variants.
- **Search intent:** a number and a rule to act on.
- **Experiment:** take hashcat's own published benchmark rates (and run `hashcat -b` on the VPS CPU for a stated baseline), then work out the time to exhaust each length × character set for MD5, SHA-256, bcrypt cost 10 and 12, and Argon2id at OWASP's parameters, for one GPU and a rented cluster. Measure the entropy of 10,000 outputs from our password generator and passphrase mode to show what they reach.
- **Expected finding:** "the hash decides more than the length: a 10-character random password falls in about A under unsalted MD5 but takes B under bcrypt cost 12", with the numbers worked and the sheet published.
- **Sources:** https://hashcat.net/hashcat/ (to open), https://cheatsheetseries.owasp.org/cheatsheets/Password_Storage_Cheat_Sheet.html (to open), https://pages.nist.gov/800-63-4/sp800-63b.html (to open), https://www.rfc-editor.org/rfc/rfc9106 (Argon2, to open).
- **Internal links:** /tools/privacy/password-generator/, /tools/privacy/password-strength-checker/, /tools/dev/hash/.
- **Bar:** cares ✓ · evergreen ✓ (the method; GPU rates are one updatable column) · own research ✓ (a calculation readers can rerun, plus a measured baseline) · new ✓ (the table split by hash, which the widely shared chart leaves out).
- **Status:** published 2026-12-25 (lane t-20261225-blog-post; dated 2026-12-12, the nearest free date; goes live when its review merges) → `/articles/how-long-to-crack-a-password` (hashcat 6.2.6 RTX 4090 benchmark scaled to bcrypt 10/12 and PBKDF2 600k: 4 character sets × 6 lengths × 5 hashes, one card and 12; 8 random characters of 95 take 11 hours under MD5 and 146,000 years under bcrypt 12, the hash worth about 4 characters; VPS CPU baseline incl. Argon2id; 10,000 passwords and passphrases from our generator checked)

### 52. OCR accuracy: what scan quality does to the error rate · `next`
- **Keyword:** `ocr accuracy` (Content studio band high, score 100, Google and Bing; 35 ideas, 9 high, including "ocr accuracy benchmark" and "ocr accuracy rate"). Evidence: [Appendix D](#appendix-d-demand-evidence-2026-12-01).
- **Lasting question:** how accurate is OCR on my scans and phone photos, and what should I change to get fewer errors?
- **Demand:** the band above.
- **Search intent:** a number, then a fix.
- **Experiment:** render 10 pages of known text (public-domain books and a form) to images at 72, 100, 150, 200 and 300 dpi, then add skew, blur, JPEG compression and a phone-photo shot of a printout; run Tesseract (the engine our OCR tool uses in the browser) on each and score character and word error rate against the known text with the ISRI evaluation tools.
- **Expected finding:** "below about N dpi the word error rate jumps from A% to B%; a 3° skew costs more than JPEG compression", with the measured numbers.
- **Sources:** https://github.com/tesseract-ocr/tesseract (to open), https://tesseract-ocr.github.io/tessdoc/ImproveQuality.html (to open), https://github.com/eddieantonio/ocreval (ISRI tools, to open), https://ocr-d.de/en/gt-guidelines/trans/ (ground-truth transcription rules, to open), https://www.gutenberg.org/ (texts).
- **Internal links:** /tools/pdf/ocr-pdf/, /tools/pdf/pdf-to-word/, /tools/photo/resize-image/.
- **Bar:** cares ✓ · evergreen ✓ · own research ✓ (a controlled degradation test) · new ✓ (error rate per input change, on one stated engine).
- **Status:** published 2026-12-11 (lane t-20261211-blog-post; dated 2026-11-19, the nearest free date; goes live when its review merges) → `/articles/ocr-accuracy-scan-quality` (24 typeset documents, 1,064 runs, 1,889 pages through Tesseract 5.5.0 with our tools' best_int model, scored by CER/WER: under 1% word errors from an x-height of ~8 px, 22% at 5–6 px, nothing gained past 10 px; a 2° tilt silently dropped 39% of the text (0.9% WER at 1°); a half-brightness shadow 17.6% WER with Otsu, 0.72% with Sauvola; JPEG q5 at 300 dpi 0.72% vs 0.58%; 100 dpi enlarged 2× went from 8.0% to 0.77% WER, while `--dpi 300` on it raised CER 1.7% → 26%; PSM 3 split ledger lines into columns on 5 of 18 docs, PSM 6 none. Planned phone photo not taken: a shadow stands in for uneven light)

### 53. How big is a 1-minute video, and which format is smallest · `next`
- **Keyword:** `how big is a 1 minute video` (Content studio band high, score 100, Google and Bing; 5 ideas, 4 high). Also `best video format for small file size` (band high, score 100, Google and Bing). Evidence: [Appendix D](#appendix-d-demand-evidence-2026-12-01).
- **Lasting question:** how much space does a minute of video take at each resolution, and which format makes it smallest at the same quality?
- **Demand:** both phrases above, each high on both engines.
- **Search intent:** a number, then a choice.
- **Experiment:** encode CC-BY open-movie footage (Blender Studio films) at 720p, 1080p and 4K, 30 and 60 fps, with H.264, HEVC, VP9 and AV1 through FFmpeg, at the bitrates phones record at and at matched quality (VMAF 93); report MB per minute for each, and run our video compressor's presets on the same clips.
- **Expected finding:** "a minute of 1080p30 is about A MB as a phone records it and B MB at the same quality in AV1; HEVC saves about C% over H.264", from the run.
- **Sources:** https://trac.ffmpeg.org/wiki/Encode/H.264 (to open), https://github.com/Netflix/vmaf (to open), https://studio.blender.org/films/ (footage and licences, to open), https://developer.android.com/media/platform/supported-formats (to open), https://aomedia.org/ (AV1, to open).
- **Internal links:** /tools/files/video-compressor/, /tools/files/video-converter/, /tools/files/video-trimmer/.
- **Bar:** cares ✓ · evergreen ✓ (the codecs are stable; device bitrates are one table) · own research ✓ (measured encodes at matched quality) · new ✓ (MB per minute at equal quality per codec).
- **Status:** published 2026-12-05 (lane t-20261204-blog-post; dated 2026-12-02; goes live when its review merges) → `/articles/how-big-is-a-1-minute-video` (243 encodes of 3 lossless Tears of Steel scenes at 720/1080/1440p: at x264 CRF 23 quality a 1080p minute is 42 MB H.264, 30 HEVC, 36 VP9, 26 AV1; defaults make HEVC look 60% smaller, 29% at equal quality; XPSNR and SSIM, no VMAF)

### 54. How many photos fit in 1 GB? Counted on real camera files · `next`
- **Keyword:** `how many photos in 1gb` (Content studio band high, score 100, Google and Bing; 30 ideas, 10 high). Evidence: [Appendix D](#appendix-d-demand-evidence-2026-12-01).
- **Lasting question:** how many photos will my storage hold, by camera and format?
- **Demand:** the band above.
- **Search intent:** a number for my phone or camera.
- **Experiment:** collect 300 original camera files with intact EXIF from Wikimedia Commons (JPEG and HEIC, phones and cameras, 12–50 MP) and CC0 RAW files from raw.pixls.us; read model, megapixels and size with ExifTool; report the median MB per photo and photos per GB by megapixel and format, and what our JPEG compressor and HEIC converter do to the count.
- **Expected finding:** "a 12 MP phone photo is about A MB as JPEG and B MB as HEIC, so roughly C and D per GB; RAW holds about E", from the data set.
- **Sources:** https://commons.wikimedia.org/ (originals, to open), https://exiftool.org/ (to open), https://raw.pixls.us/ (RAW samples, to open), https://github.com/strukturag/libheif (to open).
- **Internal links:** /tools/photo/compress-jpeg/, /tools/files/heic-to-jpg/, /articles/heic-to-jpg-what-you-lose.
- **Bar:** cares ✓ · evergreen ✓ (megapixels move slowly; the table is rerun) · own research ✓ (a gathered data set) · new ✓ (medians from real files, not a single "average photo" size).
- **Status:** todo

### 55. PNG vs JPG file size, measured on four kinds of image · `next`
- **Keyword:** `png vs jpg file size` (Content studio band high, score 100, Google and Bing; 10 ideas, 3 high; Wikipedia "PNG" 17,180/mo). Evidence: [Appendix D](#appendix-d-demand-evidence-2026-12-01).
- **Lasting question:** which format gives the smaller file for my image, and when does PNG win?
- **Demand:** the band above, plus the questions "is png smaller than jpg".
- **Search intent:** a rule by image type.
- **Experiment:** a 40-image corpus in four kinds (photos, screenshots with text, logos and flat graphics, scanned documents), saved as optimised PNG (oxipng), JPEG at q75/q85/q95 (mozjpeg) and WebP; record size and SSIM, and find where PNG is both smaller and sharper.
- **Expected finding:** "for screenshots with text, PNG is smaller than JPEG q85 in A of 10 cases and always sharper; for photos JPEG is B× smaller at SSIM ≥0.98", from the run.
- **Sources:** https://www.w3.org/TR/png-3/ (to open), https://github.com/shssoichiro/oxipng (to open), https://github.com/mozilla/mozjpeg (to open), https://developers.google.com/speed/webp/docs/webp_study (to open), https://web.dev/articles/choose-the-right-image-format (to open).
- **Internal links:** /tools/photo/png-to-jpg/, /tools/photo/jpg-to-png/, /tools/photo/compress-png/, /articles/webp-avif-real-site-lcp.
- **Bar:** cares ✓ · evergreen ✓ · own research ✓ (a measured corpus) · new ✓ (the crossover by image type, with sizes and quality).
- **Status:** published 2026-12-07 (lane t-20261207-blog-post; goes live when its review merges) → `/articles/png-vs-jpg-file-size` (40 images in 4 kinds + 10 screenshots at 2×, 9 variants each with sharp 0.35.5/mozjpeg/libpng+OxiPNG/libimagequant/libwebp, FFmpeg SSIM: photos PNG 11–19× JPEG q85; lossless PNG beat q85 on only 14 of 30 screenshots and graphics, a 256-colour PNG on 30 of 30, even vs q75, SSIM ≥0.9985; scans PNG 3–17×)

### 56. JPEG quality loss: what saving the same photo 100 times does · `later`
- **Keyword:** `jpeg quality loss` (Content studio band medium, score 50, Google; 8 ideas, 2 high; "is jpeg quality 100 lossless" asked as a question; Wikipedia "Generation loss" 2,238/mo). Evidence: [Appendix D](#appendix-d-demand-evidence-2026-12-01).
- **Lasting question:** does a JPEG get worse every time I open and save it, and is quality 100 lossless?
- **Demand:** the band above (medium, so ranked lower).
- **Search intent:** a yes/no with the why.
- **Experiment:** re-encode 10 photos 100 times with libjpeg-turbo at q75, q85 and q95, with and without a crop, resize or quality change between saves; plot SSIM per generation; and check whether q100 round-trips bit for bit.
- **Expected finding:** "re-saving at the same setting stops losing quality after about N saves; a crop or a quality change between saves keeps degrading; q100 is not lossless", with the numbers.
- **Sources:** https://www.w3.org/Graphics/JPEG/itu-t81.pdf (the standard, to open), https://libjpeg-turbo.org/ (to open), https://jpeg.org/jpeg/ (to open), https://en.wikipedia.org/wiki/Generation_loss.
- **Internal links:** /tools/photo/compress-jpeg/, /tools/photo/image-compress/, /tools/photo/jpg-to-png/.
- **Bar:** cares ✓ (medium band) · evergreen ✓ · own research ✓ (a generation-loss run) · new ✓ (when the loss stops and what restarts it).
- **Status:** todo

### 57. How to find an available domain name: we checked 5,000 · `later`
- **Keyword:** `how to find an available domain name` (Content studio band high, score 100, Google and Bing; 11 ideas, 5 high). Evidence: [Appendix D](#appendix-d-demand-evidence-2026-12-01).
- **Lasting question:** a founder naming a product wants a free .com; what kinds of name are still available?
- **Demand:** the band above; every high idea is a variant of the same question.
- **Search intent:** a method that works.
- **Experiment:** generate 5,000 candidates in five kinds (single English words, two-word compounds, invented 5–8 letter names, word + suffix like -ly/-io/-hq, a verb + noun), check each .com with RDAP and DNS on one date, and report the share free by kind and length. Publish the method so readers can rerun it on their own list.
- **Expected finding:** "almost every dictionary word is taken, A% of two-word compounds and B% of invented six-letter names are free", from the run.
- **Sources:** https://www.icann.org/rdap (to open), https://www.rfc-editor.org/rfc/rfc9083 (RDAP, to open), https://www.verisign.com/en_US/domain-names/dnib/index.xhtml (registered .com counts, to open), https://github.com/dwyl/english-words (word list, to open).
- **Internal links:** /articles/how-to-get-successful-startup-ideas, /articles/launch-your-micro-saas-product.
- **Bar:** cares ✓ · evergreen ✓ (the shares move slowly; the method lasts) · own research ✓ (5,000 lookups) · new ✓ (availability by kind of name, measured).
- **Status:** todo

### 58. SaaS pricing page examples: what 100 small SaaS show · `later`
- **Keyword:** `saas pricing page examples` (Content studio band high, score 100, Google and Bing; 9 ideas, 3 high). Evidence: [Appendix D](#appendix-d-demand-evidence-2026-12-01).
- **Lasting question:** a founder writing a pricing page wants to know what is normal: how many plans, a free tier or a trial, how long, how big an annual discount.
- **Demand:** the band above. It also answers "how long should a free trial be", whose own seed returned only other products' trial lengths (see the tool notes).
- **Search intent:** examples, then a pattern to copy.
- **Experiment:** take 100 small SaaS with a public pricing page (from Show HN launches through the Algolia API, as topic 16's DNS survey did), read every page on one date, and code tier count, free plan, trial and its length, card required, annual discount, a "contact us" tier and the anchor price. Publish the sheet.
- **Expected finding:** "the typical small SaaS shows N plans, A% offer a trial (median B days), and the median annual discount is C%", from the data set.
- **Sources:** https://hn.algolia.com/api (the product list), https://www.kalzumeus.com/greatest-hits/ (pricing essays, to open), https://www.saas-capital.com/research/ (to open), https://chartmogul.com/reports/ (to open).
- **Internal links:** /tools/business/pricing-tier-calculator/, /tools/business/conversion-rate-calculator/, /articles/credit-based-pricing-12-tools.
- **Bar:** cares ✓ · evergreen ✓ (rerun yearly) · own research ✓ (a gathered data set of 100 pages) · new ✓ (distributions from small SaaS, not from big-company galleries).
- **Status:** todo

### 59. Micro-SaaS ideas: where 50 that make money got theirs · `later`
- **Keyword:** `micro saas ideas` (Content studio band medium, score 50, Google; 38 ideas, 10 high: "best micro saas ideas" 95 and "micro saas ideas reddit" 100 on both engines). Evidence: [Appendix D](#appendix-d-demand-evidence-2026-12-01).
- **Lasting question:** where do micro-SaaS ideas that actually earn come from?
- **Demand:** the band above; and our own stats: `how-to-get-successful-startup-ideas` was our second most-read article, 23 Oct–4 Nov 2026 (7 of 87 article views).
- **Search intent:** ideas, and a way to find one.
- **Experiment:** collect 50 small products with public, verified revenue (revenue-verified listings and founder interviews), code where each idea came from (the founder's own job, a gap in a bigger tool, a platform add-on, a rule or format change, a copied product for a new market), its market and its price. Report the shares and five examples per origin.
- **Expected finding:** "A of 50 came from the founder's own work; B were add-ons to one platform", from the data set.
- **Sources:** https://www.indiehackers.com/products (to open), https://acquire.com/ (listings, to open), https://paulgraham.com/startupideas.html (to open), https://hn.algolia.com/api.
- **Internal links:** /articles/how-to-get-successful-startup-ideas, /articles/launch-your-micro-saas-product. It is a new post with its own slug (the scheduled lane writes new files only); once it is live, a refresh task 301s the 2021 `/articles/micro-saas-ideas` to it (`buffermint-pages/static/_redirects`).
- **Bar:** cares ✓ (and our own stats) · evergreen ✓ (origins don't date; the examples are one section) · own research ✓ (a coded data set) · new ✓ (origins of ideas that earn, counted).
- **Status:** todo

### 60. How 50 SaaS founders got their first 10 customers · `later`
- **Keyword:** `how to get first customers for saas` (Content studio band high, score 65, Google; 2 ideas). Evidence: [Appendix D](#appendix-d-demand-evidence-2026-12-01).
- **Lasting question:** a founder who just launched wants to know where the first customers actually come from, and how long it takes.
- **Demand:** the band above; and our own stats: `when-is-the-right-time-to-launch-an-mvp` was our most-read article, 23 Oct–4 Nov 2026 (8 of 87 article views), so launch questions are what our readers come for.
- **Search intent:** a method, with proof it worked for someone.
- **Experiment:** read 50 first-person founder write-ups (Indie Hackers interviews, Show HN postmortems) and code the channel of the first 10 customers (own network, a community post, cold outreach, a marketplace listing, search), days from launch to first payment, and price. Report the shares and medians, with each write-up linked.
- **Expected finding:** "A% of the first 10 customers came from B; the median wait for the first payment was C days", from the data set.
- **Sources:** https://www.indiehackers.com/interviews (to open), https://paulgraham.com/ds.html (to open), https://hn.algolia.com/api, https://www.ycombinator.com/library (to open).
- **Internal links:** /articles/when-is-the-right-time-to-launch-an-mvp, /articles/launch-your-micro-saas-product.
- **Bar:** cares ✓ (and our own stats) · evergreen ✓ · own research ✓ (a coded data set) · new ✓ (channels and timing, counted, rather than a list of tactics).
- **Status:** todo

### 61. How many time zones are there? We counted them in tzdata · `later`
- **Keyword:** `how many time zones are there` (Content studio band high, score 100, Google, Bing and YouTube; 65 ideas, 17 high: "how many time zones are there in the world" 100, "… and why" 95). Evidence: `company/research/blog-topics-2026-12b.md`, candidate J (ops f05f84c5), and the Appendix D row.
- **Lasting question:** how many time zones are there, and why does the answer change with what you count?
- **Demand:** the band above, the widest cluster of the round; people also ask country forms ("… in russia", "… in the us", "… in australia"). Wikipedia "Time zone" 70,357 a month (Content studio's match, on topic; the Wikimedia API agrees); "Tz database" 6,356 a month (Wikimedia API). GoatCounter: `/tools/math/time-zones/` has no non-crawler view, so it gives no demand evidence.
- **Search intent:** a number, then why.
- **Experiment:** count from the IANA time zone database (public domain; tzdata 2026f is on the VPS) with Python `zoneinfo`: zones, distinct UTC offsets in use on a given day, offsets that aren't whole hours, zones that change offset in the year (DST), and per-country counts. Then count how often some place changes its clock rules each year since 1970. A plain walk of transitions mostly counts the twice-yearly DST switches, so a rule change must be defined first: a zone's standard offset, DST offset or switch dates differ from the year before (from `zdump -v` per zone and year; `zoneinfo` has no public transitions API), with the tzdata NEWS file as a cross-check. Pilot run (11 Dec 2026): the VPS's compiled tzdata 2026f (`tzdata.zi`, whose header lists backzone among its inputs, so the post must say which build it counts) has 436 Zone lines and 162 links; `zoneinfo.available_timezones()` lists 486 names; `zone1970.tab` lists 312, one per region whose clocks have agreed since 1970. Across those 312: 39 distinct offsets across 15 Jan and 15 Jul 2026, 13 of them not whole hours (including +5:45, +8:45, +12:45 and +13:45); 105 zones have a different offset in January than in July. The post reruns this with the script published.
- **Expected finding:** the measured answer is a set of numbers that depend on what you count (offsets in use today, zones, offsets ever used), each with the script that gives it, plus how often the world changes its clocks per year.
- **Sources:** https://www.iana.org/time-zones (the database and its NEWS file, to open), https://docs.python.org/3/library/zoneinfo.html (to open), https://github.com/eggert/tz (zdump and sources, to open), https://en.wikipedia.org/wiki/Time_zone (to open).
- **Internal links:** /tools/math/time-zones/, /tools/dev/timestamp/.
- **Bar:** cares ✓ (widest cluster) · evergreen ✓ (the question is permanent; the counts change slowly and go in one table dated by tzdata version; a yearly rerun updates it) · own research ✓ (our own count from the database) · new ✓ ("24" is the common answer; ranking pages don't split the definitions or count rule changes per year). Risk (test 4): if the post stops at "39 offsets", which reference pages list, it fails; the new parts must be the definition split and the rate of rule changes. The country forms invite a list post: keep them to one table from the same script.
- **Status:** published 2026-12-14 (lane t-20261214-blog-post; goes live when its review merges) → `/articles/how-many-time-zones-are-there` (tzdata 2026f counted with Python zoneinfo: 37 offsets at any hour of 2026, 39 over the year, 62 clock behaviours from 2027, 312 regions since 1970, 598 names; countries changing clock rules 29.4/yr in the 1970s → 6.8/yr since 2016 without Morocco and Western Sahara)

### 62. Does opening a CSV lose leading zeros? We tested 500 files · `later`
- **Keyword:** `does csv remove leading zeros` (Content studio band high, score 100, Google and Bing; 44 ideas, 13 high, nearly all the same problem: "does csv remove leading zeros" 100, "how to keep leading zeros in csv" 100, "csv drops leading zeros"). Also "why csv removes leading zeros". Evidence: `company/research/blog-topics-2026-12b.md`, candidate K.
- **Lasting question:** does opening or converting a CSV silently change my values, and how often?
- **Demand:** the band above. Wikipedia: Content studio matched nothing on topic (see its tool gaps); Wikimedia API "Comma-separated values" 21,176 a month, "Leading zero" 777. GoatCounter: no non-crawler view of the CSV tools.
- **Search intent:** why it happens and how to stop it.
- **Experiment:** sample 500 CSV files from a public open-data catalogue (a government CKAN catalogue's API lists CSV resources; record each file's licence and drop any without an open one). Convert each with LibreOffice headless (`soffice --convert-to xlsx`), recording the exact CSV filter options used, since headless defaults can differ from the import dialog a person sees; read the cells back with `zipfile` and the sheet XML and diff every value against the original text. Classify each change: leading zeros lost (postcodes, IDs, phone numbers), long numbers rounded past 15 significant digits, text turned into dates, "1E5"-style text turned into numbers, trimmed whitespace. Which of these LibreOffice's default import triggers must be checked first with a pilot file holding one example of each (date detection may be narrower than in other programs); the post reports only the classes the pilot confirms and says the others weren't tested. Cap each file at 20 MB and the sample at 2 GB, and check `df` first. Needs nothing new.
- **Expected finding:** the share of real public CSV files where a default conversion silently changes at least one value, split by cause, and which column names are most at risk.
- **Sources:** https://www.rfc-editor.org/rfc/rfc4180 (CSV, to open), https://docs.ckan.org/en/latest/api/ (the catalogue API, to open), https://help.libreoffice.org/latest/en-US/text/shared/guide/csv_params.html (import options, to open), https://en.wikipedia.org/wiki/Comma-separated_values (to open).
- **Internal links:** /tools/files/csv-to-excel/, /tools/dev/csv-to-json/, /tools/files/excel-to-csv/.
- **Bar:** cares ✓ · evergreen ✓ (CSV has no types, so every spreadsheet guesses; the tested version goes in one dated method line) · own research ✓ (500 files converted and diffed) · new ✓ (ranking pages explain the workaround; none measures how common it is). Risk (test 3): it rests on one spreadsheet program's defaults; say so plainly, don't claim other programs behave the same, and name no product beyond the open-source one used for the test. Test 4 if the post turns into a how-to list: lead with the counts.
- **Status:** published 2026-12-17 (lane t-20261216-blog-post, `source/_posts/does-csv-remove-leading-zeros.blade.md`; sample: 501 files from three government CKAN catalogues, Canada, UK and Australia, since catalog.data.gov no longer answers the CKAN API; 498 different files once three duplicate pairs count once; fact-checked and approved by t-20261216-blog-post-review)

### 63. Why is my .xlsx or .docx so large? We unzipped 300 · `later`
- **Keyword:** `why is my excel file so large` (Content studio band high, score 100, Google, Bing and YouTube; 21 ideas, 6 high: "… all of a sudden" 100, "… with little data", "… without formulas"); also `why is my word document so large` (high, 100, Google and Bing; 13 ideas, 4 high; "… file size so large" 98). The keywords name the programs: quote them only as search evidence in `research.md`; the title and post say ".xlsx" and ".docx" (the format), not a product. Evidence: `company/research/blog-topics-2026-12b.md`, candidate L.
- **Lasting question:** why is my office file far bigger than its content?
- **Demand:** the band above. Wikipedia: Content studio matched the two programs' own articles (36,325 and 48,831 a month), which are about the programs, not the question; Wikimedia API "Office Open XML" 6,211 a month. GoatCounter: no non-crawler view of the related tools.
- **Search intent:** a cause and a fix.
- **Experiment:** collect about 300 real `.xlsx` and `.docx` files from public government and university sites (licence recorded; the same open-data catalogue as topic 62 lists XLSX resources). Each file is a ZIP, so break its bytes down by part with `zipfile`: worksheet XML, shared strings, styles (count of cell formats), images and media, pivot caches, embedded fonts, thumbnails, printer settings, and for sheets the declared used range against the cells that hold data. Then apply one fix at a time and measure the saving: re-save with LibreOffice headless, drop unused styles, recompress images. Needs an image library for the recompression step (Pillow in a venv, or a Node one; Pillow isn't installed); the rest is stdlib plus `soffice`.
- **Expected finding:** shares of total bytes by cause across real files, and the "little data, big file" cases explained by number (a used range of a million empty formatted rows, thousands of duplicate styles, an uncompressed image).
- **Sources:** https://ecma-international.org/publications-and-standards/standards/ecma-376/ (Office Open XML, to open), https://docs.python.org/3/library/zipfile.html (to open), https://docs.ckan.org/en/latest/api/ (the catalogue API, to open), https://en.wikipedia.org/wiki/Office_Open_XML (to open).
- **Internal links:** /tools/files/excel-viewer/, /tools/files/excel-to-csv/, /tools/text/text-to-word/.
- **Bar:** cares ✓ · evergreen ✓ (the OOXML format, ISO/IEC 29500, is stable) · own research ✓ (300 real files unzipped and measured) · new ✓ (ranking pages list causes; they don't measure them). Risk: it mirrors candidate A ("Why is my PDF so large?") of `company/research/blog-topics-2026-12.md`, not yet a topic here (same method, different format); if that post is written first, link to it and keep this one to the Office-specific causes. No tool of ours slims these files (tool gap).
- **Status:** published 2026-12-24 (lane t-20261218-blog-post, reviewed and dated 2026-12-24) → `/articles/why-is-my-xlsx-or-docx-file-so-large` (303 open-licensed government files, 201 .xlsx and 102 .docx, unzipped part by part: 186 spreadsheets flagged "super fast" ZIP compression and a byte-identical rezip saved 19.7% of their bytes; format-only rows took 25%+ in 7; pictures, mostly PNG photos and maps, made the big documents)

### 64. How long is a sleep cycle? Measured in 153 recorded nights · `later`
- **Keyword:** `how long is a sleep cycle` (Content studio band high, score 100, Google, Bing and YouTube; 37 ideas, 11 high: "… for adults" 100, "… typical sleep cycle" 100, "how long does a sleep cycle last" 99; also "how long is a full sleep cycle", plus baby and nap forms). Evidence: `company/research/blog-topics-2026-12c.md`, candidate Q (ops 3a710dd1, review fixes fed13d0e).
- **Lasting question:** how long is a sleep cycle, really, and is "about 90 minutes" what recorded nights show?
- **Demand:** the band above (Content studio). Wikipedia "Sleep cycle" 2,898 a month (Content studio, as a broader article; the Wikimedia API agrees), "Rapid eye movement sleep" 12,499, "Polysomnography" 2,517 (Wikimedia API). Content studio's Wikipedia source came back `partial` on that run (a Wikipedia "too busy" error). GoatCounter: `/tools/health/sleep-calculator/` has no non-crawler view, so it gives no demand evidence.
- **Search intent:** a number, then whether it holds.
- **Experiment:** the Sleep-EDF Expanded database (PhysioNet, ODC-By 1.0): 153 home "sleep-cassette" recordings of healthy people aged 25–101, plus 44 "sleep-telemetry" hospital nights of people with mild trouble falling asleep, half of them on temazepam, each with an expert-scored hypnogram in 30-second epochs. The headline uses the 153 cassette nights only; the telemetry nights, if used, are reported apart (placebo against drug). Read the EDF+ annotations with a short stdlib script, find REM periods (REM epochs less than 15 minutes apart merged), and measure each cycle from sleep onset or the end of one REM period to the end of the next. Report the distribution (median, quartiles, the share within 80–100 min), first cycle against later ones, and by age band. Then check our own `sleep-calculator`, which defaults to 90-minute cycles: for each real night, how often its "wake between cycles" times land in light sleep or wake. Pilot run (first 20 cassette hypnograms, 86 KB): 89 cycles, median 94 min, quartiles 78–116 min, range 44–255 min, only 27 of 89 (30%) within 80–100 min; first-cycle median 100 min. The pilot is about 10 people (two nights each, the lowest subject numbers); the review's independent rerun of the same method on the same 20 files gave 90 cycles, median 93 min, quartiles 78–116, 28 in 80–100 min (31%), the gap being one 15-minute edge cycle, so the post must pin its edge rules in the published script. The full analysis treats the two nights of one person as one subject (per-person medians, or grouped by subject) before claiming a share of cycles. Needs nothing new (the full set of hypnograms is a few MB from PhysioNet's open S3 mirror).
- **Expected finding:** the measured spread of cycle lengths (median, quartiles, share within 80–100 min, first against later cycles, by age band), with the script, and what that does to a cycle-based wake-up calculator, ours included.
- **What is new:** "about 90 minutes" is the answer everyone repeats; the measured answer is a spread so wide that most cycles fall outside 80–100 min (in the pilot), with the script, and a test of what that does to a cycle-based wake-up calculator (ours included).
- **Sources:** https://physionet.org/content/sleep-edfx/1.0.0/ (Sleep-EDF Expanded, to open), https://en.wikipedia.org/wiki/Sleep_cycle (to open), https://en.wikipedia.org/wiki/Polysomnography (to open), https://www.ncbi.nlm.nih.gov/pmc/ (published sleep-cycle studies, to open), https://aasm.org/clinical-resources/scoring-manual/ (the AASM scoring rules that replaced R&K, to open).
- **Internal links:** /tools/health/sleep-calculator/, /tools/health/wake-up-time-calculator/ (a sibling tool; not named in the research file, check its assumptions in the post).
- **Bar:** cares ✓ · evergreen ✓ (the dataset is fixed and sleep physiology doesn't change; one dated method line) · own research ✓ (153 recorded nights, about 78 people, to measure; a 20-night pilot ran) · new ✓ (the spread, not the repeated 90). Risk (test 3): it rests on one public dataset scored with the older R&K rules (the telemetry nights must never be pooled into the headline: a drug changes sleep structure) and on our cycle definition; the post must state the definition, rerun with a second merge gap (for example 30 min) and say how much the numbers move. Health copy: describe what the data shows, no advice; the fact-check must cover any claim about grogginess or sleep inertia. If the post's result faults our calculator, the post says so plainly (a fix to the tool is a separate task).
- **Status:** published 2026-12-30 (lane t-20261230-blog-post; goes live when its review merges) → `/articles/how-long-is-a-sleep-cycle` (153 Sleep-EDF cassette hypnograms, 78 people aged 25–101, Feinberg–Floyd rules (15-min REM merge, 15 min NREM before each REM period, 5-min later REM periods): 573 cycles (onset counted from sleep that began before a logged lights-off on 7 nights, review fix), median 100.5 min, IQR 82–125, 27% within 80–100 (26.4% and 26.1% under two other rule sets); within-night range median 64.5 min; night-to-night shift of a person's median 12.8 min; our 90-min calculator's wake times hit each stage at the rate of the same times shifted up to 45 min, and its 6-cycle "ideal" time fell after the night's main sleep had ended in 133 of 153 nights)

### 65. What is the most common birthday? 21 years of US births · `later`
- **Keyword:** `what is the most common birthday` (Content studio band high, score 100, Google, Bing and YouTube; 79 ideas, 20 high, the second widest cluster of the round: "… and why" 100, "… date" 100, "… month" 99, "… in the world" 99; country forms such as "… in australia" 94, "… uk"). Evidence: `company/research/blog-topics-2026-12c.md`, candidate S.
- **Lasting question:** is "the most common birthday" even a stable answer, and what do real births do to the birthday paradox?
- **Demand:** the band above. Wikipedia "Birthday" 13,157 a month (Content studio, on topic as a broader article); "Birthday problem" 29,329 (Wikimedia API). GoatCounter: no non-crawler view of the date tools, so it gives no demand evidence.
- **Search intent:** a date, then why.
- **Experiment:** US births by calendar date, 1994–2003 (CDC NCHS) and 2000–2014 (SSA), US government data in the public domain (for 2000–2003, where both cover the year, use one source for the counts, say which, and report the two sources' gap as a check; never add them together); a public CSV copy (CC BY 4.0) was reachable from the VPS. Rank every date of each year (365, or 366 in leap years; 29 Feb handled on its own), then measure (1) how stable the ranking is year to year (rank correlation, and how often the top date of one year stays in the top 10 the next), (2) the weekday effect (births on Saturdays and Sundays against weekdays, from scheduled inductions and caesareans) against the date effect, (3) holiday dips (25 Dec, 1 Jan, 4 Jul), and (4) the birthday paradox with the real distribution: the exact chance two of 23 people share a birthday, and the group size for 50%, against the uniform 50.7%. For the UK cluster, add England and Wales from the national statistics office's published births-by-date table (Open Government Licence) as a second country.
- **Expected finding:** how much the top dates move between years, how much more the weekday moves the count than the date, the holiday dips, and the birthday paradox computed on real births rather than a uniform year.
- **What is new:** whether "the most common birthday" is even a stable answer (how much the top dates move between years), that the weekday someone was born on moves the count more than the date, and the birthday paradox computed on real births, not on a uniform year.
- **Sources:** https://www.cdc.gov/nchs/data_access/vitalstatsonline.htm (CDC NCHS births, to open), https://www.ssa.gov/ (SSA births by date, to open), https://www.ons.gov.uk/ (England and Wales births by date, to open), https://en.wikipedia.org/wiki/Birthday_problem (to open).
- **Internal links:** /tools/math/age-calculator/, /tools/math/days-until/, /tools/math/date-calc/.
- **Bar:** cares ✓ · evergreen ✓ (historical birth data doesn't change; a later year can be added as one row) · own research ✓ (21 years of births ranked and tested) · new ✓ (stability, weekday and real-distribution paradox). Risk (test 4): lists of the most common dates exist; the post must lead with the stability, weekday and real-paradox findings, not the ranking. US and UK only: say so, and don't answer "in the world" beyond what the data covers.
- **Status:** todo

### 66. How many emojis are there? We counted each way · `later`
- **Keyword:** `how many emojis are there` (Content studio band high, score 100, Google, Bing and YouTube; 31 ideas, 8 high, 15 of which name a phone maker, an app or a game and are left out of the evidence file; also "… in total", "… in the world", "… currently", "how many face emojis are there"; year forms "… 2026" 99 and "… 2025" 98 show people want the current count). Evidence: `company/research/blog-topics-2026-12c.md`, candidate T.
- **Lasting question:** how many emojis are there, and why does the answer change with what you count?
- **Demand:** the band above. Wikipedia "Emoji" 36,680 a month (Wikimedia API; Content studio matched the same article), "Unicode" 47,076 (Wikimedia API). GoatCounter: `/tools/text/emoji-picker/` 3 non-crawler views and 3 uses in 23 Oct–4 Nov, and `/tools/text/remove-emojis/` 1, the only tool pages of that round with any (counted from `stats.log` lines and too small to rank on, so it gives no demand evidence; `research.md` must not quote it under test 1).
- **Search intent:** a number, then which number.
- **Experiment:** count from Unicode's own data file (`emoji-test.txt`, Unicode licence) by every definition people mean: fully-qualified sequences, distinct emoji without skin-tone variants, single code points, ZWJ sequences, flags, and how many each version added. Pilot run (Emoji 18.0, file dated 2026-04-30): 3,963 fully-qualified; 2,040 of them carry a skin-tone modifier, so 1,923 without tone variants; 1,193 are a single code point (1,400 counting a base character plus the emoji presentation selector VS16 as one) and 1,614 are ZWJ sequences; versions added 112 (14.0), 31 (15.0), 118 (15.1), 8 (16.0), 163 (17.0) and 19 (18.0). Then measure what a reader actually sees: render every sequence in headless Chromium with the current Noto Color Emoji and with its releases from 1, 2 and 3 years earlier (open font, OFL), and count how many draw as one glyph, split into pieces or show as a blank box. Needs the older font releases (a download) and a glyph check (HarfBuzz's `hb-shape`, or Chromium's text measurement); nothing to install for the counts.
- **Expected finding:** the count split by definition (the "3,963" figure is about half skin-tone variants), a table dated by Unicode version, and how many recent emoji a device with a two- or three-year-old emoji font can't show.
- **What is new:** the count split by definition and, from our render test, how many recent emoji a device with a two- or three-year-old emoji font can't show; reference pages give one number per version.
- **Sources:** https://unicode.org/Public/emoji/latest/emoji-test.txt (to open), https://github.com/googlefonts/noto-emoji (to open), https://en.wikipedia.org/wiki/Emoji (to open), https://www.unicode.org/reports/tr51/ (to open), https://fonts.google.com/noto/specimen/Noto+Color+Emoji (to open).
- **Internal links:** /tools/text/emoji-picker/, /tools/text/remove-emojis/, /tools/text/unicode-inspector/, /tools/text/character-counter/.
- **Bar:** cares ✓ · evergreen ✓ (the counting question lasts; the numbers go in one table dated by Unicode version, updated each September with the new release) · own research ✓ (our own counts and render test) · new ✓ (the definition split and the render test). Risk (test 4): if the post stops at the totals, which reference pages list, it fails; the new parts are the definition split and the render test. Never name a phone maker or app in the post (the keywords that do stay out of `research.md`'s quotes too, or are quoted as "a phone maker").
- **Status:** todo

**Measured and dropped as targets** (no autosuggest trace): `micro saas costs`, `schema markup for saas`, `vat on saas eu`, `dmarc for cold email`, `european accessibility act saas`, `how much does it cost to build a saas`, `how to validate a saas idea`. Fold them into the topics above as H2s, not titles.

## Plan check (2026-10-31, lane `t-20261031-blog-topics-research`)

**Unwritten before this lane:** 20 topics marked `todo` (12–27 and 29–32), none `writing`. **Added:** 15 (33–47), so 35 are open.

**Demand:** we reran the 27 keywords the open older topics target (the second table in Appendix C). The 3 other phrases on those lines (`vat on saas eu`, `transcribe audio offline`, `mcp server for saas`) are marked there as not worth targeting, so we skipped them. All 27 kept their 2026-10-29 level. Only two HN counts moved (`mcp server` 5,505 → 5,518, `whisper transcription` 26 → 25), so no entry falls on demand. Two days is too short to show a trend; rerun in a month. None of this is search volume: autosuggest, HN and Wikipedia are proxies, and this plan holds no volume figures, measured or estimated, until Bing or Search Console exist.

**Older entries whose evidence no longer held (changed in the topics above; topic 32 needed no edit beyond its note):**
| Topic | What changed | Source |
|---|---|---|
| 25 FAQ schema | The angle was wrong: FAQ rich results ended on 7 May 2026, so nothing is left to test in Search. Rewritten. | https://developers.google.com/search/docs/appearance/structured-data/faqpage |
| 20 churn | Linked a hidden tool, `/tools/business/churn-rate-calculator/`. Replaced. | `buffermint-tools/src/hidden.json` |
| 17 e-invoicing | France's 1 Sep 2026 start has passed; it needs a post-launch source. Poland's dates added. | (found) https://vatit.com/?p=90235 |
| 14 Core Web Vitals | Its Lighthouse scores predate the Vue removal they sit beside. | `STATUS.md` |
| 26 PDF accessibility | Dates made exact. | (found) https://www.reedsmith.com/articles/doj-extends-digital-accessibility-compliance-dates-under-title-ii-of-the-ada/ |
| 29 upload limits | Traffic updated. Any Discord limit must be read fresh: it moved to 20 MB on 13 Aug 2026. | topic 39 |
| 32 price increases | Still level 2; the Bing check it waits on is still not possible. | Appendix C method |

**Still unchecked, left for the writing lane:** topic 16's 0.3% spam-rate figure (search again found it only on vendor sites; open Google's page). *(Checked 2026-11-15 by lane t-20261115-blog-post: it is in Google's own sender guidelines and FAQ, support.google.com/a/answer/81126 and /14229414.)*

**Measured, not chosen:** `soc 2 for startups` (level 4; we'd have no data of our own, only vendor ranges), and `invoice generator`, `json formatter`, `merge pdf`, `password generator` and other level 3–4 tool terms where a post can't beat the tool page. In topics 35, 37 and 39, `uuid generator`, `qr code generator` and `compress video` are the same kind: context, not the post's `keyword:`, which is always the first one listed.

## The 2026 posts against the new bar (2026-12-01)

Scored on the four tests (cares · evergreen · own research · new). Nothing is removed in this replan; the proposals wait for the owner or a later task.

| Topic → post | Passes? | Why | Proposal |
|---|---|---|---|
| 1 compress-pdf-to-100kb | yes | own Ghostscript sweep; lasting upload-limit question | leave |
| 2 are-online-pdf-converters-safe | yes | own network test of 6 sites | leave; rerun the test yearly (one dated table) |
| 3 eu-ai-act-small-saas-llm-api | no (evergreen, research) | an EU rule with dates; our part is reading the final text | leave; no refresh until the 2027 dates pass |
| 4 european-accessibility-act-small-saas | partly | an EU rule, but with our own axe fix log and a decision tree | leave |
| 5 merchant-of-record-fees | partly (evergreen) | own calculation, but a price list that dates in months | rewrite later around the fee formula, with prices in one dated table |
| 6 ai-feature-cost-per-user | yes | measured token counts; prices are one section | leave; reprice twice a year |
| 7 ai-overviews-zero-click-studies | no (research) | mostly other people's studies plus one week of our stats | rewrite once Search Console gives our own click data |
| 8 vibe-coded-app-security-scans | yes | our own Postgres reproduction of the RLS hole | leave |
| 9 credit-based-pricing-12-tools | partly (evergreen) | a gathered data set, but plans change in months | leave; fold into topic 58's data set when that is written |
| 10 remove-background-browser-models | yes | own benchmark | leave |
| 11 heic-to-jpg-what-you-lose | yes | own quality sweep | leave |
| 13 webp-avif-real-site-lcp | yes | own measurements | leave |
| 14 core-web-vitals-small-site | yes | own Lighthouse runs over 7 builds | leave |
| 15 cookieless-analytics-small-saas | yes | own server footprint; consent rules are one section | leave |
| 16 gmail-bulk-sender-requirements | partly (cares as framed) | a rule explainer, but our DNS survey of 163 domains is real research | rewrite to lead with the survey finding (36% of mail domains without DMARC), rules as one section |
| 17 eu-e-invoicing-2026-small-saas | no (cares, evergreen) | a dated rule that touches few readers; the Peppol counts are ours | merge into 18 as one "EU tax for a non-EU SaaS" post, with a 301 |
| 18 eu-vat-digital-services-saas | partly (cares) | weak demand; OSS is stable; VIES checks and the calculation are ours | leave; target of the 17 merge |
| 19 gst-export-of-services-saas-india | no (evergreen: one-country rule) | the rule is stable since 2017; the worked example is ours | leave; no refresh priority |
| 28 how-to-leverage-ai-and-build-an-app-without-coding | partly (evergreen) | worked credit maths, but plans date in months | leave; refresh the plan table yearly |
| 20 saas-churn-rate-formulas (released by the owner 2026-12-04, dated 2026-11-28, merges after its review) | yes | one sample month through each documented formula: 5.00% to 8.26% | the sample month is `editorial/saas-churn-rate-formulas/churn-math.py`, linked from the post for readers to rerun |

## Old posts (21, all dated 2021)

None of the old posts has a `## Sources` section or an external citation, except `how-ai-and-machine-learning…` (3 links) and `how-to-get-successful-startup-ideas` (1). Three images have no alt text (in `how-to-achieve-a-product-market-fit…`, `10-predictions…` and `how-to-get-successful-startup-ideas`). The refresh lane:
- adds `updated:` and `keyword:`, and keeps `date:` and the slug;
- brings each refreshed post to the quality bar (the test applies as soon as `updated:` is set);
- fixes the alt text.

**Merging** = move the useful paragraphs into the target post, then add a 301 from the old URL. Pages reads redirects only from `buffermint-pages/static/_redirects` (another repo: the refresh lane's task must own that file, or hand the lines to the coordinator). Remove the merged post's file in the same release, so the sitemap drops it.

| Post (slug) | Words | Decision | Why / keyword overlap |
|---|---|---|---|
| launch-your-micro-saas-product | 2,074 | **Keep, refresh** (target `how to start a micro saas`, level 2) | The micro-SaaS pillar. It absorbs `micro-saas-is-the-future`. Update with 2026 evidence: what earns now (one trade, one country, a local rule) with third-party examples and their verified revenue from public sources. |
| micro-saas-is-the-future | 407 | **Merge** → launch-your-micro-saas-product | Thin opinion piece; same keyword. |
| 10-micro-saas-ideas-in-2021-copy (now micro-saas-ideas, 301, D4 2026-11-03) | 1,159 | **Leave** the text; the slug moved per PLAN 11 | 2021 ideas; the slug is settled (D4). Next: refresh as dated ideas with evidence, or merge into the pillar. |
| when-is-the-right-time-to-launch-an-mvp | 952 | **Keep, refresh** (target `mvp development`, level 2; HN 57) | The MVP post. It absorbs the two below. |
| 5-reasons-why-building-your-mvp-is-a-challenge | 594 | **Merge** → when-is-the-right-time-to-launch-an-mvp | Thin, same topic. |
| why-speed-to-market-matters-for-your-saas-product-launch | 867 | **Merge** → when-is-the-right-time-to-launch-an-mvp | Same argument ("launch early"); 3 views in the counted week, so keep the URL alive with a 301. |
| launching-a-saas-product-as-a-non-technical-founder | 2,173 | **Keep, refresh** | Largest post. 2026 rewrite: AI builders + security baseline (topics 8, 28) and hiring help. It absorbs the three below. |
| the-ultimate-guide-to-launching-your-startup-from-idea-to-reality | 1,045 | **Merge** → launching-a-saas-product-as-a-non-technical-founder | Generic "ultimate guide"; overlaps entirely. |
| things-to-know-before-launching-your-first-tech-startup | 906 | **Merge** → launching-a-saas-product-as-a-non-technical-founder | Generic; same reader and question. |
| how-to-be-an-excellent-client-and-help-your-technical-partners-do-their-best-work | 701 | **Merge** → launching-a-saas-product-as-a-non-technical-founder (its "working with a freelancer or agency" part) | Title over 65 chars; the content fits the hiring section. |
| how-to-leverage-ai-and-build-an-app-without-coding | 1,142 | **Keep, refresh** as topic 28 | Same keyword (`build an app without coding`, level 4). Keep the URL. |
| how-ai-and-machine-learning-is-changing-the-saas-space | 1,399 | **Merge** → topic 6's post once it's published | 2021 predictions; topic 6 answers the live question (cost per user). Keep until topic 6 ships, then 301. |
| 10-predictions-for-the-saas-marketplace-future-trends | 1,753 | **Keep, refresh** as a scorecard | A new angle on an old post: grade each 2021 prediction against 2026 evidence (right / wrong / too early), with sources. 3 views in the counted week. |
| ultimate-guide-to-get-the-most-out-of-your-idea-validation-process | 1,581 | **Keep, refresh** (target `idea validation`, level 2; HN 68) | The idea-validation pillar (category page). Add what desk research can't prove and what a cheap market test can, with public third-party examples. |
| 6-amazing-startup-stories-of-successful-idea-validation | 1,430 | **Keep, refresh** | Popular format; it has no sources now. Verify each story (Dropbox video, Airbnb, …) against primary or reputable sources, and correct what's wrong. |
| how-to-get-successful-startup-ideas | 1,193 | **Keep, refresh** | Startup-ideas category anchor (3 views in the counted week). It absorbs `the-4-types-of-products`. |
| the-4-types-of-products-which-type-should-you-build | 378 | **Merge** → how-to-get-successful-startup-ideas | Thin (378 words). |
| how-to-achieve-a-product-market-fit-with-your-product | 1,358 | **Keep, refresh** (target `product market fit`, level 4; HN 999) | The strongest keyword among the old posts. It absorbs the pivot post. |
| your-strategy-is-a-voyage | 559 | **Merge** → how-to-achieve-a-product-market-fit-with-your-product | Pivoting = a section of the PMF post. |
| how-to-use-lean-methodology-to-innovate-faster | 1,504 | **Leave** | Off-niche (corporate lean); no keyword overlap with the plan. Revisit if Search Console shows impressions. |
| what-is-the-difference-between-saas-and-cloud-computing | 1,343 | **Leave** for now, light refresh later (target `saas vs cloud computing`, level 4) | An informational query that AI Overviews answer (topic 7). Low value for our readers; refresh only after the rest. |

Result: 21 posts → 12 kept (9 refreshed, 3 left as they are) and 9 merged with 301s.

**Carried out 2026-10-29 (lane `t-20261029-blog-refresh-old-posts`, not merged or deployed yet).** Each refreshed post keeps its slug and `date:`, has `updated: 2026-10-29`, a `keyword:`, a category where one fits, and passes `tests/posts.test.mjs`. Discovery-call and agency pitches were dropped from the refreshed text. Merged posts are deleted (so the sitemap and feed drop them) and 301 to their target from `buffermint-pages/static/_redirects` (with and without a trailing slash; Pages applies redirects even where a file exists). Tests: `tests/redirects.test.mjs` here (merged posts gone from build, sitemap and feed; targets built; the pages rules present; no `/articles/` link in the built site that is neither a post nor redirected; refreshed and new posts link straight to the target) and `buffermint-pages/test/redirects.test.mjs` (format, the expected 301s, carried into `dist/_redirects` by publish.sh). `tests/e2e/refreshed-posts.e2e.mjs` checks every refreshed post at 1280 and 390 px. **Merge the pages lane first**: on landing main the redirect test reads pages `origin/main`, so verify (and autopublish) wait for the 301s; otherwise the merged URLs would 404.

| Post | Done | New angle |
|---|---|---|
| launch-your-micro-saas-product | Refreshed, absorbed micro-saas-is-the-future | Storemapper, Plausible and Bannerbear numbers from their own pages; ChartMogul 2025 odds; customers needed for $5k MRR at $9/$29/$99; Acquire.com multiples |
| when-is-the-right-time-to-launch-an-mvp | Refreshed, absorbed the two MVP posts | What Ries, Seibel (YC), Hoffman and Superhuman actually said, where they disagree, a five-question launch test, CB Insights 2026 |
| launching-a-saas-product-as-a-non-technical-founder | Refreshed, absorbed the three launch posts (now `featured`) | AI builder vs freelancer vs partner with October 2026 prices, BLS pay, the security baseline (Escape, The Register, OWASP), the "good client" section |
| how-to-leverage-ai-and-build-an-app-without-coding | Refreshed as topic 28 | See topic 28 |
| how-ai-and-machine-learning-is-changing-the-saas-space | Merged → ai-feature-cost-per-user | Nothing worth moving (unsourced 2021 quotes); links from two new posts repointed |
| 10-predictions-for-the-saas-marketplace-future-trends | Refreshed as a scorecard | 2 right, 2 partly right, 1 past, 5 ungradeable; Census 2026 AI use, Postman 2025, GitHub usage billing; how to write a gradeable prediction |
| ultimate-guide-to-get-the-most-out-of-your-idea-validation-process | Refreshed | Ladder of evidence; our 29 Oct autosuggest/HN measurements and what they can't show; Buffer's two-page test; small-sample intervals |
| 6-amazing-startup-stories-of-successful-idea-validation | Refreshed as a fact-check | Each story checked against first-hand sources; corrected Dropbox (never sold to Microsoft), WhatsApp (no sourced video; 450M users), Instagram (27M), Airbnb, Dollar Shave Club (12,000 orders); unsourced parts removed |
| how-to-get-successful-startup-ideas | Refreshed, absorbed the-4-types-of-products | Graham's 2012 essay credited; the four types; dated rules (Gmail sender rules, ViDA, EAA, AI Act) as an idea source; a five-question filter |
| how-to-achieve-a-product-market-fit-with-your-product | Refreshed, absorbed your-strategy-is-a-voyage | Four tests (Ellis survey, Rachleff, retention, payment) and where they disagree; margin of error of the 40% test at 20–250 answers; pivot rules with Slack |
| 10-micro-saas-ideas-in-2021-copy, how-to-use-lean-methodology-to-innovate-faster, what-is-the-difference-between-saas-and-cloud-computing | Left unchanged | As decided (PLAN 11 for the `-copy` post) |

## SEO audit (2026-10-29: the built site and the live headers)

**Fixed in this lane** (lane `lane/t-20261029-blog-research-seo`; tests `tests/seo.test.mjs`, `tests/posts.test.mjs`):
- `updated:` front matter (`updatedAt` helper in config.php) now shows "Updated on …" on the post, and drives the BlogPosting `dateModified`, `article:modified_time`, the Atom feed's `<updated>` and the sitemap `lastmod`. An `updated:` earlier than `date:` is ignored, and a non-date fails the build.
- Open Graph `article:published_time` and `article:modified_time` are on every post. (`article:author` wants a profile URL and `twitter:image:alt` a real image description; both are left out until posts have an author page and cover alt text.)
- BlogPosting gets `keywords` from `keyword:`, and drops null fields.
- The hero image alt falls back to the post title instead of "Hero Image".

**Already in place (checked):**
- Unique `<title>` (the brand is appended only when it fits in 65), `meta description` from `seo_description`, and a canonical URL (no trailing slash, matching the sitemap).
- `og:type` is article on posts; OG/Twitter image is absolute.
- JSON-LD: Organization, WebSite on home, BlogPosting + BreadcrumbList on posts.
- Atom feed; sitemap with post `lastmod`; WebP `<picture>` and `width`/`height` on uploads; heading levels renumbered in posts; axe-core 0 violations (2026-10-25).

**Still open (for the refresh lane or the owner):**
1. **Old-post content** (measured 2026-10-29):
   - three images without alt text (above);
   - 10 posts have **no internal links**, and no post links to /tools;
   - 5 `seo_description`s are out of range: 4 are under 70 characters (`10-micro-saas-ideas…` 63, `how-to-get-successful-startup-ideas` 62, `launch-your-micro-saas-product` 63, `things-to-know…` 62) and 1 is over 160 (`micro-saas-is-the-future` 166);
   - 4 titles are over 65 characters (`launching-a-saas-product…` 73, `how-to-be-an-excellent-client…` 72, `ultimate-guide-to-get-the-most…` 68, `the-ultimate-guide-to-launching…` 66).

   The refresh lane fixes them as it refreshes, and the test enforces it once `updated:` is set.
2. **Redirects for merges:** done in `buffermint-pages/static/_redirects` (refresh lane, 2026-10-29; deploy with this repo).
3. **Category pages** (`/idea-validation`, `/startup-ideas`) have no lastmod and thin intros. Only 6 posts carried a category; the refresh lane added `idea_validation` to the MVP and PMF posts and `startup_ideas` to the micro-SaaS guide. Assign the rest during later refreshes, or add a "SaaS operations" category for the new topics (config.php `categories`).
4. **`/our-pricing`** was empty and in the sitemap: deleted with a 301 to the home page (owner decision D4, 2026-11-03).
5. **Search Console / Bing verification** (owner; brand.json `verification`): without them there's no query data, and Bing's keyword API stays closed.
6. **Author entity:** posts name "Rishabh Pandey" with no author page or `sameAs`. An author page with a short bio would support E-E-A-T. Needs the owner's OK on public bio copy.
7. **Feed:** a refreshed post keeps its place (sorted by `date`). That's fine; readers see the `<updated>`.
8. **Page speed:** the Lighthouse mobile median is 67–76 (STATUS, 2026-10-25), and LCP is still 5–7 s on mobile because of the jarallax cover. Lazy-loading or a smaller first cover is the next step (topic 14 can report it).

## Appendix A: demand evidence (2026-10-29)

The evidence CLI's `assess --evidence` (keyless: Google/Bing/YouTube autosuggest, HN Algolia, Wikimedia pageviews). The engine column shows `d<n>` = the phrase is suggested after its first n words (– = not suggested from any shorter prefix), then the number of completions that extend it. Rerun: build an idea file with `evidence.suggest/wikipedia/hn` = the keywords and run `node planner.mjs assess --idea <file> --json --evidence`.

| keyword | autosuggest level (1–5) | per engine: depth/completions | HN mentions, 24 mo | Wikipedia article, avg views per month, last 3 full months |
|---|---|---|---|---|
| heic to jpg | 5 | google d1/9; bing d1/24; youtube d1/9 | 11 | — |
| pdf to word | 5 | google d1/9; bing d1/21; youtube d1/9 | 6 | PDF: 53,144/mo |
| are online pdf converters safe | 4 | google d3/0; bing d3/0; youtube –/0 | 0 | — |
| build an app without coding | 4 | google –/4; bing d3/5; youtube d4/3 | 0 | Vibe coding: 42,898/mo |
| churn rate | 4 | google d1/9; bing d1/9; youtube –/9 | 81 | Churn rate: 1,728/mo |
| compress pdf to 100kb | 4 | google d3/9; bing d3/12; youtube d3/2 | 0 | — |
| convert images to webp | 4 | google d2/9; bing d2/6; youtube –/2 | 3 | WebP: 10,119/mo |
| cookieless analytics | 4 | google d1/9; bing d1/2; youtube –/0 | 7 | — |
| core web vitals | 4 | google d2/9; bing d2/11; youtube d2/9 | 68 | Web performance: 1,486/mo |
| dummy file generator | 4 | google d2/9; bing d2/5; youtube –/0 | 0 | — |
| e invoicing france | 4 | google d2/9; bing d2/10; youtube –/2 | 0 | Electronic invoicing: 689/mo |
| eu ai act | 4 | google d2/9; bing d2/24; youtube d2/9 | 349 | Artificial Intelligence Act: 10,986/mo |
| european accessibility act | 4 | google d2/9; bing d2/14; youtube d2/1 | 20 | European Accessibility Act: 1,080/mo |
| exif viewer | 4 | google d1/9; bing d1/12; youtube –/2 | 4 | Exif: 7,697/mo |
| gmail bulk sender requirements | 4 | google d3/0; bing d3/0; youtube –/0 | 0 | — |
| gst on export of services | 4 | google d3/8; bing d3/4; youtube d3/3 | 0 | Goods and Services Tax (India): 16,572/mo |
| image compressor | 4 | google d1/9; bing d1/16; youtube –/9 | 47 | — |
| llm cost calculator | 4 | google d2/8; bing d2/2; youtube –/0 | 3 | — |
| lovable vs bolt | 4 | google –/9; bing d2/5; youtube d1/7 | 1 | — |
| ltv calculator | 4 | google d1/9; bing d1/12; youtube –/1 | 0 | — |
| mcp server | 4 | google d1/9; bing d1/24; youtube –/10 | 5505 | Model Context Protocol: 38,585/mo |
| merchant of record | 4 | google d2/9; bing d2/10; youtube –/7 | 84 | — |
| paddle vs stripe | 4 | google d2/7; bing d2/0; youtube d2/0 | 0 | — |
| pdf compressor | 4 | google d1/9; bing d1/21; youtube –/9 | 2 | — |
| plausible analytics | 4 | google d1/9; bing d1/8; youtube –/3 | 44 | Plausible Analytics: 392/mo |
| privacy policy generator | 4 | google d2/9; bing d2/13; youtube d2/9 | 3 | — |
| product market fit | 4 | google d2/9; bing d2/11; youtube d2/9 | 999 | — |
| programmatic seo | 4 | google –/9; bing d1/10; youtube d1/9 | 46 | — |
| remove background from image | 4 | google d1/9; bing d1/13; youtube d3/9 | 1 | — |
| remove exif data | 4 | google d2/9; bing d2/9; youtube –/2 | 4 | Exif: 7,697/mo |
| saas vs cloud computing | 4 | google d3/1; bing d3/1; youtube –/0 | 0 | History of cloud computing: 1,264/mo |
| startup runway calculator | 4 | google d2/0; bing d2/0; youtube –/0 | 0 | — |
| supabase row level security | 4 | google d2/9; bing d2/2; youtube d2/0 | 8 | — |
| background remover | 3 | google –/9; bing d1/24; youtube –/9 | 63 | — |
| e invoicing belgium | 3 | google –/9; bing –/7; youtube d2/0 | 0 | — |
| eu ai act small business | 3 | google d4/0; bing –/0; youtube –/0 | 0 | — |
| eu vat digital services | 3 | google d3/0; bing –/1; youtube –/0 | 0 | — |
| faq schema | 3 | google –/9; bing d1/10; youtube –/9 | 2 | Schema.org: 1,654/mo |
| get cited by chatgpt | 3 | google d2/2; bing –/2; youtube –/1 | 2 | — |
| goatcounter vs plausible | 3 | google d2/0; bing –/0; youtube –/0 | 0 | — |
| llm api pricing | 3 | google d2/6; bing –/9; youtube –/0 | 7 | — |
| token counter | 3 | google –/9; bing d1/9; youtube –/9 | 37 | — |
| whisper transcription | 3 | google –/9; bing d1/12; youtube –/9 | 26 | Whisper (speech recognition system): 3,599/mo |
| ai overviews | 2 | google –/9; bing –/14; youtube –/3 | 501 | AI Overviews: 9,129/mo |
| cookie banner analytics | 2 | google –/2; bing –/1; youtube –/0 | 0 | — |
| credit based pricing | 2 | google –/9; bing –/4; youtube –/0 | 18 | Pricing: 3,332/mo |
| dmarc | 2 | google –/9; bing –/24; youtube –/2 | 690 | DMARC: 16,517/mo |
| how much does it cost to build a saas | 2 | google –/3; bing –/0; youtube –/0 | 0 | — |
| how to price a saas | 2 | google –/2; bing –/1; youtube –/1 | 0 | — |
| how to start a micro saas | 2 | google –/1; bing –/0; youtube –/1 | 0 | — |
| how to validate a saas idea | 2 | google –/0; bing –/0; youtube –/0 | 1 | — |
| idea validation | 2 | google –/9; bing –/11; youtube –/8 | 68 | — |
| lemon squeezy alternative | 2 | google –/3; bing –/1; youtube –/0 | 0 | — |
| make pdf accessible | 2 | google –/8; bing –/7; youtube –/1 | 0 | PDF/UA: 1,047/mo |
| mcp server for saas | 2 | google –/0; bing –/0; youtube –/0 | 0 | — |
| mrr calculator | 2 | google –/0; bing –/3; youtube –/1 | 2 | — |
| mvp development | 2 | google –/6; bing –/13; youtube –/3 | 57 | — |
| oss vat | 2 | google –/9; bing –/11; youtube –/1 | 0 | — |
| peppol | 2 | google –/9; bing –/23; youtube –/8 | 50 | PEPPOL: 1,135/mo |
| saas directories | 2 | google –/8; bing –/0; youtube –/0 | 22 | — |
| saas price increase | 2 | google –/8; bing –/3; youtube –/0 | 0 | — |
| saas pricing | 2 | google –/9; bing –/12; youtube –/5 | 48 | — |
| transcribe audio offline | 2 | google –/3; bing –/4; youtube –/0 | 0 | — |
| vibe coding security | 2 | google –/9; bing –/4; youtube –/1 | 13 | Vibe coding: 42,898/mo |
| zero click searches | 2 | google –/9; bing –/2; youtube –/0 | 9 | Zero-click result: 1,289/mo |
| dmarc for cold email | 1 | google –/0; bing –/0; youtube –/0 | 0 | — |
| european accessibility act saas | 1 | google –/0; bing –/0; youtube –/0 | 0 | — |
| micro saas costs | 1 | google –/0; bing –/0; youtube –/0 | 0 | — |
| schema markup for saas | 1 | google –/0; bing –/0; youtube –/0 | 0 | — |
| vat on saas eu | 1 | google –/0; bing –/0; youtube –/0 | 0 | — |

## Appendix B: trend sources found 2026-10-29

Found in web search on 2026-10-29; the writing lane opens each before citing it, and prefers the primary source.
- **AI Act / Digital Omnibus:**
  - mondaq.com/eu-digital-omnibus-on-ai-enters-into-force/1825722;
  - winstontaylor.com/insights/ai-act-rules-on-high-risk-ai-delayed-as-ai-digital-omnibus-agreed;
  - jdsupra.com/legalnews/eu-ai-act-update-omnibus-talks-stall-1059072 (pre-adoption; an example of a now-outdated claim).
- **EAA enforcement:** levelaccess.com/blog/eaa-compliance-in-2026-how-enforcement-has-evolved-and-what-to-expect-next; allaccessible.org/blog/european-accessibility-act-one-year-on-2026-enforcement-update; ccpc.ie (microenterprise guidelines).
- **AI Overviews:**
  - ahrefs.com/blog/ai-overviews-reduce-clicks (read);
  - searchengineland.com/google-zero-click-searches-2026-study-479717;
  - medianama.com/2026/02/223-google-ai-overviews-click-through-rates-58-study.
- **AI referrals / citations:** searchengineland.com/chatgpt-ai-referral-traffic-sessions-data-481630; seranking.com/blog/chatgpt-referral-traffic-may-2026.
- **Pricing:** dev.to/heysash/credit-based-vs-classic-saas-pricing-what-the-github-and-anthropic-billing-shifts-reveal-3f86; getmonetizely.com (AI pricing models); pricingsaas.com/companies/stripe.
- **Payments:** paddle.com/pricing (read); flaviocopes.com/payment-provider-fees.md; dodopayments.com/blogs/cheapest-merchant-of-record (a competitor's blog: use only to cross-check).
- **Vibe-coding security:** symbioticsec.ai (1,072 apps); escape.tech (methodology); theregister.com/2026/02/27/lovable_app_vulnerabilities; thenextweb.com/news/lovable-vibe-coding-security-crisis-exposed.
- **Email:** redsift.com/guides/bulk-email-sender-requirements (points to the Google/Yahoo/Microsoft primary pages).
- **E-invoicing:** fonoa.com/resources/blog/peppol-adoption-europe-2026-mandates-vida; kbc.be (Belgian e-factuur news).
- **Spam update:** tripledart.com/google-algorithm-update-tracker/march-2026-spam-update; almcorp.com/blog/google-march-2026-spam-update.
- **ADA Title II:** federalregister.gov/documents/2026/04/20/2026-07663 (blocked to our fetcher; open in a browser); venable.com/insights/publications/2026/04/ada-title-ii-website-accessibility-regulations.
- **PDF upload leaks:** techradar.com/pro/security/two-top-pdf-tools-have-been-found-leaking-user-documents-and-data-online; bgr.com/tech/online-pdf-converters-leaked-thousands-of-user-uploaded-documents.
- **Not yet covered** (the scheduled lanes add these when they top up the list; the Show HN analysis became topic 47): Reddit r/SaaS and r/microsaas threads (Reddit's API needs commercial approval; read the pages in a browser and cite the thread URL), founder newsletters (Lenny's, Growth Unhinged, Indie Hackers posts).

## Appendix C: demand evidence (2026-10-31)

The same tool, scale and columns as Appendix A, run 2026-10-31 for topics 33–47 (fresh: `PLANNER_CACHE_DIR` pointed at a new, empty folder; Wikipedia is the average over the last 3 full months, shown only where the article matches). None of these is a search volume or an estimate of one: they show that people type the phrase, not how many.

Where each column comes from, so anyone can repeat it:
- Autosuggest: https://suggestqueries.google.com/complete/search (Google and, with `ds=yt`, YouTube) and https://api.bing.com/osjson.aspx, with `gl=us`, `hl=en`.
- HN mentions: https://hn.algolia.com/api, exact phrase, last 24 months.
- Wikipedia: https://wikimedia.org/api/rest_v1/ pageviews.

| keyword | autosuggest level (1–5) | per engine: depth/completions | HN mentions, 24 mo | Wikipedia article, avg views per month, last 3 full months |
|---|---|---|---|---|
| flesch reading ease | 5 | google d1/9; bing d1/11; youtube d1/1 | 1 | Flesch–Kincaid readability tests: 11,053/mo |
| pdf to word | 5 | google d1/9; bing d1/21; youtube d1/9 | 6 | — |
| supabase vs firebase | 5 | google d1/9; bing d1/7; youtube d1/7 | 1 | Firebase: 4,065/mo |
| uuid generator | 5 | google d1/9; bing d1/14; youtube d1/1 | 18 | — |
| ai detector | 4 | google d1/9; bing d1/24; youtube –/9 | 229 | Artificial intelligence content detection: 6,573/mo |
| are ai detectors accurate | 4 | google d2/9; bing d2/9; youtube d3/0 | 0 | — |
| cloudflare pages vs vercel | 4 | google d2/7; bing d3/1; youtube d2/0 | 0 | — |
| compress video | 4 | google d1/9; bing d1/20; youtube –/9 | 14 | — |
| compress video for discord | 4 | google d2/9; bing d2/5; youtube d3/0 | 0 | — |
| discord file size limit | 4 | google d2/9; bing d2/6; youtube d2/2 | 1 | — |
| do qr codes expire | 4 | google d2/6; bing d2/8; youtube d2/0 | 0 | — |
| dynamic qr code | 4 | google d2/9; bing d2/10; youtube d2/9 | 10 | — |
| free trial conversion rate | 4 | google d3/7; bing d3/1; youtube –/0 | 1 | — |
| freemium vs free trial | 4 | google d2/2; bing d2/0; youtube d2/0 | 1 | Freemium: 9,102/mo |
| how much does stripe charge | 4 | google d4/9; bing d4/9; youtube d4/0 | 0 | — |
| how to redact a pdf | 4 | google d3/9; bing d3/9; youtube d4/9 | 1 | — |
| passport photo size | 4 | google d2/9; bing d2/18; youtube –/9 | 0 | — |
| pdf to excel | 4 | google d2/9; bing d1/19; youtube –/9 | 10 | — |
| pdf to word without losing formatting | 4 | google d4/5; bing –/5; youtube d3/7 | 0 | — |
| product hunt launch | 4 | google d2/9; bing d2/3; youtube d2/3 | 63 | — |
| qr code generator | 4 | google d1/9; bing d1/24; youtube d2/9 | 114 | QR code: 235,202/mo |
| readability score | 4 | google d1/9; bing d1/9; youtube –/0 | 8 | — |
| redact pdf | 4 | google d1/9; bing d1/9; youtube –/9 | 3 | Redaction: 2,591/mo |
| resend vs postmark | 4 | google d2/7; bing d2/0; youtube d2/0 | 0 | — |
| stripe fee calculator | 4 | google d2/9; bing d2/8; youtube –/0 | 0 | — |
| stripe processing fees | 4 | google d2/9; bing d2/11; youtube d2/0 | 2 | — |
| supabase pricing | 4 | google d1/9; bing d1/13; youtube –/2 | 0 | — |
| uuid v7 | 4 | google d1/9; bing d1/10; youtube –/3 | 69 | Universally unique identifier: 31,225/mo |
| uuid vs ulid | 4 | google d2/6; bing d2/2; youtube d2/0 | 0 | — |
| vercel pricing | 4 | google d1/9; bing d1/13; youtube –/1 | 13 | Vercel: 21,830/mo |
| llms txt | 3 | google –/9; bing –/9; youtube d1/9 | 66 | — |
| passport photo maker | 3 | google –/9; bing d2/14; youtube –/9 | 3 | Passport: 14,180/mo |
| block ai crawlers | 2 | google –/8; bing –/1; youtube –/0 | 27 | — |
| gptbot | 2 | google –/9; bing –/7; youtube –/2 | 110 | Robots.txt: 12,172/mo |
| hacker news launch | 2 | google –/3; bing –/0; youtube –/0 | 2 | Hacker News: 5,900/mo |
| show hn | 2 | google –/4; bing –/9; youtube –/0 | n/a (every Show HN contains it) | — |
| stripe fees | 2 | google –/9; bing –/15; youtube –/3 | 27 | Stripe, Inc.: 36,541/mo |
| transactional email | 2 | google –/10; bing –/12; youtube –/6 | 98 | — |

Older keywords rerun on 2026-10-31 (open topics 12–32; compare with Appendix A):

| keyword | autosuggest level (1–5) | per engine: depth/completions | HN mentions, 24 mo |
|---|---|---|---|
| churn rate | 4 | google d1/9; bing d1/9; youtube –/9 | 81 |
| convert images to webp | 4 | google d2/9; bing d2/6; youtube –/2 | 3 |
| cookieless analytics | 4 | google d1/9; bing d1/2; youtube –/0 | 7 |
| core web vitals | 4 | google d2/9; bing d2/11; youtube d2/9 | 68 |
| dummy file generator | 4 | google d2/9; bing d2/5; youtube –/0 | 0 |
| e invoicing france | 4 | google d2/9; bing d2/10; youtube –/2 | 0 |
| exif viewer | 4 | google d1/9; bing d1/12; youtube –/2 | 4 |
| gmail bulk sender requirements | 4 | google d3/0; bing d3/0; youtube –/0 | 0 |
| gst on export of services | 4 | google d3/8; bing d3/4; youtube d3/3 | 0 |
| image compressor | 4 | google d1/9; bing d1/16; youtube –/9 | 47 |
| ltv calculator | 4 | google d1/9; bing d1/12; youtube –/1 | 0 |
| mcp server | 4 | google d1/9; bing d1/24; youtube –/10 | 5518 |
| plausible analytics | 4 | google d1/9; bing d1/8; youtube –/3 | 44 |
| privacy policy generator | 4 | google d2/9; bing d2/13; youtube d2/9 | 3 |
| programmatic seo | 4 | google –/9; bing d1/10; youtube d1/9 | 46 |
| remove exif data | 4 | google d2/9; bing d2/9; youtube –/2 | 4 |
| startup runway calculator | 4 | google d2/0; bing d2/0; youtube –/0 | 0 |
| e invoicing belgium | 3 | google –/9; bing –/7; youtube d2/0 | 0 |
| eu vat digital services | 3 | google d3/0; bing –/1; youtube –/0 | 0 |
| faq schema | 3 | google –/9; bing d1/10; youtube –/9 | 2 |
| get cited by chatgpt | 3 | google d2/2; bing –/2; youtube –/1 | 2 |
| whisper transcription | 3 | google –/9; bing d1/12; youtube –/9 | 25 |
| dmarc | 2 | google –/8; bing –/24; youtube –/2 | 690 |
| make pdf accessible | 2 | google –/8; bing –/7; youtube –/1 | 0 |
| oss vat | 2 | google –/9; bing –/11; youtube –/1 | 0 |
| peppol | 2 | google –/9; bing –/23; youtube –/8 | 50 |
| saas price increase | 2 | google –/8; bing –/3; youtube –/0 | 0 |

## Appendix D: demand evidence (2026-12-01)

Content studio's keyword research (`node ../bin/content-studio run keywords.ideas`, one run per candidate, 1 Dec 2026; the full objects stay outside this public repo). Band and score are Content studio's: how strongly Google and Bing suggest the phrase, high/medium/low, 0–100. Like the autosuggest levels in Appendix A and C, they show that people type a phrase, not how many. Wikipedia is Content studio's matched article, average views per month, shown only where the article matches. The rows for topics 61–63 are from the 11 Dec 2026 runs of `company/research/blog-topics-2026-12b.md` (fields in `blog-topics-2026-12b-evidence.json`), and the last three (topics 64–66) from the 29 Dec 2026 runs of `company/research/blog-topics-2026-12c.md` (fields in `blog-topics-2026-12c-evidence.json`; idea counts there are before keywords naming a brand were dropped): by then Content studio also asked YouTube, and figures marked "Wikimedia API" were looked up directly, Sep–Nov 2026 averages.

| keyword | band (score) | engines | ideas returned (high) | Wikipedia article, avg views per month |
|---|---|---|---|---|
| how many pages is 1000 words | high (100) | Google, Bing | 38 (10) | — (no matching article; "Words per minute" is about speaking speed) |
| how big is a 1 minute video | high (100) | Google, Bing | 5 (4) | — (matched a song) |
| best video format for small file size | high (100) | Google, Bing | 1 (1) | — |
| png vs jpg file size | high (100) | Google, Bing | 10 (3) | PNG: 17,180/mo |
| how many words is a 5 minute speech | high (100) | Google, Bing | 28 (8) | Words per minute: 4,101/mo |
| ocr accuracy | high (100) | Google, Bing | 35 (9) | — |
| how long to crack a password | high (65) | Google | 18 (5) | Password cracking: 2,995/mo |
| 128 vs 320 kbps | high (100) | Google, Bing | 18 (6) | — |
| how many photos in 1gb | high (100) | Google, Bing | 30 (10) | — |
| jpeg quality loss | medium (50) | Google | 8 (2) | Generation loss: 2,238/mo |
| how to find an available domain name | high (100) | Google, Bing | 11 (5) | Domain Name System: 33,052/mo (topic, not the question) |
| saas pricing page examples | high (100) | Google, Bing | 9 (3) | — |
| micro saas ideas | medium (50) | Google | 38 (10) | — |
| how to get first customers for saas | high (65) | Google | 2 (1) | — |
| how many time zones are there | high (100) | Google, Bing, YouTube | 65 (17) | Time zone: 70,357/mo (Tz database: 6,356/mo, Wikimedia API) |
| does csv remove leading zeros | high (100) | Google, Bing | 44 (13) | — (Content studio matched nothing on topic; Comma-separated values: 21,176/mo and Leading zero: 777/mo, Wikimedia API) |
| why is my excel file so large | high (100) | Google, Bing, YouTube | 21 (6) | — (matched the program's own article, off topic; Office Open XML: 6,211/mo, Wikimedia API) |
| why is my word document so large | high (100) | Google, Bing | 13 (4) | — (matched the program's own article, off topic) |
| how long is a sleep cycle | high (100) | Google, Bing, YouTube | 37 (11) | Sleep cycle: 2,898/mo (Content studio, broader article; Rapid eye movement sleep: 12,499/mo, Polysomnography: 2,517/mo, Wikimedia API) |
| what is the most common birthday | high (100) | Google, Bing, YouTube | 79 (20) | Birthday: 13,157/mo (Content studio, broader article; Birthday problem: 29,329/mo, Wikimedia API) |
| how many emojis are there | high (100) | Google, Bing, YouTube | 31 (8), 15 naming a brand left out | Emoji: 36,680/mo (Unicode: 47,076/mo, Wikimedia API) |

Seeds that returned nothing, or only other things (not used as targets): `does saving a jpeg reduce quality`, `how long to get first customer saas` and `saas annual discount` (no keywords); `how long should a free trial be` (only other products' trial lengths; folded into topic 58); `best jpeg quality setting` (1 idea); `how long does it take to transcribe 1 hour of audio` (medium, 1 idea; topic 30 keeps its own keyword).
