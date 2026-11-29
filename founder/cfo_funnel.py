#!/usr/bin/env python3
"""Funnel economics for the Native Arabic Ad ladder. Standard library only.
Reads founder/cfo-inputs.json. Every number printed comes from that file.
    python3 founder/cfo_funnel.py founder/cfo-inputs.json
Guarantee modelled: a pilot that loses its test gets its fee credited and 1 bonus
asset inside the 5-ad pack. No free remixes, so a lost pilot costs nothing extra
unless that customer buys.
"""
import json, sys

I = json.load(open(sys.argv[1]))
h, P, w = I["hours"], I["prices"], I["founder_hourly_value"]
ad_cash = sum(I["cash_per_ad"].values())
fee = lambda x: I["card_fee_pct"] * x + I["card_fee_fixed"]
R = I["rewrite_rounds_avg"]
rw_cash, rw_h = I["cash_per_rewrite_reviewer"], h["rewrite_round"]

def asset(hours):  # (cash, hours) for one delivered asset incl. average rewrites
    return ad_cash + R * rw_cash, hours + R * rw_h

def product(name, revenue, assets):
    cash = fee(revenue) + sum(asset(x)[0] for x in assets)
    hrs = sum(asset(x)[1] for x in assets)
    owner = revenue - cash
    return dict(name=name, revenue=revenue, cash=cash, hours=hrs, owner=owner,
                loaded=owner - hrs * w, margin=(owner - hrs * w) / revenue)

pilot = product(f"Pilot ${P['pilot']}", P["pilot"], [h["pilot_ad"]])
pack_rev = P["pack"] - P["pack_credit"]
pack_win = product(f"5-ad pack ${P['pack']} (pilot won, ${P['pack_credit']} credited)", pack_rev, [h["pack_ad"]] * P["pack_ads"])
pack_lost = product(f"5-ad pack ${P['pack']} (pilot lost: credit + 1 bonus asset)", pack_rev, [h["pack_ad"]] * (P["pack_ads"] + 1))
ret = product(f"Retainer ${P['retainer']} ({P['retainer_assets']} assets)", P["retainer"], [h["pack_ad"]] * P["retainer_assets"])
dual = product(f"Dual-market retainer ${P['dual_retainer']} ({P['dual_assets']} ads x 2 dialects)", P["dual_retainer"],
               [h["pack_ad"]] * P["dual_assets"] + [h["second_dialect"]] * P["dual_assets"])

print(f"Cash cost per asset: ${ad_cash:.2f} + {R} rewrite round(s). Founder time valued at ${w}/h. Card fees {I['card_fee_pct']*100:.1f}% + ${I['card_fee_fixed']}.\n")
print(f"Guarantee: {I['guarantee']}.\n")
print(f"| product | cash in | cash costs | owner earnings | hours | per hour | after founder ${w}/h | margin |")
print("|---|---:|---:|---:|---:|---:|---:|---:|")
for p in (pilot, pack_win, pack_lost, ret, dual):
    print(f"| {p['name']} | ${p['revenue']:,.0f} | ${p['cash']:,.2f} | ${p['owner']:,.2f} | {p['hours']:.1f} h | ${p['owner']/p['hours']:,.0f}/h | ${p['loaded']:,.2f} | {p['margin']*100:.0f}% |")

print("\n## Break-even conversion from pilot (founder paid, losers' packs carry the bonus asset)\n")
life = I["retainer_life_months"]
print(f"| share of pilots that lose | blended pack result | break-even pilot -> pack | pilot -> {life}-month retainer |\n|---|---:|---:|---:|")
for p in (0.4, 0.5, 0.6):
    blended = (1 - p) * pack_win["loaded"] + p * pack_lost["loaded"]
    loss = max(0.0, -pilot["loaded"])
    print(f"| {int(p*100)}% | ${blended:,.2f} | {loss/blended*100:.1f}% | {loss/(ret['loaded']*life)*100:.1f}% |")

print("\n## Volume for $15,000 a month\n")
fixed = sum(I["fixed_monthly"].values()); cap = I["productive_hours_per_month"]; target = 15000
for p in (ret, dual):
    n = (target + fixed) / p["owner"]
    print(f"- {p['name']}: owner earnings $15K needs **{n:.1f} clients** = {n*p['hours']:.0f} h/month (capacity {cap} h covers {cap/p['hours']:.1f} clients = ${cap/p['hours']*p['owner']-fixed:,.0f}/month).")
    m = (target + fixed) / p["loaded"]
    print(f"  - $15K *after* paying all production time at ${w}/h: {m:.1f} clients, {m*p['hours']:.0f} h/month.")
