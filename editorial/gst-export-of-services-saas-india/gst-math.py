"""Numbers for the gst-export-of-services-saas-india post (BufferMint, 2026-11-30).
Run: python3 -I gst-math.py. Inputs and where they come from:
- USD/INR 93.00: ECB reference rate for 27 Nov 2026, via https://api.frankfurter.dev/v1/2026-11-27?base=USD&symbols=INR
  (saved as frankfurter-usd-inr-2026-11-27.json).
- 18% GST on SaaS (India Briefing, 1 Aug 2025); registration threshold Rs 20 lakh of aggregate turnover, exports
  included (Notification 10/2017-Integrated Tax; CBIC flyer "Aggregate Turnover in GST").
- 90% provisional refund for zero-rated supplies (CBIC flyer "Refunds in GST").
- The example business (400 subscribers at $29 a month, 40 of them in India) is made up for the post, and says so.
"""
import json, os

HERE = os.path.dirname(os.path.abspath(__file__))
RATE = json.load(open(os.path.join(HERE, "frankfurter-usd-inr-2026-11-27.json")))["rates"]["INR"]
GST = 0.18
THRESHOLD_INR = 2_000_000
PRICE = 29
SUBSCRIBERS, IN_INDIA = 400, 40

def inr(usd):
    return usd * RATE

def rupees(x):
    """Indian digit grouping, as Indian readers write rupees: 446400 -> Rs 4,46,400 (shown with the rupee sign)."""
    n = str(round(x))
    head, tail = n[:-3], n[-3:]
    groups = []
    while len(head) > 2:
        groups.insert(0, head[-2:]); head = head[:-2]
    if head:
        groups.insert(0, head)
    return "₹" + ",".join(groups + [tail]) if groups else "₹" + tail

def threshold():
    usd = THRESHOLD_INR / RATE
    return {"usd_year": usd, "mrr": usd / 12, "customers": usd / (PRICE * 12)}

def example():
    abroad = SUBSCRIBERS - IN_INDIA
    export_inr = inr(abroad * PRICE)
    india_inr = inr(IN_INDIA * PRICE)
    igst = export_inr * GST
    inclusive_gst = india_inr * GST / (1 + GST)
    return {
        "abroad": abroad,
        "export_usd": abroad * PRICE,
        "export_inr": export_inr,
        "igst_without_lut": igst,
        "provisional_90": igst * 0.9,
        "balance_10": igst * 0.1,
        "india_inr": india_inr,
        "india_gst_inclusive_month": inclusive_gst,
        "india_gst_inclusive_year": inclusive_gst * 12,
        "india_gst_inclusive_year_usd": inclusive_gst * 12 / RATE,
        "gst_in_29": PRICE * GST / (1 + GST),
        "gst_on_29": PRICE * GST,
        "keep_of_29": PRICE / (1 + GST),
        "price_plus_gst": PRICE * (1 + GST),
    }

def unpaid_invoice(usd=4800):
    return {"inr": inr(usd), "igst": inr(usd) * GST}

def main():
    t, e, u = threshold(), example(), unpaid_invoice()
    print(f"USD/INR {RATE:.2f}")
    print(f"Threshold Rs {THRESHOLD_INR:,} = ${t['usd_year']:,.0f} a year = ${t['mrr']:,.0f} MRR = {t['customers']:.1f} customers at ${PRICE}/month all year")
    print(f"Exports: {e['abroad']} x ${PRICE} = ${e['export_usd']:,}/month = {rupees(e['export_inr'])}")
    print(f"Without an LUT: IGST {rupees(e['igst_without_lut'])}/month; 90% provisional {rupees(e['provisional_90'])}; balance {rupees(e['balance_10'])}")
    print(f"India customers: {rupees(e['india_inr'])}/month; GST inside a $29 price {rupees(e['india_gst_inclusive_month'])}/month, {rupees(e['india_gst_inclusive_year'])}/year (${e['india_gst_inclusive_year_usd']:,.0f})")
    print(f"Per $29 charge: GST inside ${e['gst_in_29']:.2f}, you keep ${e['keep_of_29']:.2f}; GST on top ${e['gst_on_29']:.2f}, price ${e['price_plus_gst']:.2f}")
    print(f"Unpaid $4,800 invoice: {rupees(u['inr'])}, IGST {rupees(u['igst'])} plus interest")

if __name__ == "__main__":
    main()
