"""The numbers the gst-export-of-services-saas-india post cites still come out of gst-math.py.
Run: python3 -I -B test_gst_math.py (tests/editorial-scripts.test.mjs runs it in the check)."""
import importlib.util, os

HERE = os.path.dirname(os.path.abspath(__file__))
spec = importlib.util.spec_from_file_location("gst_math", os.path.join(HERE, "gst-math.py"))
gm = importlib.util.module_from_spec(spec); spec.loader.exec_module(gm)
POST = open(os.path.join(HERE, "..", "..", "source", "_posts", "gst-export-of-services-saas-india.blade.md"), encoding="utf8").read()

rupees = gm.rupees

def test_indian_grouping():
    assert [rupees(x) for x in (17_477, 157_289, 446_400, 2_000_000, 10_000_000, 999)] == \
        ["₹17,477", "₹1,57,289", "₹4,46,400", "₹20,00,000", "₹1,00,00,000", "₹999"]

def expect(text):
    assert text in POST, f"the post no longer says {text!r}"

def test_rate():
    assert gm.RATE == 93.0
    expect("$1 was ₹93.00")

def test_threshold():
    t = gm.threshold()
    expect(f"${t['usd_year']:,.0f} a year")
    expect(f"${t['mrr']:,.0f} of monthly recurring revenue")
    expect(f"about {round(t['customers'])} customers")
    assert 61 < t["customers"] < 62  # "about 62" means the 62nd customer crosses it

def test_example():
    e = gm.example()
    expect(f"${e['export_usd']:,} a month, {rupees(e['export_inr'])}")
    expect(rupees(e["igst_without_lut"]))
    expect(f"90%, {rupees(e['provisional_90'])} here")
    expect(f"the last {rupees(e['balance_10'])}")
    expect(f"{rupees(e['india_gst_inclusive_month'])} a month, {rupees(e['india_gst_inclusive_year'])} (about ${e['india_gst_inclusive_year_usd']:,.0f})")
    expect(f"${e['gst_in_29']:.2f} and you keep ${e['keep_of_29']:.2f}")
    expect(f"you'd charge ${e['price_plus_gst']:.2f}")
    expect(f"${e['gst_in_29']:.2f} of every $29")
    expect(f"at least ${e['gst_in_29']:.2f}, and ${e['gst_on_29']:.2f}")
    # the post's ₹1.75 lakh is the same IGST rounded
    assert round(e["igst_without_lut"] / 100_000, 2) == 1.75
    expect("₹1.75 lakh")

def test_unpaid_invoice():
    u = gm.unpaid_invoice()
    expect(f"that's {rupees(u['inr'])}, and the IGST due on it is {rupees(u['igst'])} plus interest")

if __name__ == "__main__":
    for name, fn in list(globals().items()):
        if name.startswith("test_"):
            fn()
    print("ok")
