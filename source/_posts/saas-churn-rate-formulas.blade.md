---
featured_image: assets/img/uploads/saas-churn-rate-formulas-cover-12ec12-1200.jpeg
featured_thumbnail: assets/img/uploads/saas-churn-rate-formulas-cover-12ec12-600.jpeg
title: "Churn rate formula: one month, five different answers"
seo_description: "The churn rate formula in Stripe, ChartMogul and Baremetrics, run on one month of made-up data: 5% to 8.26% from the same customers, and why."
keyword: churn rate formula
author: Rishabh Pandey
show_meta: true
section: postContent
published: true
date: 2026-11-28
extends: _layouts.post
---

The textbook churn rate formula is customers lost in a month divided by customers at the start of it. Every billing and analytics tool starts there, then makes four choices of its own. Who counts as new? What happens to someone who leaves and comes back in the same month? When does a failed card become churn? And is the period a calendar month or the last 30 days? Each vendor documents its answers, and they differ.

We took one made-up month for a small SaaS and ran it through each vendor's documented formula. The same month of customers came out at **5.00%** churn by ChartMogul's formula and **8.26%** by Stripe's, with Baremetrics and the textbook in between. Kept constant for a year, that's the difference between keeping 54% of your customers and keeping 35.5%.

None of the tools is wrong: they answer slightly different questions. Below are what each one counts, the worked month, and how to pick one number and keep it. The formulas are as each vendor's help pages describe them as of November 2026.

## The churn rate formula in each tool

These are the definitions from each vendor's own documentation, as they read in November 2026.

