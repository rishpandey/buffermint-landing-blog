"""One made-up month of subscription events, run through each vendor's documented churn formula.

The data set is invented (the post says so) and kept small enough to follow by hand: 200 paying customers on
1 November (160 on $19, 40 on $49, so $5,000 MRR), monthly plans only, a 30-day window (days 1-30).
Formulas, as documented (all read November 2026):
- Stripe Billing: churned subscribers in the past 30 days / (active subscribers 30 days ago + new subscribers in those
  30 days); a subscriber whose subscriptions are canceled or `unpaid` has churned.
  https://docs.stripe.com/billing/subscriptions/analytics/glossary
- ChartMogul Standard: (churned - joined and churned - churned and reactivated) / customers at the start; by default a
  past-due subscription stays active until a cancellation arrives.
  https://help.chartmogul.com/hc/en-us/articles/203359321, https://help.chartmogul.com/article/303-handling-past-due-subscriptions
- ChartMogul legacy daily (Shopify) formula: the sum of daily rates, each excluding that day's new customers and
  same-day churn-and-reactivate (accounts from before 15 Aug 2022 only).
- Baremetrics: cancelled customers in the last 30 days / active customers 30 days ago; delinquent for more than 30 days
  counts as cancelled. Revenue churn: MRR lost to downgrades and cancellations / MRR 30 days ago.
  https://help.baremetrics.com/en/articles/5380347-user-and-revenue-churn
- Textbook (Recurly's benchmark docs, Stripe's guides): customers lost / customers at the start, churn that resolves
  within the month not counted. https://docs.recurly.com/docs/subscriber-churn-benchmarks
Run: python3 -I churn-math.py
"""

DAYS = 30
FIRST_FAILURE = 8  # the day the 3 renewals fail
RETRY_DAYS = 14  # Stripe's default for new accounts: up to 8 retries within 2 weeks
BAREMETRICS_DELINQUENT = 30  # Baremetrics: delinquent for more than 30 days counts as cancelled


def build(new_signups=30, new_cancels=4):
    """Customers as dicts: start price (None for new), join day, and dated events."""
    cs = []
    def add(price, joined=None, events=()):
        cs.append({"id": len(cs), "start": price, "joined": joined, "events": list(events)})
    # 10 existing customers cancel for good: 6 on $19, 4 on $49
    for d in (3, 6, 9, 12, 15, 18):
        add(19, events=[(d, "cancel", None)])
    for d in (5, 11, 17, 24):
        add(49, events=[(d, "cancel", None)])
    # 2 existing $19 customers cancel, then come back on the same plan
    add(19, events=[(8, "cancel", None), (14, "reactivate", 19)])
    add(19, events=[(20, "cancel", None), (26, "reactivate", 19)])
    # 3 existing $19 customers whose renewal fails on day 8; Stripe's default retries (up to 8 within 2 weeks for new
    # accounts) run out and mark the subscription unpaid on day 22
    for _ in range(3):
        ev = [(FIRST_FAILURE, "failed", None)]
        if FIRST_FAILURE + RETRY_DAYS <= DAYS:  # still retrying (past_due) at the window's end otherwise
            ev.append((FIRST_FAILURE + RETRY_DAYS, "unpaid", None))
        add(19, events=ev)
    # 5 downgrades $49 -> $19, 3 upgrades $19 -> $49
    for d in (4, 10, 16, 21, 27):
        add(49, events=[(d, "price", 19)])
    for d in (7, 13, 25):
        add(19, events=[(d, "price", 49)])
    # the rest of the base does nothing this month
    while sum(c["start"] == 19 for c in cs) < 160:
        add(19)
    while sum(c["start"] == 49 for c in cs) < 40:
        add(49)
    # new customers, all on $19, spread over the month; the first `new_cancels` leave again 7 days later
    for k in range(new_signups):
        day = 1 + (k * DAYS) // new_signups if new_signups else 1
        ev = [(min(day + 7, DAYS), "cancel", None)] if k < new_cancels else []
        add(None, joined=day, events=ev)
    return cs


def count(cs, kind):
    return sum(1 for c in cs for e in c["events"] if e[1] == kind)


def starting(cs):
    return [c for c in cs if c["start"] is not None]


