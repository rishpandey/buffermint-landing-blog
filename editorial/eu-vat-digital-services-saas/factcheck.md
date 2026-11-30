# Fact-check: eu-vat-digital-services-saas

Review lane t-20261118-blog-post-review, 2026-11-30, a fresh session that didn't write the post. I read content-factcheck.json first: its 11 blockers are our own figures, and each one is checked below against `vat-math.py`. I fetched every URL today (2026-11-30). I reran every `ours:` row that can be rerun: `vat-math.py` and `test_vat_math.py` (3/3 ok), `awk` over the VIES TSV, and a VIES REST call.

| # | Verdict | Evidence |
|---|---|---|
| 1 | verified | Revenue (published 06 July 2026): "The €10,000 threshold does not apply" to "supplies of TBE services made by a supplier who is not established in the European Union"; Stripe: "might need to register to collect VAT from your first sale" |
| 2 | verified | Revenue condition: "established, has a permanent address or is residing in, only one Member State" |
| 3 | verified | Revenue page "Non-established traders supplying goods and services in Ireland" (published 10 Dec 2025; its URL says "goods" but it covers services): "the place of supply for business to business (B2B) services is where the recipient is established"; recipient "self account[s] ... on the reverse charge basis". Your Europe: customers "pay VAT on the services received at the applicable rate in their country" |
| 4 | verified | Your Europe: TBE services "always taxed in the customer's country" |
| 5 | verified | Revenue: "digitised products (such as software and changes to, or upgrades of, software)" |
| 6 | verified | Revenue lists both conditions, current and preceding calendar year |
| 7 | verified | Stripe "Small sellers": origin-country VAT below 10,000 EUR; after it, register in each country or the Union OSS |
| 8 | verified | Stripe: the option sits under "Businesses based in the EU", "only available for the country that you set as your head office" |
| 9 | verified | Stripe "Businesses based outside the EU": domestic registration in each country, or the non-Union OSS |
| 10 | verified | Stated as an assumption; Eurostat file label "Population on 1 January", time index includes 2026; 27 rates in vat-math.py match the Your Europe table today (last checked 13/07/2026) |
| 11 | verified | OSS register page: "Any taxable person, not established in the EU, who supplies services to non-taxable persons" (the post quotes it in lower case) |
| 12 | verified | "can choose any Member State to be the Member State of identification" |
| 13 | verified | Stripe: "You don't need to appoint a tax representative to use the OSS non-Union scheme" |
| 14 | verified | Stripe: collect VAT "across the EU without having to register in every country" |
| 15 | verified | vat-math.py rerun: $34,800, 21.27%, $7,400, $1,850 |
| 16 | fixed | The page says "one single currency" and the ECB rate "on the last date of the tax period"; it doesn't say the currency is always the euro. The post now says "one currency, normally the euro" |
| 17 | verified | Q1–Q4 due 30 Apr, 31 Jul, 31 Oct, 31 Jan |
| 18 | verified | weekend/holiday doesn't move the deadline; "may not submit ... before the end of the return period" |
| 19 | verified | "a 'nil return' is to be submitted" |
| 20 | verified | "payment should be made when the ... return is submitted" |
| 21 | verified | reminder "on the tenth day"; penalties under the consumption state's rules; "a reminder for three consecutive return periods" unresolved within 10 days = excluded |
| 22 | verified | Art. 24b(d): "two items of non-contradictory evidence as listed in Article 24f" (LawPlayer mirror); HMRC digital-services guidance lists billing address, IP address and bank details |
| 23 | fixed | Art. 24b: "does not exceed EUR 100 000 ... in the current and the preceding calendar year", for a supplier established in a member state, one item "provided by a person involved in the supply". "Under" became "no more than ... a year" |
| 24 | verified | Stripe: "prioritizes a single address ... However, we store and retain all location evidence ... on the Customer object" |
| 25 | verified | "10 years from the end of the year in which the transaction was made", "regardless of whether the taxable person has stopped using the scheme"; contents; identification or any consumption state; a month after a reminder = persistent non-compliance |
| 26 | verified | HMRC VAT Notice 700/1 §2.3 (updated 5 Aug 2026): "regardless of their value and including supplies of digital services" |
| 27 | verified | Stripe: "an invoice that specifies the reverse charge instead of including a tax amount" |
| 28 | verified | Stripe: domestic tax ID means "reverse charge doesn't apply ... treated as a business-to-consumer (B2C) sale"; "Some EU countries have conditions ... Stripe assumes that all services ... are eligible" |
| 29 | verified | Dated measurement (21 Nov). Rerun today: the REST API returned valid=true with name and address for the same published IE number (1.0–1.5 s today; the post dates its 0.47–0.51 s) |
| 30 | verified | awk over vies-status-2026-11-21.tsv: 24 distinct timestamps 08:11:14Z–10:06:30Z; only BE (24) and FI (24) are Unavailable. Today's check-status: all available, which is consistent with the post's "for those two hours" |
| 31 | verified | Your Europe VIES: "a search engine (not a database)", "retrieved from national VAT databases", "sometimes not available due to the need to back-up the national databases" |
| 32 | verified | Rate table: LU 17, HU 27, DE 19, FR 20 |
| 33 | verified | vat-math.py rerun: 24.79/24.37/24.17/22.83; 33.93/34.51/34.80/36.83 |
| 34 | verified | 1.95; 1.95/24.79 = 7.9%; 21.91% and 21.27% |
| 35 | verified | the table is as of the portal's 13/07/2026 check, read in November |
| 36 | verified | Paddle help: "we act as the seller", "registered in over 100 jurisdictions worldwide", remits taxes, VAT-ID buyer "will not pay VAT to Paddle", "the transaction will be B2B" |
| 37 | verified | merchant-of-record-fees.blade.md table: Paddle, Lemon Squeezy, Polar, Dodo, Creem, Stripe (six pricing pages) |
| 38 | fixed | The code review found the fees were taken on the pre-tax price, but consumers are charged price + VAT and both providers take their percentage on that total (row 46). vat-math.py now computes the consumer rows on the charged amount; the post's table is split into consumers and businesses; test_vat_math.py asserts every row. Paddle 5% + 50¢ fetched today; Stripe rates as in the October post |
| 39 | verified | Stripe Tax pricing: 0.5% "per transaction, where you're registered to collect taxes" |
| 40 | fixed | Was "about $31 a year more"; on the VAT-inclusive charge it is 1,200 × −0.011 = about $13 a year less, and −52¢ a sale at $99. Post text and test updated |
| 41 | verified | Tax pricing: "Automate filing through Stripe in ... the EU (non-Union OSS)"; docs: automated non-Union OSS filing in Ireland |
| 42 | verified | October post: "starting at $90 a month"; today's page (CA$): entry tier "200 transactions per month", "4 filings per year" |
| 43 | verified | 1,200 × 0.171 = $205 |
| 44 | verified | ViDA "adopted on 11 March 2025"; from 1 July 2028 "Extension of the OSS schemes", "Mandatory reverse charge for non-identified suppliers"; one-portal wording |
| 45 | verified | as row 26 |
| 46 | verified | added by the review. Paddle help "How are my earnings calculated?" (fetched today, 200): fee calculated "From the total" in a VAT-inclusive example |
| 47 | verified | added by the review. paddle.com/pricing today: "selling product with under 10$ value you can contact us for bespoke pricing" |

