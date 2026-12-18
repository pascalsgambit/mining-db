#!/usr/bin/env python3
"""SN24 (ms.computer) live economics pull.

Rebuilt fresh on 16 Dec 2026 after the workspace restart wiped the original
sn24-live-pull.py. Reads only: chain mirror + FX. Spends nothing.
Pulls the same five numbers the 12 Dec entry gate used:
  registration cost (TAO), emission share, active miner count,
  top-miner earnings, typical (median) daily miner earnings.
"""
import json
import statistics
import urllib.request


def get(url):
    req = urllib.request.Request(url, headers={"User-Agent": "sn24-recheck/2"})
    with urllib.request.urlopen(req, timeout=90) as r:
        return json.loads(r.read().decode())


sub = get("https://api.taoswap.org/v2/subnets/24/")
meta = get("https://api.taoswap.org/metagraph/24/")

neurons = meta.get("neurons")
if neurons is None:
    for v in meta.values():
        if isinstance(v, list) and v and isinstance(v[0], dict):
            neurons = v
            break


def field(n, *names):
    for name in names:
        if name in n and n[name] is not None:
            return n[name]
    return 0.0


def ntype(n):
    return n.get("type") or n.get("role") or "?"


def dr(n):
    v = field(n, "daily_rewards", "daily_reward")
    try:
        return float(v)
    except (TypeError, ValueError):
        return 0.0


miners = [n for n in neurons if ntype(n) == "miner"]
vals = [n for n in neurons if ntype(n) == "validator"]
owner = [n for n in neurons if ntype(n) == "owner"]
earners = [n for n in miners if dr(n) > 0]


def med(xs):
    return statistics.median(xs) if xs else 0.0


print("== SN24 live pull ==")
print("first-neuron keys:", sorted(neurons[0].keys()))
print("neurons total:", len(neurons))
print("registration_cost_tao:", sub.get("registration_cost"))
print("price_tao_per_alpha:", sub.get("price"))
print("emission_percent:", sub.get("emission_percent"))
print("emission_weights:", sub.get("emission_weights"))
print("active_miners_field:", sub.get("active_miners"))
print("subnet_is_active:", (sub.get("hyperparameters") or {}).get("subnet_is_active"),
      "registration_allowed:", (sub.get("hyperparameters") or {}).get("registration_allowed"))

for label, group in (("miner", miners), ("validator", vals), ("owner", owner)):
    print(f"group_{label}: count={len(group)} sum_daily_rewards={sum(dr(n) for n in group):.6f}")

print("miners:", len(miners), "earners:", len(earners),
      "zero-earners:", len(miners) - len(earners))
srt = sorted(dr(n) for n in miners)
print("median_daily_rewards_all_miners:", med(srt))
print("median_daily_rewards_earners:", med([dr(n) for n in earners]))
if earners:
    esrt = sorted(dr(n) for n in earners)
    print("earners_p10:", esrt[max(0, len(esrt) // 10)])
    print("earners_p90:", esrt[min(len(esrt) - 1, 9 * len(esrt) // 10)])
top = sorted(miners, key=dr, reverse=True)[:5]
print("top5_miners_uid_dr:", [(n.get("uid"), round(dr(n), 4)) for n in top])

fresh = [n for n in miners if float(field(n, "stake", "total_stake")) < 100]
if fresh:
    print("fresh_stake_lt100: count=", len(fresh),
          "median_dr=", round(med([dr(n) for n in fresh]), 6),
          "earner_share=", round(len([n for n in fresh if dr(n) > 0]) / len(fresh), 3))

px = get("https://api.taoswap.org/price-history/?limit=2")
print("tao_usd_days:", [(r["date"], r["price"]) for r in px["results"]])
fx = get("https://api.frankfurter.dev/v1/latest?from=USD&to=GBP")
print("usd_gbp:", fx["rates"]["GBP"], "fx_date:", fx["date"])
