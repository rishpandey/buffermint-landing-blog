# Fact-check: saas-churn-rate-formulas

Review lane t-20261130-blog-post-review, 2026-12-04. This is a fresh session that didn't write the post. I read content-factcheck.json first: its 21 blockers are our own figures and the churn-math.py GitHub link (404 until the merge; the file is on the branch), and its 1 warning reads the invented $19/$49 prices as Stripe's. Each is covered below. I reran every `ours:` row (`python3 -I churn-math.py`, `python3 -I -B test_churn_math.py`: pass) and fetched every URL today. Noble's page was checked in its raw HTML.

| # | Verdict | Evidence |
|---|---|---|
| 1 | verified | Stripe glossary: "When all of a subscriber's subscriptions are canceled or marked as `unpaid`, the subscriber is considered to have churned" |
| 2 | verified | glossary and the Stripe support page give the same formula: churned in the past 30 days ÷ (active 30 days ago + new in those 30 days) |
| 3 | verified | glossary example "100 / 1100 = 9.1%" |
| 4 | verified | ChartMogul 203359321: (churned − joined and churned − churned and reactivated) ÷ customers at start; example (12 − 2) ÷ 100 = 10% |
| 5 | verified | ChartMogul 303: "remain Past Due (and contribute to MRR) until they are explicitly cancelled (default)"; auto-churn "1–90" days |
| 6 | verified | Baremetrics: "(Cancelled Customers in the last 30 days ÷ Active Customers 30 days ago) x 100" |
| 7 | verified | Baremetrics: "delinquent for more than 30 days are considered to have canceled" |
| 8 | verified | Baremetrics: 365-day formula; "Annual plans that have been around for less than a year will not show up on your churn dashboards" |
| 9 | verified | Baremetrics page read in full: no mention of reactivations |
| 10 | verified | Recurly docs: "Benchmarks apply only to monthly periods"; lost ÷ start; "at least one paid subscription invoice"; ghost churn "isn't included" |
| 11 | verified | churn-math.py build(); test_base passes (200, $5,000, 160/40, 30 new) |
| 12 | verified | rerun: 19 / 230 = 8.26%, 35.5% left |
| 13 | verified | rerun: 16 / 200 = 8.00% (36.8%), 14 / 200 = 7.00% (41.9%) |
| 14 | verified | rerun: 13 / 200 = 6.50% (44.6%) |
| 15 | verified | rerun: 10 / 200 = 5.00% (54.0%) |
| 16 | verified | 30 − 8 = 22 days; more than 30 days from day 39 = 9 days after day 30; Baremetrics rule as row 7 |
| 17 | verified | rerun: 7.86%; ChartMogul describes the Shopify formula as a sum of daily rates |
| 18 | verified | ChartMogul 308: "On August 15, 2022 we retired the Churn Rate Formula setting"; accounts that had selected Shopify can keep it |
| 19 | verified | ChartMogul 204: "(Net Churn MRR + Net Contraction MRR) ÷ Starting MRR"; rerun (460, 5000) = 9.20% |
| 20 | fixed | ChartMogul 5927418559644: Subscribed & Churned = "Customers who both started (or reactivated) and canceled a subscription in the same report interval"; rerun (536, 5000) = 10.72%. Baremetrics doesn't say how it treats a customer who joined and left in the window, so the post now says "Read literally, … counts their $76 of MRR as lost" (test updated) |
| 21 | verified | glossary: "Churned revenue is the sum of churned MRR plus total contraction MRR in the period"; no rate given |
| 22 | verified | glossary: active subscriber growth adds "any reactivated subscribers"; overview: paying the most recent invoice moves `unpaid` to `active` |
| 23 | verified | overview: "you can configure the subscription to move to `canceled` or `unpaid`, or to remain `past_due`" |
| 24 | verified | glossary: "subscribers with positive MRR that are in an `active` or `past_due` status" |
| 25 | verified | Noble, 28 Nov 2011, raw HTML: "Then July would have a churn rate of 5.02% and August would have a churn rate of 6.3%" (his dead-July case, simple formula) |
| 26 | verified | rerun growth(): 7.50/8.26/9.33/10.50, 5.00 ×4, 5.00/7.00/11.50/18.50 |
| 27 | verified | 18.50 ÷ 5.00 = 3.7 |
| 28 | verified | Noble: "for virtually all businesses, new customers will have a higher churn rate than mature customers" |
| 29 | verified | glossary: LTV = ARPU ÷ subscriber churn rate |
| 30 | verified | rerun: $500 and $303; 1 − 303/500 = 39.4% |
| 31 | verified | 0.95^12 = 0.540; 0.9174^12 = 0.355 |
| 32 | verified | Recurly research page FAQ: "a median annual churn rate of 3.22% for SaaS businesses (July 2026 data)"; "SaaS: Total 3.22% \| Voluntary 2.16% \| Involuntary 1.06%" |
| 33 | verified | same page: "a median overall annual churn rate of 3.04% for software businesses" |
| 34 | verified | Recurly docs, as row 10 |
| 35 | verified | SaaS Capital RB32 PDF: "more than 1,000 private" companies; "median gross retention is 91%"; month-to-month "100% NRR and 89% GRR" |
| 36 | verified | PDF: "(Monthly Recurring Revenue in December of 2024 only from customers who were customers in December 2023) ÷ (Total MRR in December 2023)" |
| 37 | verified | rerun: 0.78% |
| 38 | verified | glossary's prebuilt reports table lists "Subscription metrics per month" and "Customer MRR changes" |
| 39 | verified | 1 − 5.00/8.26 = 39.5%, more than a third |
| 40 | verified | smart-retries: "For new Stripe accounts, Stripe enables Smart Retries by default and configures it for up to 8 retries within 2 weeks" |
| 41 | verified | script only: stripe_subscriber counts distinct customers; nobody churns twice in the month, so no post figure depends on it |