def start_mrr(cs):
    return sum(c["start"] for c in starting(cs))


def stripe_subscriber(cs):
    # distinct subscribers who churned (canceled or unpaid) in the window
    churned = sum(1 for c in cs if any(e[1] in ("cancel", "unpaid") and e[0] <= DAYS for e in c["events"]))
    new = sum(1 for c in cs if c["joined"] is not None)
    return churned, len(starting(cs)) + new


def ends_cancelled(c):
    """Cancelled at the end of the window: the last cancel or reactivate event is a cancel."""
    last = [e[1] for e in sorted(c["events"]) if e[1] in ("cancel", "reactivate")]
    return bool(last) and last[-1] == "cancel"


def unpaid_since(c):
    """The day a renewal failed if it is still unpaid at the end of the window (no later payment or reactivation), else None."""
    since = None
    for d, kind, _ in sorted(c["events"]):
        if kind == "failed":
            since = d
        elif kind in ("paid", "reactivate"):
            since = None
    return since


def ends_unpaid(c):
    """Marked unpaid inside the window and not paid or reactivated since (a card still being retried isn't lost yet)."""
    state = None
    for d, kind, _ in sorted(c["events"]):
        if d > DAYS:
            break
        if kind == "unpaid":
            state = "unpaid"
        elif kind in ("paid", "reactivate"):
            state = None
    return state == "unpaid"


def chartmogul_standard(cs):
    churned = {c["id"] for c in cs if any(e[1] == "cancel" for e in c["events"])}  # unpaid stays past due by default
    joined_and_churned = {c["id"] for c in cs if c["id"] in churned and c["joined"] is not None}
    reactivated = {c["id"] for c in cs if c["id"] in churned and not ends_cancelled(c)}
    return len(churned - joined_and_churned - reactivated), len(starting(cs))


def chartmogul_daily(cs):
    """Sum over days of (customers lost that day / customers at the start of that day); new customers of that day are
    left out, and only cancellations count as churn (unpaid stays past due)."""
    active = {c["id"] for c in starting(cs)}
    total = 0.0
    for day in range(1, DAYS + 1):
        base = len(active)
        lost = 0
        for c in cs:
            today = {kind for d, kind, _ in c["events"] if d == day}
            # a customer who cancels and comes back on the same day isn't lost that day
            if "cancel" in today and "reactivate" not in today and c["id"] in active:
                lost += 1
        if base:
            total += lost / base
        for c in cs:  # apply the day's changes after measuring it
            if c["joined"] == day:
                active.add(c["id"])
            for d, kind, _ in c["events"]:
                if d == day and kind == "cancel":
                    active.discard(c["id"])
                elif d == day and kind == "reactivate":
                    active.add(c["id"])
    return total


def baremetrics_user(cs, count_reactivated=False):
    counted = {c["id"] for c in cs if any(e[1] == "cancel" for e in c["events"]) and (count_reactivated or ends_cancelled(c))}
    # a failed renewal counts as cancelled only once it has been delinquent for more than 30 days and is still unpaid
    late = {c["id"] for c in cs if c["id"] not in counted and unpaid_since(c) is not None
            and delinquent_days(unpaid_since(c)) > BAREMETRICS_DELINQUENT}
    return len(counted) + len(late), len(starting(cs))


def delinquent_days(first_failure_day):
    """Days a renewal that failed on `first_failure_day` has been unpaid at the end of the window."""
    return DAYS - first_failure_day


def textbook(cs):
    """Customers paying on day 1 who aren't paying at the end; churn that came back within the month isn't counted."""
    lost = 0
    for c in starting(cs):
        if ends_cancelled(c) or ends_unpaid(c):
            lost += 1
    return lost, len(starting(cs))


def end_price(c):
    """The customer's price after the window's price changes (cancellation aside)."""
    price = c["start"]
    for d, kind, val in sorted(c["events"]):
        if kind == "price":
            price = val
    return price


def chartmogul_gross_mrr(cs):
    """Net movements per customer over the interval: a customer who ends cancelled is churn at their starting MRR
    (earlier price changes net into it); otherwise a lower end price than start price is contraction."""
    churn = sum(c["start"] for c in starting(cs) if ends_cancelled(c))
    contraction = sum(max(0, c["start"] - end_price(c)) for c in starting(cs) if not ends_cancelled(c))
    return churn + contraction, start_mrr(cs)


