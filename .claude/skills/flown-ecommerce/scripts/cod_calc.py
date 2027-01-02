#!/usr/bin/env python3
"""COD arithmetic: profit, winner ratio, ad verdict, delivered cost, creative score."""
import argparse
import sys

RUBRIC = {"hook": 20, "demo": 15, "desire": 10, "offer": 10, "voice": 10,
          "trust": 10, "cta": 5, "format": 10, "market": 10}


def pct(text):
    """Percentage in (0, 100]: 60 means 60%. 0.6 is refused as ambiguous."""
    v = float(text)
    if not 1 <= v <= 100:
        raise argparse.ArgumentTypeError("write a percentage from 1 to 100, e.g. 60")
    return v / 100


def pos(text):
    v = float(text)
    if not v > 0 or v == float("inf"):
        raise argparse.ArgumentTypeError("must be above 0")
    return v


def nonneg(text):
    v = float(text)
    if not v >= 0 or v == float("inf"):
        raise argparse.ArgumentTypeError("must be 0 or more")
    return v


def profit(a):
    mult = 1 / (a.confirm * a.deliver)
    returns = (1 - a.deliver) / a.deliver  # refused parcels per delivered one
    before_ads = (a.sell - a.buy - a.packaging - a.calls - a.transport
                  - a.delivery_paid - returns * (a.return_fee + a.packaging * (a.return_fee > 0)))
    ads = a.cpa * mult * a.rate
    net = before_ads - ads
    print(f"Purchases needed per delivered order: {mult:.2f}")
    print(f"Profit before ads:   {before_ads:,.0f} DA per delivered order")
    print(f"Ads:                 {ads:,.0f} DA (${a.cpa * mult:.2f}) per delivered order")
    print(f"NET PROFIT:          {net:,.0f} DA per delivered order")
    even = before_ads / mult / a.rate
    target = (before_ads - a.want) / mult / a.rate
    if even <= 0:
        print("Loses money even with free ads: change price or supplier.")
    else:
        print(f"Break-even cost per purchase: ${even:.2f}")
        print(f"Target cost per purchase for {a.want:,.0f} DA profit: "
              + (f"${target:.2f}" if target > 0 else "impossible at this margin"))
    if a.return_fee == 0:
        print("Note: no return fee entered, so this is optimistic.")


def winner(a):
    den = a.comments + a.shares
    if den == 0:
        sys.exit("No comments or shares: the ratio cannot be calculated.")
    r = a.likes / den
    label = ("excellent" if r <= 5 else "good" if r <= 10 else
             "average" if r < 20 else "weak")
    print(f"Ratio {r:.1f}: {label} (rule of thumb, lower is better)")
    if a.likes < 100:
        print("Note: fewer than 100 likes, too little to trust.")


def decide(a):
    if a.purchases == 0:
        if a.spend >= 3 * a.target:
            print(f"STOP: ${a.spend:.2f} spent (3x target or more) with no purchase. Check the pixel first.")
        else:
            print("WAIT: no purchase yet, but less than 3x the target is spent.")
        return
    cost = a.spend / a.purchases
    x = cost / a.target
    if x <= 1:
        msg = "WINNER: pause, buy a small stock, turn the same campaign back on"
    elif x <= 1.3:
        msg = "ONE MORE DAY"
    elif x < 2:
        msg = "UNCLEAR: one more day only if price or creatives can improve, else stop"
    else:
        msg = "STOP: go to the next product"
    print(f"Cost per purchase ${cost:.2f} = {x:.2f}x target. {msg}")
    if a.purchases < 5:
        print("Note: fewer than 5 purchases, provisional verdict.")


def delivered(a):
    if not a.delivered <= a.confirmed <= a.orders:
        sys.exit("Expected delivered <= confirmed <= orders.")
    print(f"Confirmation: {a.confirmed / a.orders:.0%}   Delivery: {a.delivered / a.confirmed:.0%}")
    print(f"Cost per order: ${a.spend / a.orders:.2f}   Cost per DELIVERED order: ${a.spend / a.delivered:.2f}")


def creative(a):
    got = {}
    for item in a.scores:
        key, _, val = item.partition("=")
        if key not in RUBRIC:
            sys.exit(f"Unknown criterion '{key}'. Use: {', '.join(RUBRIC)}")
        if key in got:
            sys.exit(f"'{key}' given twice.")
        try:
            v = float(val)
        except ValueError:
            sys.exit(f"{key}: write {key}=number")
        if not 0 <= v <= RUBRIC[key]:
            sys.exit(f"{key} must be between 0 and {RUBRIC[key]}")
        got[key] = v
    cover = sum(RUBRIC[k] for k in got)
    score = 100 * sum(got.values()) / cover
    for k, v in got.items():
        print(f"  {k:<7} {v:g}/{RUBRIC[k]}")
    missing = [k for k in RUBRIC if k not in got]
    if missing:
        print(f"Not judged: {', '.join(missing)}. Coverage {cover}%"
              + (" - PROVISIONAL" if cover < 70 else ""))
    if a.blocker:
        print(f"Blocker: {a.blocker} (score capped at 40, was {score:.0f})")
        score = min(score, 40)
    action = ("test first" if score >= 80 else "test, fix weak points" if score >= 65
              else "re-edit first" if score >= 50 else "leave it")
    print(f"SCORE {score:.0f}/100: {action}")


def main():
    p = argparse.ArgumentParser(description=__doc__)
    s = p.add_subparsers(dest="cmd", required=True)
    q = s.add_parser("profit", help="net profit per delivered order, amounts in DA")
    q.add_argument("--sell", type=pos, required=True)
    q.add_argument("--buy", type=nonneg, required=True)
    q.add_argument("--cpa", type=nonneg, required=True, help="Facebook cost per purchase, USD")
    q.add_argument("--rate", type=pos, default=280, help="DA per USD (default 280)")
    q.add_argument("--confirm", type=pct, default=.6, help="confirmation %% (default 60)")
    q.add_argument("--deliver", type=pct, default=.6, help="delivered %% of confirmed (default 60)")
    for name, d in (("packaging", 30), ("calls", 20), ("transport", 50),
                    ("delivery-paid", 0), ("return-fee", 0), ("want", 500)):
        q.add_argument(f"--{name}", type=nonneg, default=d, help=f"DA (default {d})")
    q.set_defaults(f=profit)
    q = s.add_parser("winner", help="likes / (comments + shares)")
    for n in ("likes", "comments", "shares"):
        q.add_argument(f"--{n}", type=nonneg, required=True)
    q.set_defaults(f=winner)
    q = s.add_parser("decide", help="verdict on an ad test")
    q.add_argument("--spend", type=nonneg, required=True)
    q.add_argument("--purchases", type=nonneg, required=True)
    q.add_argument("--target", type=pos, required=True, help="target cost per purchase, USD")
    q.set_defaults(f=decide)
    q = s.add_parser("delivered", help="real cost per delivered order")
    for n in ("spend", "orders", "confirmed", "delivered"):
        q.add_argument(f"--{n}", type=pos, required=True)
    q.set_defaults(f=delivered)
    q = s.add_parser("creative", help="creative score /100",
                     epilog="Maximums: " + ", ".join(f"{k}={v}" for k, v in RUBRIC.items()))
    q.add_argument("scores", nargs="+", metavar="criterion=points")
    q.add_argument("--blocker", help="rights, policy or false-claim problem")
    q.set_defaults(f=creative)
    a = p.parse_args()
    a.f(a)


if __name__ == "__main__":
    main()
