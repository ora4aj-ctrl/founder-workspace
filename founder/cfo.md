# CFO: Native Arabic Ad Pilot → Pack → Retainer

*Not financial, tax or legal advice. An accountant should check the business structure, licence, VAT (UAE 5%, KSA 15%) and how you pay yourself before money moves.*

Inputs are in `numbers.json`, `cfo-inputs.json` and `cfo-sources.md`. Most costs are **estimates**, especially your hours per ad and your hourly value. Replace them with measured numbers after your first 5 ads and re-run:

```
python3 .claude/skills/founder-cfo/unit_economics.py founder/numbers.json --out founder/cfo-tool.md
python3 founder/cfo_funnel.py founder/cfo-inputs.json
```

## The CFO's note

**What one ad really costs.** The cash cost is about **$16 per ad** ($15 native reviewer, $0.85 AI voice, $0.25 LLM). The tools are close to free. Your time is the real cost: **1.5–2 hours per ad**, which is $45–60 at $30/hour. **Fully loaded, a pilot ad costs about $76, and a pack or retainer ad about $61.** This is a labour business with software helping, not a software business.

**The margin.** Retainer month at $990 (8 ads + 2 remixes):
- **$730 owner earnings** (cash left after every cost except your time) for 19.4 hours of work, about **$38/hour**.
- After paying yourself $30/hour, **$148 contribution (15%)**, and a **14% margin** at 7 retainers.

**The $75 pilot is not a cash loss-leader. It is a time loss-leader.** It keeps $34–50 in cash but takes 2.5–3.9 hours, so you earn **$8–20/hour** on it. Valued at $30/hour, each pilot loses:
- **$67 to $88** if 40–60% of pilots claim the 2 free remixes;
- $25 if none claim.

**Break-even conversion from pilot** (founder paid $30/hour):

| Remix claim rate | Into the 5-ad pack | Into a 3-month retainer |
|---|---:|---:|
| 40% | 47% | 15% |
| 50% | 55% | 17% |
| 60% | 62% | 20% |

Converting half your pilots into packs would be exceptional for a cold offer. **On the current guarantee the pilot only pays if it feeds the retainer.**

**The guarantee: replace the 2 free remixes.** They cost **$104 per losing pilot** (2.4 hours plus $32), even if that customer never buys again. The panel also saw them as "more ad spend to test". The safer version ties the cost to revenue:

| Guarantee option | Cost per losing pilot | Break-even pilot→pack (50% lose) |
|---|---|---:|
| 2 free remixes (current) | $104 every time | 55% |
| 1 free remix | $52 every time | ~36% |
| **$75 credit + 1 bonus asset inside the pack** (recommended) | **$0 unless they buy**, then $81 | **~25%** |

