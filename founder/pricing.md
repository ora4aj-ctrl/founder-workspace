# Pricing: the Native Arabic Ad ladder

Inputs: 120 simulated buyers' per-ad price answers ([pricing-curve.md](pricing-curve.md): 100 from panel v1, 20 from the v2 quick panel), competitor prices ([competitors.md](competitors.md)), and the CFO's costs ([cfo.md](cfo.md), [cfo-inputs.json](cfo-inputs.json)). Margins below are **after paying the founder $30/hour**, and they rely on the CFO's *estimated* hours per ad. Time your first 5 ads before you treat any margin as fact.

Simulated price answers pick what to test. They are not proof.

## 1. The prices

| Rung | Price | Per asset | Margin after founder time | Owner earnings per hour |
|---|---:|---:|---:|---:|
| **Native Arabic Ad Pilot**: 1 ad, 48 h | **$95** | $95 | **-6%** (loss leader) | $28/h |
| **5-Ad Scaling Pack**: pilot credited | **$850** ($755 after the $95 credit) | $151 | **41%** if the pilot won · **31%** if it lost (bonus asset) · **~36% blended** | $49–61/h |
| **Monthly Growth Retainer**: 8 assets a month, one dialect | **$1,290/month** | $161 | **45%** | $66/h |
| **Dual-Market Retainer**: 8 ads × Gulf + Levantine (or KSA + UAE) | **$2,290/month** | $143 | **46%** | $71/h |

**Why these numbers:**

- **Buyer range.** The acceptable range per ad is **$50 to $220**. The point of least resistance is $61; as many buyers call a price a bargain as call it expensive at $101. The median buyer starts to find it expensive at $180 and won't buy at $300.
- **Every rung sits inside the range.** At $151–161 per ad, 44% of buyers call it "getting expensive" but only 4–5% say they wouldn't buy. At $186 per ad (a $1,490 retainer) those figures rise to 55% and 10%.
- **Against competitors.** The rungs sit between the two existing price bands. Self-serve AI tools cost $29–150 a month with no native review. Gulf voice talent through a UAE studio costs about $410–2,180 per spot, *before* script and edit. A Saudi UGC creator charges about $50–60 per *new* video.
- **The 35% floor.** On the CFO's costs, 35% needs at least **$160 for the pilot**, **$675 cash for a 5-asset pack** ($810 with the bonus asset), and **$1,080 for an 8-asset retainer** (tool what-if).
  - **The pilot can't reach 35% inside $75–95.** At $95 it loses about $6 per pilot once your time is counted, but it still makes $69 in cash. That's affordable indefinitely: the pack recovers it if **about 2% of pilots convert**.
  - **The pack at $850** clears 35% blended, assuming about half of pilots lose and get the bonus asset. At $750 it misses: 33% if the pilot won, 21% if it lost.
  - **The retainer clears 35% at the bottom of your $1,290–1,490 range.** Stay at **$1,290** and test $1,490 (see §4). Margin isn't the problem at $1,290; it's 45%. Resistance rises fast above $180 per ad.
- **Why "8 assets" and not "8 ads + 2 remixes".** The old retainer gave away 2 remixes on top. At $1,290 that version drops to **32%**. Remixes now **count toward the 8**, so there's no unpaid remix work.

**CFO tool at $1,290** (`numbers.json` updated):
- contribution **$578 (45%)**, profit margin **44%** at 8 clients;
- **year 1 profit after founder pay: $29,815**. Cash needed before it pays for itself: $257, plus the licence;
- what-ifs: price -10% gives 38% and $22,978; unit costs +15% gives 36% and $24,153.

Compared with the old $990 for 8 ads + 2 remixes: 15% margin and $6,607.

## 2. The guarantee (built into the ladder)

> **Pilot guarantee.** Before you spend anything, we rewrite the Arabic until your nominated native speaker signs off. If you don't have one, our second independent reviewer signs off (same ad and concept, within 14 days).
> **If it then doesn't beat your English control on CPA or ROAS** in a 7-day split test at equal spend, following the test plan with the stated minimum spend, your $95 is credited in full, **and your 5-Ad Scaling Pack includes 1 extra replacement concept free** (6 assets for the price of 5).

- **Free remixes are removed.** A losing pilot now costs nothing extra unless that buyer buys. The bonus asset costs about $81 of your time and cash, and only inside a pack that pays $755.
- **The credit applies within 14 days of the test read-out**, win or lose. That's a real deadline, because it's tied to the test.
- **Break-even pilot → pack conversion is 2.2%** at a 40–60% losing rate. With 2 free remixes it was 47–62%.

