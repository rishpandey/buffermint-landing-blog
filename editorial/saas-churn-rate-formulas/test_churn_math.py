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
    expect(f"renewals fail on day {cm.FIRST_FAILURE}")
    expect(f"run out on day {cm.FIRST_FAILURE + cm.RETRY_DAYS}")
    # the failed cards are short of Baremetrics' 30 days at the window's end, and cross it 9 days after it
    days = cm.delinquent_days(cm.FIRST_FAILURE)
    assert days <= cm.BAREMETRICS_DELINQUENT
    expect(f"delinquent for {days} days at the end of the window, short of 30")
    after = cm.BAREMETRICS_DELINQUENT + 1 - days  # days past the window until it is more than 30 days late
    assert after == 9
    expect("nine days after this window ends")


def test_distinct_subscribers():
    # a subscriber who churns twice in the window counts once in Stripe's numerator
    cs = cm.build()
    cs[0]["events"] += [(25, "reactivate", 19), (28, "cancel", None)]
    assert cm.stripe_subscriber(cs) == (19, 230)
    # ...and every other formula treats them by their state at the end of the window: still gone
    assert cm.textbook(cs) == (13, 200)
    assert cm.chartmogul_standard(cs) == (10, 200)
    assert cm.baremetrics_user(cs) == (14, 200)
    assert cm.chartmogul_gross_mrr(cs) == (460, 5000)
    assert cm.baremetrics_revenue(cs) == (536, 5000)


def test_baremetrics_delinquency():
    cs = cm.build()
    failed = [c for c in cs if cm.unpaid_since(c) is not None]
    assert len(failed) == 3 and cm.baremetrics_user(cs) == (14, 200)
    # a renewal that failed 35 days before the window's end counts as cancelled...
    failed[0]["events"] = [(-5, "failed", None)]
    assert cm.baremetrics_user(cs) == (15, 200)
    # ...unless the customer paid since
    failed[0]["events"].append((2, "paid", None))
    assert cm.baremetrics_user(cs) == (14, 200)
    # an empty data set is not replaced by the default month
    assert all(pair == (0, 0) for _, pair in cm.table([]))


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
    expect("Read literally, Baremetrics' revenue churn counts their $76 of MRR as lost")
    expect("\"Subscribed & Churned\" movement")


def test_growth_table():
    want = {0: ("7.50%", "5.00%", "5.00%"), 30: ("8.26%", "5.00%", "7.00%"),
            100: ("9.33%", "5.00%", "11.50%"), 200: ("10.50%", "5.00%", "18.50%")}
    for n, s, c, b in cm.growth():
        got = (f"{s:.2f}%", f"{c:.2f}%", f"{b:.2f}%")
        assert got == want[n], (n, got)
        expect(f"| {n} | {got[0]} | {got[1]} | {got[2]} |")
    # "nearly four times ChartMogul's figure" at 200 new customers
    _, _, c200, b200 = cm.growth((200,))[0]
    assert 3.5 < b200 / c200 < 4
    expect("nearly four times ChartMogul's figure")
    s0, s200 = cm.growth((0,))[0][1], cm.growth((200,))[0][1]
    expect(f"push it up, from {s0:.2f}% to {s200:.2f}% across the table")


def test_ltv_and_benchmarks():
    cs = cm.build()
    rows = dict(cm.table(cs))
    low, high = cm.pct(rows["ChartMogul Standard"]), cm.pct(rows["Stripe Billing"])
    lo_ltv, hi_ltv = cm.ltv(low, cs), cm.ltv(high, cs)
    assert round(lo_ltv) == 500 and round(hi_ltv) == 303
    expect(f"ARPU is $5,000 ÷ 200 = ${cm.start_mrr(cs) / len(cm.starting(cs)):.0f}")
    expect(f"LTV of **${lo_ltv:,.0f}**")
    expect(f"it's **${hi_ltv:,.0f}**")
    assert 0.38 < 1 - hi_ltv / lo_ltv < 0.42
    expect("by about 40%")
    assert 1 - low / high > 1 / 3
    expect("by more than a third overnight")
    expect(f"between keeping {cm.yearly(low):.0f}% of your customers and keeping {cm.yearly(high):.1f}%")
    expect(f"A steady 5% a month leaves {cm.yearly(low):.0f}% of a cohort after 12 months; 8.26% leaves {cm.yearly(high):.1f}%")
    expect(f"came out at **{low:.2f}%** churn by ChartMogul's formula and **{high:.2f}%** by Stripe's")
    assert f"{cm.implied_monthly(91):.2f}%" == "0.78%"
    expect("about 0.78% of revenue lost a month")


def test_edge_cases():
    """The script stays right for other months a reader might try."""
    cs = cm.build()
    # a $49 customer who downgrades and then cancels is $49 of churn, not $49 + $30 contraction
    down = next(c for c in cs if c["start"] == 49 and any(e[1] == "price" for e in c["events"]))
    down["events"].append((29, "cancel", None))
    churn, base = cm.chartmogul_gross_mrr(cs)
    assert (churn, base) == (460 - 30 + 49, 5000)
    # a 49 -> 19 -> 49 customer nets to no contraction
    cs = cm.build()
    down = next(c for c in cs if c["start"] == 49 and any(e[1] == "price" for e in c["events"]))
    down["events"].append((29, "price", 49))
    assert cm.chartmogul_gross_mrr(cs) == (460 - 30, 5000)
    # a renewal more than 30 days delinquent is lost revenue in Baremetrics, as it is a lost customer
    cs = cm.build()
    failed = [c for c in cs if cm.unpaid_since(c) is not None]
    failed[0]["events"] = [(-5, "failed", None)]
    assert cm.baremetrics_user(cs) == (15, 200) and cm.baremetrics_revenue(cs) == (536 + 19, 5000)
    # the daily formula skips a cancel-and-come-back on the same day
    cs = cm.build()
    base = cm.chartmogul_daily(cs)
    quiet = next(c for c in cs if c["start"] == 19 and not c["events"])
    quiet["events"] = [(12, "cancel", None), (12, "reactivate", 19)]
    assert cm.chartmogul_daily(cs) == base


def test_late_failure():
    """A renewal failing late in the month is still being retried at the window's end: not churn yet anywhere."""
    old = cm.FIRST_FAILURE
    try:
        cm.FIRST_FAILURE = 20  # retries would end on day 34, after the window
        cs = cm.build()
        assert cm.stripe_subscriber(cs) == (16, 230)
        assert cm.textbook(cs) == (10, 200)
    finally:
        cm.FIRST_FAILURE = old


if __name__ == "__main__":
    for name, fn in list(globals().items()):
        if name.startswith("test_"):
            fn()
    print("ok")
