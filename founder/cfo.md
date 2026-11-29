# CFO: Native Arabic Ad ladder (prices from pricing.md)

*Not financial, tax or legal advice. An accountant should check the business structure, licence, VAT (UAE 5%, KSA 15%) and how you pay yourself before money moves.*

The inputs are in `numbers.json`, `cfo-inputs.json` and `cfo-sources.md`. Your hours per ad and your hourly value ($30) are still **estimates**. Time your first 5 ads and re-run:

```
python3 .claude/skills/founder-cfo/unit_economics.py founder/numbers.json --out founder/cfo.md
python3 founder/cfo_funnel.py founder/cfo-inputs.json
```

## The CFO's note

> **Update from `/founder-ops` (2026-11-29):** reviewer cost now includes Upwork's 5% client fee ($15.75 per ad, $5.25 per rewrite), and reviewer recruiting (~$135) is in startup. Re-run result: retainer contribution **$570 (44%)**, year-1 profit **$29,391**, cash needed **$392**, break-even pilot → pack **2.6%**. The tables below are from before this update. If the ops SOP's time targets are measured (1.5 h per pilot, about 1 h per pack or retainer ad), the retainer margin is **62%** and solo capacity is about 16 retainers (≈$17K/month owner earnings). See ops.md §2.

- **Cost of one ad:** $16.10 cash (reviewer $15, voice $0.85, LLM $0.25). Your 1.5–2 hours is the real cost. Fully loaded, with one rewrite round: **$96 for a pilot ad, $81 for a pack or retainer ad**.
- **The margin:**
  - The **$1,290 retainer** (8 assets, remixes counted) leaves **$578 (45%)** after paying you $30/hour, and **$1,058 in owner earnings for 16 hours of work (≈$66/hour)**.
  - The **$850 pack** with the $95 pilot credited makes 41% if the pilot won and 31% if it lost and carries the bonus asset.
  - The **$95 pilot** loses $6 once your time is counted, but makes $69 cash. It pays for itself if **about 2% of pilots become packs**. With the old 2-free-remix guarantee that figure was 47–62%.
- **The line to watch: still hours per ad.** Unit costs +15% take the margin from 44% to 36% and year 1 profit from $29,815 to $24,153 (tool what-if). Price -10% gives 38% and $22,978.
- **Cash needed:** about $257 plus the business licence, earned back in month 2 on the ramp `0,1,1,2,3,4,5,6,7,8,8,8` retainer clients. That ramp is optimistic: with 3-month client life it needs roughly 3 new retainers a month by mid-year.
- **$15K a month:**
  - **Owner earnings:** 14.2 Growth retainers (228 production hours) or 8.2 Dual-Market retainers (213 hours).
  - **Solo capacity of 140 hours** covers about **$9,200–9,800 a month**, so you still need either a contract editor or production cut to about 1 hour per ad.
  - **$15K after paying all production time:** 26 Growth or 14 Dual-Market clients.
- **Three ways to improve the margin:**
  1. A $1,490 retainer gives 52% and year 1 $40,415 (tool `--price 1490`). Test it first (pricing.md §5).
  2. Sell Dual-Market: $71/hour of owner earnings against $66/hour, and fewer clients needed for $15K (8.2 instead of 14.2).
  3. Cut production time. Earlier what-if at 1 hour per ad: retainer contribution up about $130 and capacity about 9→11 clients. Templates and caption presets.
- **Board money conditions:**
  - [x] No unlimited tier.
  - [x] Priced on value, with packs above $500.
  - [x] A guarantee the margin can carry: the credit plus bonus asset, with no free remixes.
  - [~] Real cost per video: estimated. Measure it on the first 5 ads.

*Earlier version:* the first CFO run used $75 / $650 / $990 with 2 free remixes. Retainer margin 15%, break-even pilot→pack 47–62%. Superseded by these prices.

---

# Funnel model (cfo_funnel.py)

Cash cost per asset: $16.10 + 1.0 rewrite round(s). Founder time valued at $30/h. Card fees 4.9% + $0.27.

Guarantee: lost pilot: pilot fee credited + 1 bonus asset inside the 5-ad pack; no free remixes.

