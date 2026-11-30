# Fact-check: gst-export-of-services-saas-india

Review lane t-20261123-blog-post-review, 2026-11-30, a fresh session that didn't write the post. I read content-factcheck.json first: its 18 blockers are our own figures (13) and repeats of facts sourced earlier in the post (5), as edit.md says; each is checked below. I fetched every URL today (2026-11-30) and searched the text for the quoted words. I reran `gst-math.py` and `test_gst_math.py` (ok) and the Frankfurter rate URL (`{"date":"2026-11-27","rates":{"INR":93.0}}`). taxinformation.cbic.gov.in still fails TLS (incomplete certificate chain) for our fetchers, as the writer found; rows 22, 23, 26 and 32–34 are checked against the cggst.com annotated reprints of rules 96A and 46, whose text and footnotes cite the notifications. The link to CBIC is the official page, so it stays. Copying check: 9-word shingles of the post against every source text; the only overlaps are the quoted rule 46 endorsement (statutory wording an invoice must carry, 24 words), Paddle's quoted "don't need to register for GST", a menu path and a page title.

| # | Verdict | Evidence |
|---|---|---|
| 1 | verified | Circular 202/14/2023: "any supply of services needs to fulfill five conditions for it to qualify as export of services"; refunds flyer: zero-rated supplies, export under Bond/LUT or on payment of IGST |
| 2 | verified | Aggregate turnover flyer: includes "exports of goods or services or both"; "exemption threshold of Rs. 20 Lakhs [Rs. 10 Lakhs in case of special category States except J & K]"; Notification 10/2017-IT: "not exceeding an amount of twenty lakh rupees" |
| 3 | verified | GST portal FAQ: select the financial year; status "Expired at the end of the respective FY". Refunds flyer: "export on payment of integrated tax and claim refund". India Briefing: "standard GST rate for SaaS and cloud services is 18 percent" |
| 4 | verified | Circular reproduces s.2(6)(i)–(v) word for word; the post's five items match, including "convertible foreign exchange or in Indian rupees wherever permitted by the Reserve Bank of India" and "not merely establishments of a distinct person" |
| 5 | verified | Stripe docs: "The customer's name / The billing address / A description of the service to export. You must provide this information to prevent the payment from failing." |
| 6 | verified | Stripe docs: "Stripe pays out to you in INR the funds collected from domestic and international payments" |
| 7 | verified | Stripe docs: presentment in 135+ currencies; "presenting your international payments in your customer's local currency" |
| 8 | fixed | Paddle help: "we act as the seller to them"; sale to Paddle "will be B2B and most likely cross-border". The table said flatly that Paddle is "a company outside India"; now "in most cases a company outside India (Paddle calls the sale B2B and usually cross-border)", matching the source |
| 9 | verified | GST Consultancy: "intermediary services fall to the default in Section 13(2) — the location of the recipient" |
| 10 | verified | GST Consultancy (14 Aug 2026): omitted by "section 157 of the Finance Act, 2026, which received Presidential assent on 30 March 2026", recommendation of the 56th Council meeting "held on 3 September 2025"; LKS (10 Sep 2025, updated 28 Jan 2026): the 56th meeting recommended the amendment of s.13(8)(b). In force from assent: GST Consultancy says s.157 is not among the sections s.1(2) starts on 1 April 2026 and has no commencement provision of its own, so it runs from assent (General Clauses Act s.5). Source name made consistent: "LKS Attorneys" is Lakshmikumaran & Sridharan, the same firm as row 24, now named the same way in the text and Sources |
| 11 | verified | Aggregate turnover flyer, words as quoted |
| 12 | fixed | Notification 10/2017-IT (GSTZen copy): inter-State taxable services, aggregate turnover "not exceeding an amount of twenty lakh rupees in a financial year", ten lakh in special category States other than J&K. The post said exports are inter-state supplies ("which is how exports are treated"); true under IGST s.7(5)(a) but in no source read. Reworded: the flyer ties the ₹20 lakh exemption to aggregate turnover, and the notification sets it for inter-state services |
| 13 | verified | Frankfurter rerun today: INR 93.0 on 2026-11-27 (ECB); matches the saved JSON |
| 14 | verified | gst-math.py rerun: ₹20,00,000 / 93 = $21,505 a year, $1,792 MRR, 61.8 customers at $29 |
| 15 | verified | Paddle India page: "With Paddle, you don't need to register for GST, sales tax or VAT" |
| 16 | verified | Refunds flyer: "either he can export under Bond/LUT and claim refund of accumulated Input Tax Credit; or he may export on payment of integrated tax and claim refund" |
| 17 | verified | RSM India: s.16 amended w.e.f. 1 October 2023 "to withdraw the blanket option"; Notification 05/2023 (26-10-2023): "Goods or services (except few specified) may be exported on payment of integrated tax"; exceptions pan masala, tobacco, mint oils |
| 18 | verified | GST portal FAQ: "Navigate to Services > User Services > Furnish Letter of Undertaking (LUT)"; "select the financial year" |
| 19 | verified | FAQ: "name, address and occupation details of two independent and reliable witnesses"; self-declarations; "sign and file the verification with DSC/EVC" |
| 20 | verified | FAQ: "system will generate ARN and acknowledgement"; "Deemed Approved: ... Tax Official doesn't take any action within 3 working days" |
| 21 | verified | FAQ: "Expired at the end of the respective FY"; India's financial year ends 31 March |
| 22 | verified | Rule 96A(1)(b) (cggst reprint): "fifteen days after the expiry of one year, or the period as allowed under the Foreign Exchange Management Act, 1999 ... including any extension ... whichever is later, from the date of issue of the invoice", with s.50(1) interest |
| 23 | verified | Reprint footnote 4: "Clause (b) substituted by Noti. No. 12/2024–Central Tax, dt. 10-07-2024"; the earlier text said one year (or a further period the Commissioner allows) |
| 24 | verified | Lakshmikumaran & Sridharan (18 Nov 2025): RBI amendment of 13 November 2025, w.e.f. 14 November; "timeline of 9 months ... has been increased to 15 months"; "exporters of goods, services or software" |
| 25 | verified | gst-math.py rerun: $4,800 × 93 = ₹4,46,400; × 18% = ₹80,352 |
| 26 | verified | Rule 96A(3): export under bond or LUT "shall be withdrawn forthwith"; (4): "restored immediately when the registered person pays the amount due" |
| 27 | verified | gst-math.py rerun: 360 × $29 = $10,440 = ₹9,70,920 |
| 28 | verified | gst-math.py rerun: ₹1,74,766; ₹1.75 lakh rounded (asserted in test_gst_math.py) |
| 29 | verified | Refunds flyer: "provisional refund would be paid within 7 days after giving the acknowledgement. The acknowledgement of refund application is normally issued within a period of 15 days" |
| 30 | verified | gst-math.py rerun: 90% = ₹1,57,289, balance ₹17,477 |
| 31 | verified | Refunds flyer: "not refunded within 60 days of the date of receipt of application, interest at the rate of 6%" |
| 32 | verified | Rule 46 third proviso (cggst reprint): both endorsements, the LUT one word for word as the post's block quote, and "ON PAYMENT OF INTEGRATED TAX" |
| 33 | verified | Reprint footnote 8: third proviso "substituted by Noti. No. 17/2017–Central Tax, dt. 27-07-2017"; the earlier text is "SUPPLY MEANT FOR EXPORT UNDER BOND OR LETTER OF UNDERTAKING WITHOUT PAYMENT OF INTEGRATED TAX", without the SEZ words |
| 34 | verified | Rule 46: "in lieu of the details specified in clause (e) ... (i) name and address of the recipient; (ii) address of delivery; and (iii) name of the country of destination" |
| 35 | verified | buffermint-tools src/everyday/invoice-generator.html: currency select filled from `Intl.supportedValuesOf('currency')` ("every ISO 4217 currency the browser knows") and a "Notes / payment details" field; /tools/everyday/invoice-generator/, /tools/business/gst-calculator-india/ and /tools/business/income-tax-calculator-india/ all answer 200 live today |
| 36 | verified | Stripe support page (read through a fetcher; the page is script-rendered): Indian users processing international transactions get a "payment advice" emailed by Standard Chartered Bank; present it to your bank to obtain a FIRC, which "is issued by the authorized Indian bank of the beneficiary" |
| 37 | verified | ICICI FAQ: "After June 20, 2016 no physical FIRC will be issued for exports related remittances"; e-FIRC "issued in EDPMS after the Inward Remittance (IRM) has been uploaded", "if requested by the exporter" |
| 38 | verified | Razorpay (18 Sep 2025): "e-FIRA stands for Electronic Foreign Inward Remittance Advice", "issued by your bank (an Authorised Dealer or AD Bank)" |
| 39 | verified | Stripe docs: "A Stripe account can only have a single transaction purpose code" |
| 40 | verified | Stripe docs: "Stripe is available by invite only in India"; "must be a registered Indian business (sole proprietorship, limited liability partnership, or company). The Stripe business can't be an individual." |
| 41 | verified | India Briefing: 18% standard rate for SaaS; a recipient in India fails s.2(6)(ii) (circular) |
| 42 | verified | gst-math.py rerun: $4.42 inside, keep $24.58, $34.22 on top |
| 43 | verified | gst-math.py rerun: ₹16,456 a month, ₹1,97,475 a year, $2,123 |
| 44 | verified | Paddle help: "we act as the seller to them"; Paddle collects and remits the tax |
| 45 | verified | Refunds flyer: "export under Bond/LUT and claim refund of accumulated Input Tax Credit" |
| 46 | verified | gst-math.py rerun: $4.42 (18/118 of $29) and $5.22 (18% of $29); interest per s.50(1) as in rule 96A |

