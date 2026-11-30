---
featured_image: assets/img/uploads/gst-export-of-services-saas-india-cover-ebcf39-1200.jpeg
featured_thumbnail: assets/img/uploads/gst-export-of-services-saas-india-cover-ebcf39-600.jpeg
title: "GST on export of services: LUT, invoices and FIRC for a SaaS"
seo_description: "GST on export of services from India, worked through for a SaaS: the five conditions, the LUT, the invoice wording, payment proof and the numbers."
keyword: gst on export of services
author: Rishabh Pandey
show_meta: true
section: postContent
published: true
date: 2026-11-30
extends: _layouts.post
---

GST on export of services from India is 0% when five conditions hold ([CBIC Circular 202/14/2023](https://gstcouncil.gov.in/sites/default/files/2024-06/circular-no-202-14-2023.pdf)). Zero-rated is not the same as outside GST, though. If your SaaS is run from India and most customers pay from abroad, three things still apply. You register for GST once your turnover passes ₹20 lakh, and exports count toward it ([CBIC](https://gstcouncil.gov.in/sites/default/files/e-version-gst-flyers/Aggregate%20Turnover..pdf)). You file a Letter of Undertaking (LUT) every financial year so you don't have to pay 18% first and claim it back ([CBIC, Refunds in GST](https://www.gstcouncil.gov.in/sites/default/files/e-version-gst-flyers/refund-in-gst.pdf)). And each invoice carries a set wording and keeps proof that the money came from abroad.

The rules are on the government's pages. What we couldn't find was the arithmetic for one small SaaS: how many customers before you must register, how much cash an LUT keeps free, and what your Indian customers cost you. So we worked through one made-up business with real rates. Along the way we found two details that older guides get wrong: the deadline for getting paid under an LUT, and the invoice wording.

Everything below is as of November 2026, and none of it is tax advice for your situation. Your chartered accountant has the final word.

## GST on export of services: the five conditions, and what proves each

The IGST Act defines an export of services in section 2(6). CBIC reproduced it in full in [Circular 202/14/2023](https://gstcouncil.gov.in/sites/default/files/2024-06/circular-no-202-14-2023.pdf). All five conditions must hold:

1. The supplier is located in India.
2. The recipient is located outside India.
3. The place of supply is outside India.
4. You are paid in convertible foreign exchange, or in rupees where the Reserve Bank of India permits it.
5. You and the customer aren't just two establishments of the same business, such as your own US branch.

For a SaaS, conditions 2 to 4 are the ones you have to prove, customer by customer. Here is what your payment provider gives you for each, from [Stripe's India export docs](https://docs.stripe.com/india-accept-international-payments) and [Paddle's tax help page](https://www.paddle.com/help/sell/tax/how-paddle-handles-vat-on-your-behalf):

| Condition | Selling yourself through Stripe | Selling through Paddle (merchant of record) |
|---|---|---|
| Recipient outside India | Stripe requires each international customer's name and billing address, or the payment fails. Keep them | Your one customer is Paddle, in most cases a company outside India (Paddle calls the sale B2B and usually cross-border) |
| Place of supply outside India | The same billing address. Under the default rule it is where the recipient is | Where Paddle is, usually outside India |
| Paid in foreign exchange | Card charged in the customer's currency, paid out to you in rupees, with a bank payment advice | Paddle's payout and your bank's record of it as a foreign inward remittance (ask your bank to confirm it is one) |
| Not your own branch | Not an issue for outside customers | Not an issue |

Stripe's requirement is a useful accident. The name and billing address it insists on for every export payment are exactly the location evidence you'd want if an officer asks where your recipient is. Store them with the invoice.

The Finance Act 2026 removed a special rule, section 13(8)(b), that had kept "intermediary" services out of exports. The GST Council recommended it in September 2025 ([Lakshmikumaran & Sridharan](https://www.lkslaw.com/insights/articles/intermediary-services-exporters-relief-from-artificial-deeming-provisions)), and since the Act's assent on 30 March 2026 intermediaries too fall under the default rule, the recipient's location ([GST Consultancy](https://gstconsultancy.com/blog/intermediary-services-gst-export-13-8-b-omitted)). It shouldn't affect a SaaS selling its own software, but it matters if you also earn commissions from a foreign partner.

## When you have to register: about 62 customers at $29

Exports are zero-rated, not outside GST. They count in your aggregate turnover, which CBIC's own flyer defines to include "exports of goods or services or both" ([CBIC, Aggregate Turnover in GST](https://gstcouncil.gov.in/sites/default/files/e-version-gst-flyers/Aggregate%20Turnover..pdf)). The same flyer ties the exemption from registering to that turnover: up to ₹20 lakh a year, less in some special category states. For suppliers of inter-state services the ₹20 lakh comes from [Notification 10/2017-Integrated Tax](https://gstzen.in/a/integrated-tax-notification-102017-seeks-to-exempt-persons-making-inter-state-supplies-of-taxable-services-from-registration-under-section-232.html).

At the ECB reference rate on 27 November 2026, $1 was ₹93.00 ([Frankfurter, ECB data](https://api.frankfurter.dev/v1/2026-11-27?base=USD&symbols=INR)). ₹20 lakh is then $21,505 a year, or $1,792 of monthly recurring revenue. On a $29 plan that is about 62 customers paying all year.

Paddle's India page says that with Paddle you "don't need to register for GST" ([Paddle](https://www.paddle.com/billing/india)). That's about your customers' taxes, which Paddle collects as the seller. It doesn't change your own turnover. What you earn from Paddle is still your export, and it still counts toward ₹20 lakh.

You can check any amount against the threshold or the rate with our [GST calculator for India](/tools/business/gst-calculator-india/).

## The LUT: file it every financial year, before the first export

A registered exporter has two ways to keep exports at zero ([CBIC, Refunds in GST](https://www.gstcouncil.gov.in/sites/default/files/e-version-gst-flyers/refund-in-gst.pdf)):

- **Under an LUT:** you charge no IGST on exports, and can claim back the GST you paid on your own costs (input tax credit).
- **On payment of IGST:** you pay 18% on each export and claim it back as a refund.

The second route was narrowed in October 2023, but a notification keeps it open for almost everything, services included ([RSM India](https://www.rsm.global/india/sites/default/files/media/documents/RSM%20India%20Newsflash%20-%20Major%20changes%20under%20IGST%20Act%2C%202017%20effective%20from%201%20October%202023.pdf)). For a SaaS the LUT is the better choice, for the cash-flow reason below.

It's an online form on the GST portal ([GST portal FAQ on RFD-11](https://tutorial.gst.gov.in/userguide/refund/Furnishing_of_Letter_of_Undertaking_for_Export_of_Goods_or_Services.htm)):

- Go to Services > User Services > Furnish Letter of Undertaking (LUT), and pick the financial year.
- Give the names, addresses and occupations of two independent witnesses, tick the declarations and sign with a DSC or EVC.
- You get an acknowledgement at once. If no officer acts within 3 working days, the LUT is deemed approved.
- It expires at the end of the financial year, 31 March, so file the next one before your first April invoice.

The LUT is a promise. Rule 96A binds you to pay the tax, with interest, if a customer's payment hasn't arrived in time. The tax is due 15 days after the later of one year or the period allowed under FEMA, counted from the invoice date ([CBIC, rule 96A](https://taxinformation.cbic.gov.in/content/html/tax_repository/gst/rules/cgst_rules/active/chapter10/rule96a_v1.00.html)). Older guides still say "one year". The FEMA link was added in July 2024, and in November 2025 the RBI raised the FEMA period for export proceeds from 9 to 15 months ([Lakshmikumaran & Sridharan](https://www.lkslaw.com/insights/news/rbi-relaxes-timeline-for-export-realisation-and-for-shipment-against-advance-payments)).

Card subscriptions are paid at once, so this mostly bites on B2B invoices. Say a $4,800 annual invoice stays unpaid: that's ₹4,46,400, and the IGST due on it is ₹80,352 plus interest. If you don't pay it, the right to export under the LUT is withdrawn until you do.

## Without an LUT, 18% of your exports sits with the government

Take a made-up SaaS with 400 subscribers at $29 a month: 360 abroad and 40 in India. Its exports are $10,440 a month, ₹9,70,920 at ₹93.

Without an LUT, it pays 18% IGST on that, ₹1,74,766, with each month's return, then files a refund claim. The law sets the pace ([CBIC, Refunds in GST](https://www.gstcouncil.gov.in/sites/default/files/e-version-gst-flyers/refund-in-gst.pdf)). The acknowledgement normally comes within 15 days. A provisional refund of 90%, ₹1,57,289 here, is due within 7 days after it; the last ₹17,477 waits for the final order. The government owes interest at 6% only once 60 days have passed from the application ([same flyer](https://www.gstcouncil.gov.in/sites/default/files/e-version-gst-flyers/refund-in-gst.pdf)).

So even when everything works, a month's ₹1.75 lakh leaves your account with the return, most of it comes back about three weeks after the claim, and the rest later. That repeats every month, with a refund claim each time. With an LUT the same month costs nothing. We used ₹93 to the dollar; at another rate, every rupee figure here moves with it.

## What the export invoice must say

Rule 46 sets the wording ([CBIC, rule 46](https://taxinformation.cbic.gov.in/content/html/tax_repository/gst/rules/cgst_rules/active/chapter6/rule46_v1.00.html)). Under an LUT, the current text is:

> SUPPLY MEANT FOR EXPORT/SUPPLY TO SEZ UNIT OR SEZ DEVELOPER FOR AUTHORISED OPERATIONS UNDER BOND OR LETTER OF UNDERTAKING WITHOUT PAYMENT OF INTEGRATED TAX

Older guides and invoice templates print a shorter form, "supply meant for export under bond or letter of undertaking without payment of integrated tax". That was the original 2017 wording. It was replaced in July 2017, when SEZ supplies were added. If you pay IGST, the endorsement ends "ON PAYMENT OF INTEGRATED TAX" instead.

In place of a buyer's GSTIN, the invoice gives the recipient's name and address, the address of delivery and the name of the country of destination. A SaaS delivers nothing physical, so the billing address is the natural one to give. Then the usual items: your GSTIN, an invoice number and date, the service, the amount, and 0 IGST.

If your billing system can't add a line of text, our free [invoice generator](/tools/everyday/invoice-generator/) takes any currency and a notes field for the endorsement.

## Payment proof: Stripe's payment advice and your bank's e-FIRC

Condition 4 needs proof that foreign currency came in. For Indian users who take international payments, Standard Chartered Bank emails a payment advice for the export payouts; Stripe says to take it to your bank to get a Foreign Inward Remittance Certificate ([Stripe support](https://support.stripe.com/questions/firc-payment-advice-for-international-transactions-in-india)). Stripe doesn't issue the certificate itself.

Don't expect a paper certificate. ICICI, for example, stopped physical FIRCs for export remittances after 20 June 2016 and issues an electronic one (e-FIRC) in the RBI's export data system, on the exporter's request ([ICICI Bank FAQ](https://www.icici.bank.in/business-banking/faq/trade-service/foreign-inward-remittance-certificate)). You'll also see it called an e-FIRA, an electronic foreign inward remittance advice, issued by your bank ([Razorpay](https://razorpay.com/blog/e-fira/)). Whatever the name, keep one for every payout, matched to the invoices it pays.

On Stripe, choose the transaction purpose code closest to your product when you opt in to exports; an account can have only one. Stripe in India is invite-only, and exports need a registered sole proprietorship, LLP or company, not an individual account ([Stripe docs](https://docs.stripe.com/india-accept-international-payments)).

## Your Indian customers aren't exports: $4.42 of every $29

The 40 customers in India fail conditions 2 and 3, so each is an ordinary domestic sale at 18% GST ([India Briefing](https://www.india-briefing.com/news/gst-compliance-for-saas-and-cloud-computing-in-india-explained-39021.html)).

If your $29 price includes GST, the tax inside each charge is $4.42 and you keep $24.58. To keep $29 you'd charge $34.22. For our 40 customers, the GST inside a $29 price comes to ₹16,456 a month, ₹1,97,475 (about $2,123) a year.

Each charge you file as an export by mistake costs you at least $4.42, and $5.22 if the $29 is taken as the price before tax, plus interest. A customer with an Indian billing address paying on a foreign card is still in India. Sort your Stripe exports by billing country, not by card country.

## With Paddle, your only customer is Paddle

Paddle sells to the end customer and buys from you, in a sale it describes as business to business and usually cross-border ([Paddle](https://www.paddle.com/help/sell/tax/how-paddle-handles-vat-on-your-behalf)). Our [merchant of record fee comparison](/articles/merchant-of-record-fees) has what that costs per sale. For GST in India, it changes three things:

- **What moves off your books:** your customers in India. Paddle is their seller, so the ₹1,97,475 a year in our example is no longer yours to charge and file.
- **What gets simpler:** one recipient, one country, one payout stream. You keep one record per Paddle payout, not one per customer.
- **What stays:** registration past ₹20 lakh, the LUT every year, the invoice to Paddle with the endorsement, the payment proof, and your GST returns. Our post on [EU VAT for digital services](/articles/eu-vat-digital-services-saas) covers the other side of the same choice, for your EU customers.

Your income tax is separate from all of this. Our [income tax calculator for India](/tools/business/income-tax-calculator-india/) gives a first estimate.

## Checklist for a SaaS exporting from India

1. Track your turnover in rupees, exports included. Register when it passes ₹20 lakh (less in some special category states).
2. File the LUT (RFD-11) on the GST portal before your first export, and again before April each year.
3. Put the rule 46 endorsement, the customer's name, address and country on every export invoice, with 0 IGST.
4. Keep each customer's billing address, as Stripe requires, with the invoice.
5. Keep the payment advice and your bank's e-FIRC for each payout, matched to invoices.
6. Charge 18% GST to customers in India, and don't file them as exports.
7. Chase unpaid B2B invoices well inside 15 months, or you pay the IGST yourself.
8. Under an LUT you can claim back, as a refund, the GST you paid on your own costs. Ask your chartered accountant whether it's worth the claim.

## Sources

- CBIC, [Circular 202/14/2023-GST](https://gstcouncil.gov.in/sites/default/files/2024-06/circular-no-202-14-2023.pdf), 27 October 2023: the five conditions of IGST Act s.2(6). Read 30 November 2026.
- CBIC, [CGST Rules, rule 96A](https://taxinformation.cbic.gov.in/content/html/tax_repository/gst/rules/cgst_rules/active/chapter10/rule96a_v1.00.html) and [rule 46](https://taxinformation.cbic.gov.in/content/html/tax_repository/gst/rules/cgst_rules/active/chapter6/rule46_v1.00.html), as amended. Read 30 November 2026.
- GST portal, [FAQ on furnishing a Letter of Undertaking (RFD-11)](https://tutorial.gst.gov.in/userguide/refund/Furnishing_of_Letter_of_Undertaking_for_Export_of_Goods_or_Services.htm). Read 30 November 2026.
- CBIC, [Refunds in GST](https://www.gstcouncil.gov.in/sites/default/files/e-version-gst-flyers/refund-in-gst.pdf) and [Aggregate Turnover in GST](https://gstcouncil.gov.in/sites/default/files/e-version-gst-flyers/Aggregate%20Turnover..pdf) (taxpayer flyers). Read 30 November 2026.
- [Notification 10/2017-Integrated Tax](https://gstzen.in/a/integrated-tax-notification-102017-seeks-to-exempt-persons-making-inter-state-supplies-of-taxable-services-from-registration-under-section-232.html) (copy at GSTZen). Read 30 November 2026.
- RSM India, [Major changes under the IGST Act effective 1 October 2023](https://www.rsm.global/india/sites/default/files/media/documents/RSM%20India%20Newsflash%20-%20Major%20changes%20under%20IGST%20Act%2C%202017%20effective%20from%201%20October%202023.pdf). Read 30 November 2026.
- Lakshmikumaran & Sridharan, [RBI relaxes timeline for export realisation](https://www.lkslaw.com/insights/news/rbi-relaxes-timeline-for-export-realisation-and-for-shipment-against-advance-payments), November 2025. Read 30 November 2026.
- GST Consultancy, [Intermediary services after 13(8)(b)](https://gstconsultancy.com/blog/intermediary-services-gst-export-13-8-b-omitted), 14 August 2026, and Lakshmikumaran & Sridharan, [Intermediary services: exporters' relief](https://www.lkslaw.com/insights/articles/intermediary-services-exporters-relief-from-artificial-deeming-provisions), updated 28 January 2026. Read 30 November 2026.
- Razorpay, [What is e-FIRA](https://razorpay.com/blog/e-fira/), 18 September 2025. Read 30 November 2026.
- India Briefing, [GST compliance for SaaS and cloud computing in India](https://www.india-briefing.com/news/gst-compliance-for-saas-and-cloud-computing-in-india-explained-39021.html), 1 August 2025. Read 30 November 2026.
- Stripe, [Accept international payments from India](https://docs.stripe.com/india-accept-international-payments) and [FIRC/payment advice for international transactions in India](https://support.stripe.com/questions/firc-payment-advice-for-international-transactions-in-india). Read 30 November 2026.
- Paddle, [How Paddle handles VAT on your behalf](https://www.paddle.com/help/sell/tax/how-paddle-handles-vat-on-your-behalf) and [Paddle for India](https://www.paddle.com/billing/india). Read 30 November 2026.
- ICICI Bank, [Foreign Inward Remittance Certificate FAQ](https://www.icici.bank.in/business-banking/faq/trade-service/foreign-inward-remittance-certificate). Read 30 November 2026.
- Frankfurter, [USD to INR on 27 November 2026](https://api.frankfurter.dev/v1/2026-11-27?base=USD&symbols=INR) (European Central Bank reference rate). Fetched 30 November 2026.
