# Edit: saas-churn-rate-formulas

Separate pass after the draft (2026-11-30), reading the whole post as an editor in the workflow's order: does the opening answer the question, does each section earn its place, filler and hedging, hype, one idea per paragraph, headings, links.

## Opening
The first paragraph answers the search ("churn rate formula"): the textbook formula, then the four choices every tool adds. The second gives our result (5.00% to 8.26% on one month). The third says none is wrong and dates the definitions. Kept; two sentences rewritten (below).

## Changes
1. **"Which month is it, anyway?"** was vague. Now "And is the period a calendar month or the last 30 days?", the real difference (Stripe and Baremetrics roll 30 days).
2. **"keeping 35%"** rounded 35.5% down while the table says 35.5%. Now 35.5% in both places.
3. **"Every event in it happens to real SaaS businesses every month"** was a claim we can't back. Now "Each kind of event in it is routine for a subscription business."
4. **Failed-card paragraph:** "Stripe shows them as a reactivation" stated a dashboard label we didn't see. Now "Stripe adds them back as a reactivated subscriber", which the glossary's active-subscriber-growth definition supports.
5. **"Stripe's retry settings let the subscription end as canceled, unpaid or left past_due"** had no link. Now cites Stripe's "How subscriptions work" page, which lists the three outcomes, and ties it to the glossary's definition of active (`active` or `past_due`).
6. **Noble's point** was paraphrased loosely ("new customers churn more than established ones"). Now closer to his wording ("for virtually all businesses ... than mature ones"), attributed.
7. **Table cells:** Baremetrics "after 30 days of delinquency" → "after more than 30 days delinquent" (its page says more than 30; later "30+ days" in the table, item 16); the textbook row said "calendar month" and "when the subscription ends", neither in Recurly's docs. Now "monthly periods" and "as involuntary churn once the subscriber is lost".
8. **"a week later" / "within a week"** didn't match the script (comebacks after 6 days, new cancellations after 7). Now "about a week later" and "a week after signing up".
9. **"blogs that quote 'Recurly's 3.5%' disagree about it too"** came from search snippets of secondary blogs we didn't open. Removed.
10. **"by a third"** understated the 8.26% → 5.00% drop (39%). Now "more than a third", asserted in `test_churn_math.py`.
11. **"before you panic"** → "before you act on them" (tone).
12. **LTV sentence:** "sales hire" and "the formula alone moves the ceiling" tightened to "the choice of formula alone moves that ceiling by about 40%".
13. **The compounding paragraph** said "Nothing about the customers differs, only the arithmetic": kept the idea, shorter.

14. **Title** was 61 characters (Content studio: cut after about 60). "one month of data, five different answers" → "one month, five different answers" (53); cover redrawn.
15. **Three long blocks** (Content studio: over 120 words) were lists without blank lines between items (what moves each formula, the benchmarks, the six steps). Items now separated, so each reads as its own paragraph.
16. **The formula table on a phone (390 px)** wrapped the failed-card column to one word a line. Shorter header ("A failed card is churn") and cells ("once canceled or `unpaid`", "on cancellation (default)", "after 30+ days delinquent", "once lost (involuntary)"); the paragraphs under the table keep the full wording.

Checked and kept: every heading says what its section finds; each internal link helps (the MRR calculator takes start, new, expansion, contraction and churned MRR; the CLV calculator takes a churn rate; the unit economics calculator; the MoR fee post). `churn-rate-calculator` stays unlinked while it is hidden.

## Content studio
Last run (2026-11-30, after the changes above): `content-check.json` score 100, 0 failed, no warnings. `content-factcheck.json`: 22 blockers, 0 warnings, and they stay:
- 21 are numbers in sentences without a link of their own. Each is in `claims.md`: the invented month's results come from `churn-math.py` (rows 11-17, 19-20, 26-27, 30-31, 37, 39; `test_churn_math.py` checks the post against the script), and the rest repeat a figure from the source linked in the sentence or the one just before (Stripe's 9.1% example, row 3; Noble's 5.02% and 6.3%, row 25; Recurly's 3.04%, row 33; SaaS Capital's 91% and 89%, row 35).
- 1 is the link to `churn-math.py` on GitHub, which answers 404 until this branch merges to main (the repo is public; the file is at that path on the branch).