| product | cash in | cash costs | owner earnings | hours | per hour | after founder $30/h | margin |
|---|---:|---:|---:|---:|---:|---:|---:|
| Pilot $95 | $95 | $26.03 | $68.97 | 2.5 h | $28/h | $-6.03 | -6% |
| 5-ad pack $850 (pilot won, $95 credited) | $755 | $142.77 | $612.24 | 10.0 h | $61/h | $312.24 | 41% |
| 5-ad pack $850 (pilot lost: credit + 1 bonus asset) | $755 | $163.87 | $591.13 | 12.0 h | $49/h | $231.13 | 31% |
| Retainer $1290 (8 assets) | $1,290 | $232.28 | $1,057.72 | 16.0 h | $66/h | $577.72 | 45% |
| Dual-market retainer $2290 (8 ads x 2 dialects) | $2,290 | $450.08 | $1,839.92 | 26.0 h | $71/h | $1,059.92 | 46% |

## Break-even conversion from pilot (founder paid, losers' packs carry the bonus asset)

| share of pilots that lose | blended pack result | break-even pilot -> pack | pilot -> 3-month retainer |
|---|---:|---:|---:|
| 40% | $279.80 | 2.2% | 0.3% |
| 50% | $271.69 | 2.2% | 0.3% |
| 60% | $263.57 | 2.3% | 0.3% |

## Volume for $15,000 a month

- Retainer $1290 (8 assets): owner earnings $15K needs **14.2 clients** = 228 h/month (capacity 140 h covers 8.8 clients = $9,188/month).
  - $15K *after* paying all production time at $30/h: 26.1 clients, 417 h/month.
- Dual-market retainer $2290 (8 ads x 2 dialects): owner earnings $15K needs **8.2 clients** = 213 h/month (capacity 140 h covers 5.4 clients = $9,840/month).
  - $15K *after* paying all production time at $30/h: 14.2 clients, 370 h/month.

---

# Unit economics: ClipForge AI: Native Arabic Ad retainer (steady state; pilot and pack in cfo_funnel.py)

Every number below comes from the input file. Nothing is looked up or guessed.

## One retainer client-month (8 localized assets)

| line | per retainer client-month (8 localized assets) |
| --- | ---: |
| Price | $1,290.00 |
| Card fees (4.9% + $0.27, Stripe UAE + intl card, see cfo-sources) | -$63.48 |
| Native reviewer, 8 assets x $15 (ESTIMATE) | -$120.00 |
| Reviewer on rewrite rounds, 8 x $5 (ESTIMATE) | -$40.00 |
| AI voice credits, 8 x $0.85 | -$6.80 |
| LLM API for transcreation, 8 x $0.25 | -$2.00 |
| Founder production time 16 h x $30 (ESTIMATE) | -$480.00 |
| **Contribution** (what each retainer client-month (8 localized assets) leaves to pay the fixed costs) | **$577.72** (45%) |

## The margin that matters

Fixed costs: $67 a month (ElevenLabs Creator $22, CapCut Pro $20, Website, domain, email (ESTIMATE) $25).

- **Break-even: 1 retainer client-month (8 localized assets)s a day.** Below that you lose money every month.
- **Profit margin at your plan** (8 a day): **44%** of every sale, after every cost.
- Capacity: 8 a day.

## Year 1, month by month

| month | retainer client-month (8 localized assets)s a day | revenue | profit | cumulative (after $190 startup) |
| ---: | ---: | ---: | ---: | ---: |
| 1 | 0 | $0 | -$67 | -$257 |
| 2 | 1 | $1,290 | $511 | $254 |
| 3 | 1 | $1,290 | $511 | $765 |
| 4 | 2 | $2,580 | $1,088 | $1,853 |
| 5 | 3 | $3,870 | $1,666 | $3,519 |
| 6 | 4 | $5,160 | $2,244 | $5,763 |
| 7 | 5 | $6,450 | $2,822 | $8,585 |
| 8 | 6 | $7,740 | $3,399 | $11,984 |
| 9 | 7 | $9,030 | $3,977 | $15,961 |
| 10 | 8 | $10,320 | $4,555 | $20,516 |
| 11 | 8 | $10,320 | $4,555 | $25,071 |
| 12 | 8 | $10,320 | $4,555 | $29,625 |

- **Year 1 operating profit: $29,815** on $68,370 of revenue.
- After the $190 startup spend: $29,625.
- Startup money earned back: month 2.
- Cash you need before it pays for itself: **$257**.

## What if

| scenario | margin at plan | break-even a day | year 1 profit |
| --- | ---: | ---: | ---: |
| Base plan | 44% | 1 | $29,815 |
| Price -10% | 38% | 1 | $22,978 |
| Volume -20% | 44% | 1 | $23,691 |
| Unit costs +15% | 36% | 1 | $24,153 |

No red flags in these numbers. They are only as good as the inputs: check every cost against a real quote.