def baremetrics_revenue(cs, count_reactivated=False):
    lost = 0
    for c in cs:
        price = c["start"] if c["start"] is not None else 19
        cancels = [e for e in sorted(c["events"]) if e[1] == "cancel"]
        for e in sorted(c["events"]):
            d, kind, val = e
            # every cancellation when comebacks count; otherwise only the last one, and only if it stuck
            if kind == "cancel" and (count_reactivated or (e == cancels[-1] and ends_cancelled(c))):
                lost += price
            elif kind == "price":
                if val < price:
                    lost += price - val
                price = val
        # delinquent for more than 30 days counts as cancelled (as in baremetrics_user)
        since = unpaid_since(c)
        if (since is not None and delinquent_days(since) > BAREMETRICS_DELINQUENT
                and not any(e[1] == "cancel" for e in c["events"])):
            lost += price
    return lost, start_mrr(cs)


def pct(pair):
    n, d = pair
    return 100 * n / d


def table(cs=None):
    if cs is None:
        cs = build()
    rows = [
        ("Stripe Billing", stripe_subscriber(cs)),
        ("Baremetrics, reactivations counted", baremetrics_user(cs, True)),
        ("Baremetrics, reactivations not counted", baremetrics_user(cs, False)),
        ("Textbook (Recurly benchmark docs)", textbook(cs)),
        ("ChartMogul Standard", chartmogul_standard(cs)),
    ]
    return rows


def growth(signups=(0, 30, 100, 200)):
    """Same existing-customer behaviour; more or fewer new customers (2 in 15 of them leave within the month)."""
    out = []
    for n in signups:
        cs = build(new_signups=n, new_cancels=round(n * 2 / 15))
        out.append((n, pct(stripe_subscriber(cs)), pct(chartmogul_standard(cs)), pct(baremetrics_user(cs))))
    return out


def ltv(monthly_pct, cs=None):
    """Stripe's documented subscriber LTV: ARPU / subscriber churn rate (ARPU here: starting MRR / starting customers)."""
    if cs is None:
        cs = build()
    arpu = start_mrr(cs) / len(starting(cs))
    return arpu / (monthly_pct / 100)


def yearly(monthly_pct):
    """Share of customers left after 12 months at a constant monthly rate."""
    return 100 * (1 - monthly_pct / 100) ** 12


def implied_monthly(annual_retention_pct):
    """Monthly revenue churn implied by an annual gross revenue retention, compounded."""
    return 100 * (1 - (annual_retention_pct / 100) ** (1 / 12))


if __name__ == "__main__":
    cs = build()
    print(f"start: {len(starting(cs))} customers, ${start_mrr(cs):,} MRR; new: {sum(c['joined'] is not None for c in cs)}")
    for name, (n, d) in table(cs):
        print(f"{name:42s} {n:3d} / {d:3d} = {100*n/d:5.2f}%  (12 months: {yearly(100*n/d):4.1f}% left)")
    print(f"{'ChartMogul legacy daily sum':42s} {100*chartmogul_daily(cs):5.2f}%")
    print(f"ChartMogul gross MRR churn  {chartmogul_gross_mrr(cs)} = {pct(chartmogul_gross_mrr(cs)):.2f}%")
    print(f"Baremetrics revenue churn   {baremetrics_revenue(cs)} = {pct(baremetrics_revenue(cs)):.2f}%")
    print(f"Baremetrics revenue (react) {baremetrics_revenue(cs, True)} = {pct(baremetrics_revenue(cs, True)):.2f}%")
    for n, s, c, b in growth():
        print(f"new {n:3d}: Stripe {s:5.2f}%  ChartMogul {c:5.2f}%  Baremetrics {b:5.2f}%")
    for name, pair in table(cs):
        print(f"LTV at {pct(pair):.2f}%: ${ltv(pct(pair), cs):,.0f}")
    print(f"SaaS Capital 91% GRR -> {implied_monthly(91):.2f}% a month; 89% -> {implied_monthly(89):.2f}%")