Missing claims: rows 46–47 were added with the fee fix. The intro's "measured ... how often the EU's own VAT number checker is down" overstated a two-hour poll of one morning. It now reads "checked ... what happens when the EU's own VAT number checker can't answer", which needs no new row.

Copying: I compared the post's sentences on the reverse charge, OSS deadlines, records and VIES with the fetched Stripe, OSS portal and Your Europe text. They are paraphrased, and the direct quotes (OSS scheme wording, Stripe "from your first sale", HMRC "regardless of their value ...") are under 25 words, attributed and linked.

Links: the three /tools/business/vat-calculator pages return 200 live; both internal posts exist (merchant-of-record-fees, eu-e-invoicing-2026-small-saas).

## Editor

I read it as a non-EU SaaS founder deciding whether to register for OSS or use a merchant of record.
- The new angle is real: the two worked examples priced with fee formulas that can be rerun, the population-weighted rate from Eurostat, and our own VIES poll. None of the sources has these. It isn't generic, and it draws on 7+ publishers (Revenue, Commission/Your Europe/OSS portal, EUR-Lex, HMRC, Eurostat, Stripe, Paddle).
- Changed: (0) the fee table and the Example A verdict (rows 38, 40): fees are now on what the card is charged, so for consumers the MoR is about level with Stripe + Tax Basic, not $31 a year dearer; the threshold table says "€10,000 or less" to match the body; the $9 column notes Paddle's under-$10 custom pricing; (1) the intro now claims only what the poll showed ("what happens when the checker can't answer", not "how often it is down"); (2) OSS currency: "normally the euro"; (3) the €100,000 relief: "no more than ... a year", matching Art. 24b.
- Public copy: neutral, and there's no funnel. Paddle and Stripe are named as payment providers the reader evaluates, as in the published MoR post. It doesn't mention any BufferMint product that isn't public, and the free VAT calculators linked are relevant to the reader.
- Dates: the post is dated 2026-11-23 (the owner's answer, option a). Its "as of November 2026", "read 21 November 2026" and "October 2026" readings are all true on that date. The "not tax advice" line is there.
- Kept: the Irish Revenue link with "goods" in its URL. The page's title covers goods and services and it holds the B2B services text (row 3).