Missing claims: I found none. The table cells repeat rows 1–10, and the Stripe-unpaid/past_due paragraph is rows 22–24. Copying: I searched the distinctive sentences (the opening, "A failed card is churn now, later or never", the benchmark paragraph). They are our own wording, and every quote is under 25 words and attributed.

## Editor

I read it as the target reader: a small-SaaS founder whose dashboards disagree.
- **Opening:** it answers the keyword in the first paragraph and gives the finding (5.00% vs 8.26%) in the second. Kept as is.
- **Changed:** the Baremetrics revenue-churn sentence stated our reading of its formula as fact. It now says "Read literally", like the growth section does for user churn (claims row 20).
- **Changed:** "new customers who leave quickly raise it a little" understated the table under it (Stripe goes from 7.50% to 10.50%). It now gives the range, and the test checks it.
- **Script:** churn-math.py is linked for readers to rerun, so the review made it hold for other months as well (no figure changed): a late failure that is still being retried isn't churn, a downgrade followed by a cancellation isn't counted twice in gross MRR churn, a renewal more than 30 days late is lost revenue in Baremetrics too, and a same-day cancel-and-return isn't lost in the daily formula. Each has a test. The docstring now says the sources were read in November 2026, as the post does.
- **Bar** (company/blog-workflow.md, 2026-12-01; research predates it, so it has no `## Bar` or `## Method`, and I judged the bar here):
  - people care: `churn rate formula` is band high on Google and Bing, with close variants;
  - evergreen: the lasting question is why churn numbers differ, and the vendor definitions are one dated, updatable table;
  - own research: an invented, reproducible month run through each documented formula, plus a growth sensitivity test, script and tests in the repo;
  - new: no source puts the formulas side by side on one data set.
  It passes all four.
- **Not generic:** six publishers, plus our own calculation, and the disagreements are shown with numbers.
- **Public copy:** neutral. Tool links are practical steps in the how-to list. The vendors are named because their formulas are the subject.
- **Dates:** the post is dated 2026-11-28, as the owner said ("Backdate to 28 Nov"). Sources say "read November 2026", which is true of a 30 Nov read and doesn't put a later date in a 28 Nov post. Recurly's "July 2026 data" was available by 28 Nov. Nothing in it is in the future.
