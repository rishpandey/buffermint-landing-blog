# Edit: gst-export-of-services-saas-india

Separate pass after the draft (2026-11-30), reading the whole post as an editor in the workflow's order: does the opening answer the question, does each section earn its place, filler and hedging, hype, one idea per paragraph, headings, links.

## Opening
The first paragraph answers the search: 0% when five conditions hold, but registration past ₹20 lakh (exports count), an LUT each year, the invoice wording and payment proof still apply. The second says what we added (one business's numbers, two out-of-date details). Kept, with the first sentence rewritten (below).

## Changes
1. **First sentence.** The draft packed "zero", "only if" and "zero-rated doesn't mean you can ignore GST" into one sentence. Split: "is 0% when five conditions hold. Zero-rated is not the same as outside GST, though."
2. **"Most guides still have out of date"** and **"Many guides still say one year"**, **"Many guides and invoice templates print the shorter form"** were counts we never made. Now "older guides", which is what the rule history supports: the deadline changed in July 2024, the wording in July 2017.
3. **Removed "Many founders pass that in their first year and don't notice"** (no source; a guess about readers).
4. **Removed "A refund claim of unused input tax credit leans on them"** (the FIRCs): no source we read ties the ITC refund to FIRCs.
5. **"Filing it takes a few minutes"** was unmeasured. Now "It's an online form on the GST portal".
6. **"Almost always the better choice"** → "the better choice": the next section shows why; the hedge added nothing.
7. **The intermediary paragraph** first cited a TaxCorp page that refused our fetcher (HTTP 403), so it was never read. Replaced with two sources we opened (GST Consultancy, LKS Attorneys), and added the section number and assent date they give.
8. **Paddle's "don't need to register" line:** "That's true of your customers' taxes" judged Paddle; now "That's about your customers' taxes", which is what the next sentences explain.
9. **The table's Paddle place-of-supply cell** said "Paddle's location"; now "Where Paddle is, outside India", the point of the row.
10. **"The worked numbers come from a short script we keep..."** gave the reader nothing to act on. Replaced with what does matter to them: the figures use ₹93 to the dollar and move with the rate.
11. **Invoice: "the delivery address is the customer's billing address"** stated as law; no source says it. Now our reasoning ("A SaaS delivers nothing physical, so the billing address is the natural one to give"). Dropped "in the currency charged" (we read no rule on invoice currency).
12. **"Banks no longer print FIRCs"** generalised from one bank. Now "Don't expect a paper certificate. ICICI, for example, ...".
13. **Removed the IGST vs CGST + SGST sentence** for Indian customers: correct, but not in any source we read, and the post's point (18% either way) doesn't need it.
14. **Paddle: "one payout record per month"** assumed a monthly payout schedule we didn't read. Now "one record per Paddle payout".
15. **Checklist 1: "Register before it passes ₹20 lakh"** → "when it passes": the exemption runs up to ₹20 lakh, so the duty starts on crossing it.
16. **e-FIRA:** the draft said "some providers and banks call it a FIRA" with no source; now Razorpay's definition, linked.

## Kept on purpose
- Stripe and Paddle are named: they're the payment providers the reader picks between, and our MoR and EU VAT posts already compare them. They aren't products like ours.
- The worked business is made up and the post says so; every figure comes from `gst-math.py`, and `test_gst_math.py` fails if the post and the script drift apart.
- The 15-month FEMA period is cited to a law firm's summary because RBI's site refused our fetcher; the post names the RBI and the month.
- "Your chartered accountant has the final word": a tax post for founders needs the line once, not repeated.

## Content studio check
First run (2026-11-30): SEO score 94, 0 failed; fact check 22 blockers, 2 warnings. Fixed:
17. Put the keyword in a heading ("GST on export of services: the five conditions, and what proves each").
18. Linked the opening's three facts (0% / five conditions → CBIC circular; ₹20 lakh with exports → CBIC flyer; pay 18% and claim back → CBIC refunds flyer) and the 6% interest sentence (3 + 1 blockers gone).
19. Split the rule 96A paragraph (over 120 words): the deadline, then the unpaid-invoice example.

Last run: SEO score 97, 0 failed; fact check 18 blockers, 2 warnings. Why they stay:
- **13 blockers are our own numbers** from `gst-math.py` (₹93 rate file, $29 example, threshold in customers, ₹174,766 / ₹157,289 / ₹1.75 lakh, $4.42 / $24.58 / $34.22, ₹16,456 / ₹197,475 / $2,123, the $4,800 invoice): `ours:` rows 14, 25, 27, 28, 30, 42, 43 in `claims.md`, and `test_gst_math.py` fails if the post and the script drift apart. The tool can't read `claims.md`.
- **5 blockers restate a fact sourced earlier in the post** (₹20 lakh in the Paddle paragraph, the "What stays" bullet and checklist 1; 18% under the LUT bullet and checklist 6). Linking the same page again in a list would add noise; claims rows 2, 3, 12, 16, 41 carry them.
- **2 warnings:** the tool couldn't read taxinformation.cbic.gov.in's robots.txt, and our fetcher failed its TLS certificate. The post links CBIC's official rule pages; the text was read in the annotated copies on cggst.com (claims rows 22, 23, 26, 32–34).
- **Readability warning (2 paragraphs over 120 words):** the condition table and the checklist, which the tool counts as one paragraph each.

## Code review (2026-11-30, medium, on the branch)
6 findings, all fixed:
20. **Rule 96A deadline** (important): the post left out the 15 days. Now "The tax is due 15 days after the later of one year or the period allowed under FEMA".
21. **Misfiling cost:** $4.42 is the tax inside a GST-inclusive $29; if the $29 is the price before tax, 18% on it is $5.22. Now "at least $4.42, and $5.22 if ..., plus interest" (`gst_on_29` in the script, asserted by the test).
22. **LKS citation** predates the Finance Act: it now backs only the Council's recommendation; GST Consultancy backs the omission and assent date.
23. **"₹10 lakh in the special category states"** may be broader than the current list for services; now "less in some special category states", which the notification supports without naming states we haven't checked.
24. **Indian digit grouping:** rupee amounts now read ₹4,46,400 / ₹1,74,766 etc., from one `rupees()` helper in `gst-math.py` that the test uses (with its own grouping test).
25. **The 10% refund balance:** the post now says the last ₹17,477 waits for the final order, and the cash paragraph says the money leaves with the return and mostly returns about three weeks after the claim (asserted by the test).
