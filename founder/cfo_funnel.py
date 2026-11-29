#!/usr/bin/env python3
"""Funnel economics for the Native Arabic Ad Pilot. Standard library only.
Reads founder/cfo-inputs.json. Every number printed comes from that file.
    python3 founder/cfo_funnel.py founder/cfo-inputs.json
"""
import json, sys

I = json.load(open(sys.argv[1]))
h, cash, P = I["hours"], I["cash_per_ad"], I["prices"]
w = I["founder_hourly_value"]
ad_cash = sum(cash.values())
fee = lambda amt: I["card_fee_pct"] * amt + I["card_fee_fixed"]
rw_cash, rw_h = I["cash_per_rewrite_reviewer"], h["rewrite_round"]
R = I["rewrite_rounds_avg"]

def product(name, revenue, ads, remixes, ad_hours, claim_remixes=0.0):
    """Returns cash contribution (owner earnings), hours, and fully loaded contribution."""
    assets = ads + remixes
    cash_cost = fee(revenue) + assets * ad_cash + assets * R * rw_cash + claim_remixes * ad_cash
    hours = ads * ad_hours + remixes * h["remix"] + assets * R * rw_h + claim_remixes * h["remix"]
    cash_contrib = revenue - cash_cost
    return {"name": name, "revenue": revenue, "cash_cost": cash_cost, "hours": hours,
            "cash_contrib": cash_contrib, "loaded": cash_contrib - hours * w,
            "per_hour": cash_contrib / hours if hours else 0}

def show(p):
    print(f"| {p['name']} | ${p['revenue']:,.0f} | ${p['cash_cost']:,.2f} | ${p['cash_contrib']:,.2f} | {p['hours']:.2f} h | ${p['per_hour']:,.0f}/h | ${p['loaded']:,.2f} |")

print("## 1. Cost of one localized ad\n")
print("| line | per ad |\n|---|---:|")
for k, v in cash.items(): print(f"| {k} | ${v:.2f} |")
print(f"| **cash COGS per ad** | **${ad_cash:.2f}** |")
print(f"| founder time, pilot ad ({h['pilot_ad']} h x ${w}) | ${h['pilot_ad']*w:.2f} |")
print(f"| founder time, pack/retainer ad ({h['pack_ad']} h x ${w}) | ${h['pack_ad']*w:.2f} |")
print(f"| **fully loaded, pilot ad** | **${ad_cash+h['pilot_ad']*w:.2f}** |")
print(f"| **fully loaded, pack/retainer ad** | **${ad_cash+h['pack_ad']*w:.2f}** |")
print(f"| one rewrite round | ${rw_cash:.2f} cash + {rw_h} h |")
print(f"| one remix (new hook/angle) | ${ad_cash:.2f} cash + {h['remix']} h = ${ad_cash+h['remix']*w:.2f} loaded |")
print(f"\nCard fees: {I['card_fee_pct']*100:.1f}% + ${I['card_fee_fixed']} per payment.\n")

print("## 2. Each product (average 1 rewrite round per asset)\n")
print("| product | revenue | cash costs | owner earnings (cash) | founder hours | earnings per hour | after paying founder $%d/h |" % w)
print("|---|---:|---:|---:|---:|---:|---:|")
pack_rev = P["pack"] - P["pack_credit"]
pack = product(f"5-ad pack (${P['pack']} - ${P['pack_credit']} credit)", pack_rev, P["pack_ads"], 0, h["pack_ad"])
ret = product(f"Retainer month ({P['retainer_ads']} ads + {P['retainer_remixes']} remixes)", P["retainer"], P["retainer_ads"], P["retainer_remixes"], h["pack_ad"])
pilots = {}
for p in (0.0, 0.4, 0.5, 0.6):
    pilots[p] = product(f"$75 pilot, {int(p*100)}% claim 2 remixes", P["pilot"], 1, 0, h["pilot_ad"], claim_remixes=2*p)
    show(pilots[p])
show(pack); show(ret)

print("\n## 3. Break-even conversion from pilot (fully loaded, founder paid $%d/h)\n" % w)
life = I["retainer_life_months"]
print(f"| claim rate | pilot result | break-even conversion to 5-ad pack | to retainer ({life}-month life) |\n|---|---:|---:|---:|")
for p in (0.4, 0.5, 0.6):
    loss = -pilots[p]["loaded"]
    cp = loss / pack["loaded"] if pack["loaded"] > 0 else float("inf")
    cr = loss / (ret["loaded"] * life) if ret["loaded"] > 0 else float("inf")
    print(f"| {int(p*100)}% | ${pilots[p]['loaded']:,.2f} | {cp*100:.0f}% | {cr*100:.0f}% |")

print("\n## 4. Guarantee options (per pilot that loses its test)\n")
remix2 = 2 * (ad_cash + h["remix"] * w)
print(f"- **2 free remixes (current)**: costs ${2*ad_cash:.2f} cash + {2*h['remix']} h = ${remix2:.2f} loaded on every losing pilot, whether or not they ever buy again.")
bonus = ad_cash + h["pack_ad"] * w + R * (rw_cash + rw_h * w)
print(f"- **$75 credit + 1 bonus asset inside a pack**: costs nothing unless they buy; then one extra asset = ${bonus:.2f} loaded. The $75 credit already exists for everyone in the offer.")
print(f"- **1 free remix**: ${ad_cash + h['remix']*w:.2f} loaded per losing pilot.")

print("\n## 5. Volume for $15,000/month\n")
fixed = sum(I["fixed_monthly"].values())
cap = I["productive_hours_per_month"]
print(f"Fixed costs: ${fixed:,.2f}/month. Productive founder hours: {cap}/month.\n")
target = 15000
n_ret = (target + fixed) / ret["cash_contrib"]
print(f"- **Owner earnings $15K (founder's time is the pay):** {n_ret:.1f} retainer clients, needing {n_ret*ret['hours']:.0f} production hours. Founder capacity covers {cap/ret['hours']:.1f} retainers = ${cap/ret['hours']*ret['cash_contrib']-fixed:,.0f}/month.")
n_ret_loaded = (target + fixed) / ret["loaded"] if ret["loaded"] > 0 else float("inf")
print(f"- **$15K after paying all production time at ${w}/h:** {n_ret_loaded:.1f} retainer clients ({n_ret_loaded*ret['hours']:.0f} production hours, so roughly {n_ret_loaded*ret['hours']/cap:.1f} people).")
for hrs in (1.0, 0.75, 0.5):
    rr = dict(ret); hrs_total = P["retainer_ads"]*hrs + P["retainer_remixes"]*hrs + (P["retainer_ads"]+P["retainer_remixes"])*R*rw_h
    print(f"- If one ad takes {hrs} h (remix the same, rewrites {rw_h} h): retainer needs {hrs_total:.1f} h, founder capacity {cap/hrs_total:.1f} retainers = ${cap/hrs_total*ret['cash_contrib']-fixed:,.0f}/month owner earnings.")
