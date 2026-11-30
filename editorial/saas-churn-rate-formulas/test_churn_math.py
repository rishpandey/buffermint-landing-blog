"""The numbers the saas-churn-rate-formulas post cites still come out of churn-math.py.
Run: python3 -I -B test_churn_math.py (tests/editorial-scripts.test.mjs runs it in the check)."""
import importlib.util, os

HERE = os.path.dirname(os.path.abspath(__file__))
spec = importlib.util.spec_from_file_location("churn_math", os.path.join(HERE, "churn-math.py"))
cm = importlib.util.module_from_spec(spec); spec.loader.exec_module(cm)
POST = open(os.path.join(HERE, "..", "..", "source", "_posts", "saas-churn-rate-formulas.blade.md"), encoding="utf8").read()


def expect(text):
    assert text in POST, f"the post no longer says {text!r}"


def test_base():
    cs = cm.build()
    assert len(cm.starting(cs)) == 200 and cm.start_mrr(cs) == 5000
    assert sum(c["start"] == 19 for c in cs) == 160 and sum(c["start"] == 49 for c in cs) == 40
    assert sum(c["joined"] is not None for c in cs) == 30
    expect("200 paying customers on monthly plans: 160 on $19 and 40 on $49, which is $5,000 of MRR")


def test_vendor_table():
    cs = cm.build()
    rows = dict(cm.table(cs))
    expected = {
        "Stripe Billing": (19, 230, "8.26%", "35.5%"),
        "Baremetrics, reactivations counted": (16, 200, "8.00%", "36.8%"),
        "Baremetrics, reactivations not counted": (14, 200, "7.00%", "41.9%"),
        "Textbook (Recurly benchmark docs)": (13, 200, "6.50%", "44.6%"),
        "ChartMogul Standard": (10, 200, "5.00%", "54.0%"),
    }
    labels = {
        "Stripe Billing": "Stripe Billing",
        "Baremetrics, reactivations counted": "Baremetrics, comebacks counted",
        "Baremetrics, reactivations not counted": "Baremetrics, comebacks not counted",
        "Textbook (Recurly benchmark docs)": "Textbook",
        "ChartMogul Standard": "ChartMogul Standard",
    }
    for name, (n, d, rate, left) in expected.items():
        assert rows[name] == (n, d), (name, rows[name])
        assert f"{100 * n / d:.2f}%" == rate
        assert f"{cm.yearly(100 * n / d):.1f}%" == left
        row = f"| {labels[name]} | {n} | {d} | "
        assert row in POST, f"no table row {row!r}"
        line = POST[POST.index(row):].split("\n", 1)[0]
        assert rate in line and left in line, line


def test_daily_and_revenue():
    cs = cm.build()
    assert f"{100 * cm.chartmogul_daily(cs):.2f}%" == "7.86%"
    expect("gives a sixth answer: 7.86%")
    assert cm.chartmogul_gross_mrr(cs) == (460, 5000)
    expect("($310 + $150) ÷ $5,000 = 9.20%")
    assert cm.baremetrics_revenue(cs) == (536, 5000)
    expect("$536 ÷ $5,000 = 10.72%")
    expect("the $76 of MRR from the 4 new customers")


def test_growth_table():
    want = {0: ("7.50%", "5.00%", "5.00%"), 30: ("8.26%", "5.00%", "7.00%"),
            100: ("9.33%", "5.00%", "11.50%"), 200: ("10.50%", "5.00%", "18.50%")}
    for n, s, c, b in cm.growth():
        got = (f"{s:.2f}%", f"{c:.2f}%", f"{b:.2f}%")
        assert got == want[n], (n, got)
        expect(f"| {n} | {got[0]} | {got[1]} | {got[2]} |")
    # "nearly four times ChartMogul's figure" at 200 new customers
    assert 3.5 < 18.5 / 5.0 < 4


def test_ltv_and_benchmarks():
    assert round(cm.ltv(5.0)) == 500 and round(cm.ltv(100 * 19 / 230)) == 303
    expect("**$500**")
    expect("**$303**")
    assert 0.38 < 1 - 303 / 500 < 0.42  # "about 40%"
    assert 1 - 5.0 / (100 * 19 / 230) > 1 / 3  # "more than a third"
    assert f"{cm.implied_monthly(91):.2f}%" == "0.78%"
    expect("about 0.78% of revenue lost a month")


if __name__ == "__main__":
    for name, fn in list(globals().items()):
        if name.startswith("test_"):
            fn()
    print("ok")