The $75 credit already exists for every pilot buyer, so it isn't new on its own. What's new is "if it loses, the pack includes one extra replacement concept free". On the custom UGC or fresh-concept pack: real local creators cost about $50–60 per video ([Collabstr](https://collabstr.com/saadl)), so it could work as a later product. Don't promise it until `/founder-ops` prices creator sourcing.

*How the ~25% and ~36% were worked out:* pilot loss with no remixes is $25.05. For the recommended option, half the pack buyers are losers whose pack carries the $81 bonus: ($141 + $60) / 2 = $100.5 average, and $25.05 / $100.5 ≈ 25%. For 1 free remix: ($25.05 + 0.5 × $52.10) / $141.06 ≈ 36%.

**$15K a month: not reachable solo at these prices and hours.**
- Capacity is 140 hours a month ÷ 19.4 hours per retainer = **7.2 retainers, about $5,200 a month** in owner earnings.
- $15K needs **20.6 retainers and about 400 production hours a month**, roughly three of you.
- To get there you must cut hours per ad, raise the price, or pay someone else to edit. Each lever is tested below.

**The line to watch: hours per ad.** It moves the result more than anything else. Unit costs +15% drop year 1 profit (after paying yourself) from $6,607 to $294 (tool what-if). Your time is $582 of the $842 in costs.

**Cash needed before it pays for itself: about $257** (tool: $190 startup + month-1 fixed costs). That excludes the business licence, which you need to add. Payback in month 4 on the ramp in `cfo-sources.md`, which is optimistic: it needs about 9 pilots a month by month 6.

### Three ways to improve the margin (each one run, not guessed)

| Lever | What changes | Result |
|---|---|---|
| **1. Raise the retainer to $1,290** | contribution $148 → **$448 (35%)**; year 1 profit after your pay $6,607 → **$21,607** | `--price 1290` |
| **2. Cut production to 1 hour per ad and remix** (templates, caption presets, a reusable voice per client) | retainer contribution $148 → **$280**; pilot break-even into a 3-month retainer 17% → **8%**; capacity **9.3 retainers ≈ $6,750/month** | cfo_funnel what-if |
| **3. Halve rewrite rounds** (a written dialect brief and sign-off checklist up front) | retainer $148 → **$248**; hours 19.4 → 16.9; pilot break-even into the pack 55% → **35%** | cfo_funnel what-if |

Combining all three still doesn't reach $15K solo. At 0.5 hours per ad, owner earnings cap at about **$10,150/month**. The route to $15K is **a higher price plus a contract editor** doing first cuts while you transcreate and run QA. Model that once you have a real editor rate.

### Board money conditions (`board.md`)
- [x] "Remove or cap unlimited": there is no unlimited tier.
- [~] "Measure the real API cost and founder time per video": modelled here from public prices. **Your hours are still estimates; time your first 5 ads.**
- [~] "Price on value, test a pack at $500 or more": the 5-ad pack at $650 is priced. The retainer at $990 is thin once your time is counted.
- [ ] "A guarantee the margin can carry": **not with 2 free remixes at a 40–60% claim rate.** Switch to the credit plus bonus-asset version.

---

# Funnel model (cfo_funnel.py)

## 1. Cost of one localized ad

| line | per ad |
|---|---:|
| llm_api | $0.25 |
| voice_credits | $0.85 |
| native_reviewer | $15.00 |
| **cash COGS per ad** | **$16.10** |
| founder time, pilot ad (2.0 h x $30) | $60.00 |
| founder time, pack/retainer ad (1.5 h x $30) | $45.00 |
| **fully loaded, pilot ad** | **$76.10** |
| **fully loaded, pack/retainer ad** | **$61.10** |
| one rewrite round | $5.00 cash + 0.5 h |
| one remix (new hook/angle) | $16.10 cash + 1.2 h = $52.10 loaded |

Card fees: 4.9% + $0.27 per payment.

## 2. Each product (average 1 rewrite round per asset)

| product | revenue | cash costs | owner earnings (cash) | founder hours | earnings per hour | after paying founder $30/h |
|---|---:|---:|---:|---:|---:|---:|
| $75 pilot, 0% claim 2 remixes | $75 | $25.05 | $49.95 | 2.50 h | $20/h | $-25.05 |
| $75 pilot, 40% claim 2 remixes | $75 | $37.93 | $37.07 | 3.46 h | $11/h | $-66.72 |
| $75 pilot, 50% claim 2 remixes | $75 | $41.15 | $33.85 | 3.70 h | $9/h | $-77.15 |
| $75 pilot, 60% claim 2 remixes | $75 | $44.37 | $30.63 | 3.94 h | $8/h | $-87.56 |
| 5-ad pack ($650 - $75 credit) | $575 | $133.94 | $441.06 | 10.00 h | $44/h | $141.06 |
| Retainer month (8 ads + 2 remixes) | $990 | $259.78 | $730.22 | 19.40 h | $38/h | $148.22 |

## 3. Break-even conversion from pilot (fully loaded, founder paid $30/h)

| claim rate | pilot result | break-even conversion to 5-ad pack | to retainer (3-month life) |
|---|---:|---:|---:|
| 40% | $-66.72 | 47% | 15% |
| 50% | $-77.15 | 55% | 17% |
| 60% | $-87.56 | 62% | 20% |

## 4. Guarantee options (per pilot that loses its test)

- **2 free remixes (current)**: costs $32.20 cash + 2.4 h = $104.20 loaded on every losing pilot, whether or not they ever buy again.
- **$75 credit + 1 bonus asset inside a pack**: costs nothing unless they buy; then one extra asset = $81.10 loaded. The $75 credit already exists for everyone in the offer.
- **1 free remix**: $52.10 loaded per losing pilot.

## 5. Volume for $15,000/month

Fixed costs: $66.99/month. Productive founder hours: 140/month.

- **Owner earnings $15K (founder's time is the pay):** 20.6 retainer clients, needing 400 production hours. Founder capacity covers 7.2 retainers = $5,203/month.
- **$15K after paying all production time at $30/h:** 101.7 retainer clients (1972 production hours, so roughly 14.1 people).
- If one ad takes 1.0 h (remix the same, rewrites 0.5 h): retainer needs 15.0 h, founder capacity 9.3 retainers = $6,748/month owner earnings.
- If one ad takes 0.75 h (remix the same, rewrites 0.5 h): retainer needs 12.5 h, founder capacity 11.2 retainers = $8,111/month owner earnings.
- If one ad takes 0.5 h (remix the same, rewrites 0.5 h): retainer needs 10.0 h, founder capacity 14.0 retainers = $10,156/month owner earnings.

---

# Unit economics: ClipForge AI: Native Arabic Ad retainer (steady state; pilots and packs are modelled in cfo_funnel.py)

Every number below comes from the input file. Nothing is looked up or guessed.

## One retainer client-month (8 localized ads + 2 remixes)

| line | per retainer client-month (8 localized ads + 2 remixes) |
| --- | ---: |
| Price | $990.00 |
| Card fees (4.9% + $0.27, Stripe UAE + intl card, see cfo-sources) | -$48.78 |
| Native reviewer, 10 assets x $15 (ESTIMATE) | -$150.00 |
| Reviewer on rewrite rounds, 10 x $5 (ESTIMATE) | -$50.00 |
| AI voice credits, 10 x $0.85 | -$8.50 |
| LLM API for transcreation, 10 x $0.25 | -$2.50 |
| Founder production time 19.4 h x $30 (ESTIMATE) | -$582.00 |
| **Contribution** (what each retainer client-month (8 localized ads + 2 remixes) leaves to pay the fixed costs) | **$148.22** (15%) |

## The margin that matters

Fixed costs: $67 a month (ElevenLabs Creator $22, CapCut Pro $20, Website, domain, email (ESTIMATE) $25).

- **Break-even: 1 retainer client-month (8 localized ads + 2 remixes)s a day.** Below that you lose money every month.
- **Profit margin at your plan** (7 a day): **14%** of every sale, after every cost.
- Capacity: 7 a day.

## Year 1, month by month

| month | retainer client-month (8 localized ads + 2 remixes)s a day | revenue | profit | cumulative (after $190 startup) |
| ---: | ---: | ---: | ---: | ---: |
| 1 | 0 | $0 | -$67 | -$257 |
| 2 | 1 | $990 | $81 | -$176 |
| 3 | 1 | $990 | $81 | -$94 |
| 4 | 2 | $1,980 | $229 | $135 |
| 5 | 3 | $2,970 | $378 | $513 |
| 6 | 4 | $3,960 | $526 | $1,039 |
| 7 | 5 | $4,950 | $674 | $1,713 |
| 8 | 6 | $5,940 | $822 | $2,535 |
| 9 | 7 | $6,930 | $971 | $3,506 |
| 10 | 7 | $6,930 | $971 | $4,476 |
| 11 | 7 | $6,930 | $971 | $5,447 |
| 12 | 7 | $6,930 | $971 | $6,417 |

- **Year 1 operating profit: $6,607** on $49,500 of revenue.
- After the $190 startup spend: $6,417.
- Startup money earned back: month 4.
- Cash you need before it pays for itself: **$257**.

## What if

| scenario | margin at plan | break-even a day | year 1 profit |
| --- | ---: | ---: | ---: |
| Base plan | 14% | 1 | $6,607 |
| Price -10% | 4% | 2 | $1,657 |
| Volume -20% | 14% | 1 | $5,125 |
| Unit costs +15% | 1% | 4 | $294 |

No red flags in these numbers. They are only as good as the inputs: check every cost against a real quote.
