"""The numbers the eu-vat-digital-services-saas post cites still come out of vat-math.py.
Run: python3 -I -B test_vat_math.py (tests/editorial-scripts.test.mjs runs it in the check)."""
import contextlib, importlib.util, io, os, sys

HERE = os.path.dirname(os.path.abspath(__file__))
spec = importlib.util.spec_from_file_location("vat_math", os.path.join(HERE, "vat-math.py"))
vm = importlib.util.module_from_spec(spec); spec.loader.exec_module(vm)
POST = open(os.path.join(HERE, "..", "..", "source", "_posts", "eu-vat-digital-services-saas.blade.md"), encoding="utf8").read()

def run():
    buf = io.StringIO()
    with contextlib.redirect_stdout(buf):
        vm.main()
    return buf.getvalue()

def _usd(x):
    return f"${x:.2f}"

def _cents(x):
    c = round(x * 100)
    return f"+{c}¢" if c > 0 else f"−{-c}¢" if c < 0 else "0¢"

def test_fees_match_the_post_table():
    # Every row of the post's fee table comes out of fees(): consumers on the price plus the
    # population-weighted VAT (what the card is charged), businesses on the price (reverse charge).
    w = vm.weighted_rate()
    gross = [p * (1 + w / 100) for p in (9, 29, 99)]
    con = [vm.fees(g) for g in gross]
    biz = [vm.fees(p) for p in (9, 29, 99)]
    rows = [
        "| **Consumers (Example A): card charged price + 21.27% VAT** | " + " | ".join(_usd(g) for g in gross) + " |",
        "| Paddle (5% + 50¢) | " + " | ".join(_usd(f[0]) for f in con) + " |",
        "| Stripe + Billing + Tax Basic (you file) | " + " | ".join(_usd(f[1]) for f in con) + " |",
        "| MoR premium | " + " | ".join(_cents(f[0] - f[1]) for f in con) + " |",
        "| **Businesses (Example B): card charged the price** | $9 | $29 | $99 |",
        "| Paddle (5% + 50¢) | " + " | ".join(_usd(f[0]) for f in biz) + " |",
        "| Stripe + Billing, no Stripe Tax | " + " | ".join(_usd(f[2]) for f in biz) + " |",
        "| MoR premium | " + " | ".join(_cents(f[0] - f[2]) for f in biz) + " |",
    ]
    table = "\n".join(rows)
    assert table in POST, f"the post's fee table no longer matches vat-math.py; expected:\n{table}"
    # the yearly totals the text cites
    a = 1200 * (vm.fees(29 * (1 + w / 100))[0] - vm.fees(29 * (1 + w / 100))[1])
    b = 1200 * (vm.fees(29)[0] - vm.fees(29)[2])
    assert round(a) == -13 and "**about $13 a year less**" in POST
    assert round(b) == 205 and "about $205 a year more at $29" in POST
    assert _cents(con[2][0] - con[2][1]) == "−52¢" and "At $99 it's 52¢ a sale cheaper" in POST
    assert _cents(con[0][0] - con[0][1]) == "+13¢" and "at $9 it's 13¢ a sale dearer" in POST

def test_inclusive_price_table():
    for c, name in (("LU", "Luxembourg"), ("DE", "Germany"), ("FR", "France"), ("HU", "Hungary")):
        r = vm.RATES[c]
        row = f"| {name} | {r}% | €{29/(1+r/100):.2f} | €{29*(1+r/100):.2f} |"
        assert row in POST, f"missing or changed row: {row}"

def test_rates_table():
    assert len(vm.RATES) == 27
    assert min(vm.RATES, key=vm.RATES.get) == "LU" and max(vm.RATES, key=vm.RATES.get) == "HU"

def test_population_covers_every_country():
    pop = vm.population()
    assert all(v for v in pop.values()), pop
    assert sum(pop.values()) == 451_990_314

def test_script_output_matches_the_post():
    out = run()
    # (script output, how the post writes it)
    for script, post in [
        ("simple mean standard rate: 21.91%", "simple average of the 27 standard rates is 21.91%"),
        ("population-weighted standard rate: 21.27%", "weighted by population it's 21.27%"),
        ("(inclusive pricing): 1.95", "That's €1.95 a month per customer"),
        ("net sales $34,800/yr", "Net sales are $34,800 a year"),
        ("OSS $7,400/yr", "about $7,400 of VAT a year"),
        ("per quarterly return $1,850", "roughly $1,850 per quarter"),
        ("consumers, MoR vs Tax Basic -13/yr", "**about $13 a year less**"),
        ("businesses, MoR vs no Stripe Tax +205/yr", "about $205 a year more at $29"),
    ]:
        assert script in out, f"vat-math.py no longer prints {script!r}:\n{out}"
        assert post in POST, f"the post no longer cites {post!r}"

if __name__ == "__main__":
    failed = 0
    for name, fn in sorted(globals().items()):
        if name.startswith("test_") and callable(fn):
            try:
                fn(); print("ok", name)
            except AssertionError as e:
                failed += 1; print("FAIL", name, e)
    sys.exit(1 if failed else 0)