Missing claims looked for: "Card subscriptions are paid at once", "A customer with an Indian billing address paying on a foreign card is still in India" and "Sort your Stripe exports by billing country, not by card country" are the post's reasoning from rows 2–5 and the s.13(2) recipient-location rule (row 9), and read as advice, not as facts from a source; Stripe's own rule ties its export fields to non-India-issued cards, which is why the advice matters. The "about three weeks" cash timing follows from rows 29 (15 + 7 days).

## Editor

I read it as a solo founder in India selling a $29 SaaS mostly abroad through Stripe or Paddle.
- The new angle is real: the ₹20 lakh threshold turned into customers and MRR, the monthly IGST an LUT keeps in the account (with the 90%/10% refund timing), the GST inside a $29 price for Indian customers, the five s.2(6) conditions mapped to what Stripe and Paddle give you, and two dated corrections older guides miss (rule 96A's FEMA link of July 2024 with RBI's 15 months from November 2025; the July 2017 rule 46 wording). No source has these together; 15 publishers (CBIC, GST portal, GSTZen, RSM, Lakshmikumaran & Sridharan, GST Consultancy, Razorpay, India Briefing, Stripe, Paddle, ICICI, Frankfurter/ECB, cggst for the rule texts). It isn't generic.
- Changed: (1) the threshold sentence no longer asserts, unsourced, that exports are inter-state supplies (row 12); (2) the Paddle table cell now says "in most cases" outside India, as Paddle's own page does (row 8), and the place-of-supply cell "usually outside India" to match; the Paddle payout cell now asks the reader to confirm with the bank that it arrives as a foreign inward remittance (no Paddle page we read says how it pays Indian sellers); (3) "LKS Attorneys" renamed Lakshmikumaran & Sridharan, the same firm the post cites for the RBI change, so the reader isn't shown one firm as two.
- Kept: Stripe and Paddle are named as payment providers the reader chooses between, as in the published MoR and EU VAT posts; they aren't products like ours. The "not tax advice / your chartered accountant has the final word" line stays once.
- Public copy: neutral; no funnel; only public /tools pages are linked (all three answer 200 live) and two published posts.
- Dates: dated 2026-11-30, "as of November 2026", every source "Read 30 November 2026", the rate from 27 November 2026 (the latest ECB day before the post); all true on the publish date.