## 3. The ladder and anchoring

Show the rungs **top to bottom** on the pricing page, so the retainer is read against the Dual-Market price and the pilot looks like an easy first step. Never show a "was" price.

```
Dual-Market Retainer   $2,290/mo   8 ads × 2 dialects (16 assets) · $143/asset   ← anchor, best value per asset
Growth Retainer        $1,290/mo   8 assets, one dialect · $161/asset             ← the one to sell
5-Ad Scaling Pack      $850        pilot credited · 6 assets if your pilot lost
Native Arabic Ad Pilot $95         one ad, 48 h, test it against your English control
```

**The reason to step up each rung:**
- **Pilot → Pack:** the $95 credit, and the bonus concept if the pilot lost. Both expire 14 days after the read-out.
- **Pack → Retainer:** $161/asset vs $151, *but* a monthly cadence, a reserved weekly slot before sale moments (Ramadan, National Day, White Friday), a consistent voice and reviewer, and remixes counted in. Several panel buyers asked for a monthly plan (P027, P064, P070, P082).
- **Retainer → Dual-Market:** Saudi and UAE audiences want different dialects. A second dialect of the same ad costs much less to make, and the price per asset drops to $143.

**Add-ons** (all costs are estimates; check them against real tool bills):

| Add-on | Price | Est. cost | Margin | Notes |
|---|---:|---:|---:|---|
| **Second dialect on one ad** | $110 | $64 | 42% | At $95 it's only 33%, so don't go lower. |
| **AI lip-sync** (talking-head ads only) | $60 per ad | $26 | 56% | Tool cost assumed at ~$3 per ad; check HeyGen or Rask lip-sync pricing for 60 s. Sell it only for talking-head ads, where the panel said voice-only "reads as dubbed". |
| **Rush 24-hour delivery** | +$60 per ad | $18 | 70% | Cap at 2 rush slots a week. A solo founder can't promise more without breaking the 48 h promise for everyone else. |
| Human Gulf voice actor | quote at talent fee + 30% | n/a | n/a | Some burned-before buyers asked for it. Pass the cost through; don't absorb it. |

**What not to do:** agency white-label at $60–80 per ad (asked for by P084 and P053). It's below the $81 loaded cost of one ad. Revisit only once production time is under about 0.75 hours per ad.

## 4. Opening offer

**Founding retainer clients (the first 10, or until 31 January 2027, whichever comes first):** 1 extra asset a month free for the first 3 months (9 assets for the price of 8), in exchange for a short case study with Ads Manager numbers.
- No price cut, so nobody learns to wait for discounts. The extra asset costs about $81 a month and the margin stays at **about 38%**.
- The end date is real: Ramadan 2027 is expected in early February, so confirm the exact date before using it. The case studies are what the skeptical buyers asked for.

## 5. What to test with real buyers

1. **Pack: $750 vs $850.** Alternate the two pack links in the follow-up email after each pilot read-out. Run about 10 pilots per arm and measure pilots → packs within 14 days. $750 only wins if it converts at least about 1.5× as often (blended contribution $177 vs $272 per pack).
2. **Retainer: $1,290 vs $1,490.** Quote alternately to pack buyers. $1,490 adds about $190 a client and lifts the margin to 52%. Pick it only if at least as many pack buyers say yes.
3. **Pilot: $75 vs $95** (optional). In v2, 12 of 20 bought at $75. At $95, only 4% of buyers call it "getting expensive", so a drop in uptake should be small, but measure it on cold outreach.

## 6. The panel's top price objections, verbatim (for `/founder-marketing`)

1. *"I'm paying a premium for something my team and a $30-100 subscription already get me about 80% of the way to, and I can't tell if your native-speaker check is any better than my own guy's."* (v1 P065)
2. *"I'd be paying agency prices for something I can mostly do myself with cheap AI tools plus my own Arabic reviewer, and the refund only covers CTR, not whether the ad actually sells."* (v1 P082)
3. *"48 hours is slower than me doing it myself, and if I turn out 10+ creatives a week for Ramadan this gets expensive fast compared to a tool I already pay for."* (v1 P043)

These come from simulated buyers, so don't present them as customer quotes. The answer to all three is the same: a side-by-side of their HeyGen version against ours, judged on their own Ads Manager numbers. That's what the pilot is for.