| | Customers lost (top) | Customers counted (bottom) | A failed card is churn | Window |
|---|---|---|---|---|
| Stripe Billing | every subscriber who churned in the past 30 days | active 30 days ago **plus** new in the 30 days | once canceled or `unpaid` | rolling 30 days |
| ChartMogul (Standard) | churned, **minus** those who joined and churned, **minus** those who churned and came back | customers at the start | on cancellation (default) | the report's period |
| Baremetrics | customers cancelled in the last 30 days | active 30 days ago | after 30+ days delinquent | rolling 30 days; 365 for annual plans |
| Textbook (Recurly's benchmark docs) | subscribers lost in the month; churn that resolves within it doesn't count | subscribers at the start | once lost (involuntary) | monthly periods |

Stripe's [Billing analytics glossary](https://docs.stripe.com/billing/subscriptions/analytics/glossary) treats a subscriber as churned when all their subscriptions are canceled or marked `unpaid`. It divides the past 30 days' churned subscribers by the active subscribers of 30 days ago **plus** the new subscribers since. Its own example is 100 ÷ (1,000 + 100) = 9.1%.

ChartMogul's [Customer Churn Rate](https://help.chartmogul.com/hc/en-us/articles/203359321) report takes customers who churned and subtracts two groups: customers who both joined and churned in the period, and customers who churned and then reactivated. It divides what's left by the customers at the start. By default, a customer whose payment fails stays [past due and still counts toward MRR](https://help.chartmogul.com/article/303-handling-past-due-subscriptions) until a cancellation arrives from the billing system. You can switch on automatic churn after 1 to 90 days.

[Baremetrics](https://help.baremetrics.com/en/articles/5380347-user-and-revenue-churn) divides customers cancelled in the last 30 days by active customers 30 days ago. It counts a customer who is delinquent for more than 30 days as cancelled. Annual plans use a 365-day window and don't appear on its churn dashboards until they're a year old. Its page doesn't say how a customer who cancels and comes back is counted, so we show both readings below.

Recurly's [benchmark documentation](https://docs.recurly.com/docs/subscriber-churn-benchmarks) is the plain version. It divides subscribers lost in a month by subscribers at its start. It counts only subscribers with a paid invoice and leaves out "ghost churn", churn that starts and resolves within the same month.

## One month, five churn rates

The data set is invented, and small enough to check by hand. Each kind of event in it is routine for a subscription business. The script that builds it and does the arithmetic is [churn-math.py](https://github.com/rishpandey/buffermint-landing-blog/blob/main/editorial/saas-churn-rate-formulas/churn-math.py).

On 1 November the business has 200 paying customers on monthly plans: 160 on $19 and 40 on $49, which is $5,000 of MRR. During the 30 days:

- 10 customers cancel for good (6 on $19, 4 on $49).
- 2 customers cancel and come back on the same plan about a week later.
- 3 customers' renewals fail on day 8. Here the retries use the full window of Stripe's [default for new accounts](https://docs.stripe.com/billing/revenue-recovery/smart-retries) (up to 8 retries within 2 weeks), run out on day 22, and the subscriptions are marked `unpaid`.
- 30 new customers sign up at $19, and 4 of them cancel a week after signing up.
- 5 customers downgrade from $49 to $19, and 3 upgrade from $19 to $49.

| Formula | Lost | Counted | Churn rate | Customers left after 12 months at this rate |
|---|---|---|---|---|
| Stripe Billing | 19 | 230 | **8.26%** | 35.5% |
| Baremetrics, comebacks counted | 16 | 200 | 8.00% | 36.8% |
| Baremetrics, comebacks not counted | 14 | 200 | 7.00% | 41.9% |
| Textbook | 13 | 200 | 6.50% | 44.6% |
| ChartMogul Standard | 10 | 200 | **5.00%** | 54.0% |

What moves each one:

- **Stripe** counts all 19 churn events: the 10, the 2 who came back, the 3 failed cards and the 4 new customers who left. The 30 new customers also join the bottom of the fraction, which pulls the rate down a little.

- **ChartMogul** counts only the 10. The 4 new customers who left are subtracted because they joined and churned in the period. The 2 comebacks are subtracted because they reactivated. The 3 failed cards are still past due, so by default they haven't churned.

- **Baremetrics** counts the 10 plus the 4 new customers, since they're cancelled customers in the last 30 days, and the 2 comebacks if they count. The failed cards have been delinquent for 22 days at the end of the window, short of 30, so they aren't cancelled yet.

- **The textbook** counts the customers who were paying on day 1 and aren't paying at the end: the 10 and the 3 failed cards. The comebacks are ghost churn, and the new customers were never in the base.

ChartMogul's older daily formula, which it calls the Shopify formula, gives a sixth answer: 7.86%. That formula adds up each day's rate. ChartMogul [retired the setting on 15 August 2022](https://help.chartmogul.com/article/308-chart-all-subscriber-churn-rate), and only accounts that had already chosen it still use it.

Revenue churn spreads the same way. ChartMogul's [gross MRR churn rate](https://help.chartmogul.com/article/204-chart-gross-mrr-churn-rate) is net churn MRR plus net contraction MRR over starting MRR. Here that's ($310 + $150) ÷ $5,000 = 9.20%. ChartMogul files the 4 new customers who left under a separate ["Subscribed & Churned" movement](https://help.chartmogul.com/hc/en-us/articles/5927418559644), not churn. Read literally, Baremetrics' revenue churn counts their $76 of MRR as lost, so it gives $536 ÷ $5,000 = 10.72%. Stripe reports "churned revenue" as an amount (churned plus contraction MRR), not as a rate.

## A failed card is churn now, later or never

The 3 failed cards are the biggest disagreement, and the one founders notice least. The same event is churn in Stripe this month. In Baremetrics it's churn nine days after this window ends, once the first failure is more than 30 days old. In ChartMogul it's not churn at all until a cancellation arrives, unless you turn on automatic churn. If the customer then pays, Stripe adds them back as a reactivated subscriber, while the other two never counted them as gone.

The `unpaid` status is also a setting. When retries run out, Stripe's [failed payment settings](https://docs.stripe.com/billing/subscriptions/overview) move the subscription to `canceled` or `unpaid`, or leave it `past_due`, and its analytics count `past_due` subscribers as active. If your account leaves failed subscriptions as `past_due`, Stripe's churn behaves more like ChartMogul's default. When your churn jumps after you change dunning settings, check whether customer behaviour actually changed.

## Growth changes the number on its own

Steven Noble's 2011 Shopify Engineering post, [Defining churn rate](https://shopify.engineering/defining-churn-rate-no-really-this-actually-requires-an-entire-blog-post), is still the clearest account of this problem. His point: with the simple formula, the rate moves when only the number of new customers changes. In his example, two months with the same behaviour came out at 5.02% and 6.3%.

We ran the same test on our month. The existing 200 customers behave exactly as above, and only the number of new customers changes. Two in every 15 new customers leave within the month, as in the main example.

| New customers in the month | Stripe | ChartMogul Standard | Baremetrics (comebacks not counted) |
|---|---|---|---|
| 0 | 7.50% | 5.00% | 5.00% |
| 30 | 8.26% | 5.00% | 7.00% |
| 100 | 9.33% | 5.00% | 11.50% |
| 200 | 10.50% | 5.00% | 18.50% |

ChartMogul's Standard formula ignores new customers on both sides, so it doesn't move. Stripe adds new customers to both sides, so new customers who leave quickly push it up, from 7.50% to 10.50% across the table. Read literally, Baremetrics counts every cancellation in the window against the old customer base. In a launch month with 200 new customers, it then reports nearly four times ChartMogul's figure for the same old customers. We built this from the documented formula, not from a Baremetrics account. If your launch month looks alarming there, check how its numbers split before you act on them.

None of these is a bug. Early churn is real: Noble writes that for virtually all businesses new customers churn more than mature ones. But "do new customers stick?" is a different question from "are established customers leaving?", and one number can't answer both.

## What the gap does to LTV and a year of customers

Stripe's glossary works out subscriber lifetime value as ARPU divided by the subscriber churn rate. In our month, ARPU is $5,000 ÷ 200 = $25. At ChartMogul's 5.00% that's an LTV of **$500**. At Stripe's 8.26% it's **$303**. If you set an ad budget or a hire from LTV, the choice of formula alone moves that ceiling by about 40%.

Over a year the gap compounds. A steady 5% a month leaves 54% of a cohort after 12 months; 8.26% leaves 35.5%. The customers are the same in both; only the arithmetic differs.

## Benchmarks measure something else again

Comparing your dashboard to a published benchmark has the same problem.

- **Recurly** publishes subscription benchmarks from its network. Its research page shows SaaS at 3.22% (2.16% voluntary, 1.06% involuntary) and calls it "a median annual churn rate of 3.22% for SaaS businesses (July 2026 data)" ([Recurly](https://recurly.com/research/churn-rate-benchmarks)). Another section of the same page gives 3.04% for software businesses. Recurly's documentation says its benchmarks are [calculated only for monthly periods](https://docs.recurly.com/docs/subscriber-churn-benchmarks). Which one the 3.22% is, we can't settle from outside.

- **SaaS Capital** surveyed more than 1,000 private B2B SaaS companies for its [2025 retention brief](https://www.saas-capital.com/wp-content/uploads/2025/09/RB32WS1-2025-B2B-SaaS-Retention-Benchmarks.pdf). Median gross revenue retention was 91%, and 89% for month-to-month contracts. That's a yearly cohort figure: December's MRR from last December's customers, over last December's MRR. Compounded, 91% a year is about 0.78% of revenue lost a month. That isn't comparable with a monthly logo churn rate from Stripe.

Before you compare yourself to any benchmark, find out three things. Is it customers or revenue? Is it monthly or yearly? Is it counted on starting customers or on a cohort?

## Pick one churn rate formula and write it down

1. **Choose the question.** For "are established customers leaving?", use a start-of-period base with new customers left out (the textbook or ChartMogul's Standard). For "how many of everyone we sold to are gone?", Stripe's version is closer.

2. **Decide on failed payments once.** Count a failed card as churn when the subscription is canceled or marked `unpaid`, or after a set number of days. Then set your dunning (and your analytics tool's past-due option) to match.

3. **Write the definition in one line** where your team and investors see it, for example "customers on day 1 who aren't paying on the last day, failed cards counted after 14 days".

4. **Compute it yourself once a month** from a billing export, even if a dashboard shows a number. Stripe's prebuilt "Subscription metrics per month" and "Customer MRR changes" reports give you the events. With 200 customers, it's a short spreadsheet.

5. **Report logo churn and revenue churn together.** If revenue churn is higher than logo churn, you're losing bigger customers or shrinking existing ones. Our [MRR calculator](/tools/business/mrr-calculator/) does the movement sums, and the [customer lifetime value calculator](/tools/business/clv-calculator/) shows what each churn assumption does to LTV.

6. **Never switch definitions mid-series without a note.** Moving from Stripe's dashboard to an analytics tool can make churn "drop" by more than a third overnight.

If churn decides how much you can spend to get a customer, plug both your low and high reading into the [unit economics calculator](/tools/business/unit-economics-calculator/) and plan on the higher one. For the fees that sit beside churn in that sum, see our [merchant of record fee comparison](/articles/merchant-of-record-fees/).

## Sources

- Stripe, [Billing analytics: metric definitions](https://docs.stripe.com/billing/subscriptions/analytics/glossary), [Calculating churn rate in Billing](https://support.stripe.com/questions/26646ee8-d686-4da0-a777-49741f249522), [How subscriptions work](https://docs.stripe.com/billing/subscriptions/overview) and [Automate payment retries](https://docs.stripe.com/billing/revenue-recovery/smart-retries) (read November 2026).
- ChartMogul help: [Customer Churn Rate](https://help.chartmogul.com/hc/en-us/articles/203359321), [All Subscriber Churn Rate](https://help.chartmogul.com/article/308-chart-all-subscriber-churn-rate), [Gross MRR Churn Rate](https://help.chartmogul.com/article/204-chart-gross-mrr-churn-rate), [Handling past-due subscriptions](https://help.chartmogul.com/article/303-handling-past-due-subscriptions), [Net MRR Movements](https://help.chartmogul.com/hc/en-us/articles/5927418559644) (read November 2026).
- Baremetrics help, [User and revenue churn](https://help.baremetrics.com/en/articles/5380347-user-and-revenue-churn) (read November 2026).
- Steven H. Noble, Shopify Engineering, [Defining churn rate (no really, this actually requires an entire blog post)](https://shopify.engineering/defining-churn-rate-no-really-this-actually-requires-an-entire-blog-post), 28 Nov 2011.
- Recurly, [Subscriber churn benchmarks](https://docs.recurly.com/docs/subscriber-churn-benchmarks) (docs) and [Churn rate benchmarks](https://recurly.com/research/churn-rate-benchmarks) (July 2026 data; read November 2026).
- SaaS Capital, [2025 B2B SaaS Retention Benchmarks](https://www.saas-capital.com/wp-content/uploads/2025/09/RB32WS1-2025-B2B-SaaS-Retention-Benchmarks.pdf), Research Brief 32, September 2025.
- Our calculation: [churn-math.py](https://github.com/rishpandey/buffermint-landing-blog/blob/main/editorial/saas-churn-rate-formulas/churn-math.py), the invented month and each formula as documented above.
