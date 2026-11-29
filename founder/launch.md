# Launch: Native Cut

**Public launch: Monday 14 December 2026.** Founding offer closes **Sunday 31 January 2027**. Ramadan is expected to begin around **8 February 2027**.

Built from [brand.md](brand.md), [marketing.md](marketing.md), [pricing.md](pricing.md) and [ops.md](ops.md). Landing page: [landing/index.html](landing/index.html). Prospect sheet: [prospects.csv](prospects.csv).

**Operating base: Lebanon.** Times below are **Beirut time (UTC+2)**. Saudi Arabia is +1 hour, the UAE +2 hours. No UAE licence for now. **Fixed costs: about $47 a month**: ElevenLabs $22 + CapCut Pro $19.99 + about $5 for the domain on free hosting. Re-run with `numbers.json`: **cash needed before it pays for itself is about $372**, and year-1 profit after paying yourself is **$29,631**. Decide on a UAE or US entity once 10 paid pilots have validated revenue.

---

## 1. The test before any spend: three paid pilots, then ten

**Success line** (set before launch; compare with the panel):

| Checkpoint | Target | Panel said | If short |
|---|---|---|---|
| **Wed 30 Dec 2026** | **≥ 5 paid $95 pilots** from ≤ 150 personalized DMs | 12 of 20 simulated buyers would try the pilot (an upper bound; simulated buyers lean agreeable) | **< 3 pilots after 150 DMs**: trust the real buyers. Go back to `/founder-offer` (test the $75 pilot or a free hook sample) before more outreach |
| **Fri 22 Jan 2027** | **≥ 10 paid pilots** (the last pre-Ramadan booking date) | n/a | Below 6: change the hook or segment (marketing.md §7) |
| **Sun 31 Jan 2027** | **≥ 2 packs or 1 retainer** | Break-even is about 2.6% pilot → pack | **0 packs from 6+ read-outs**: the work isn't convincing yet, so fix quality (ops.md) before scaling |

Real money in an account beats any panel number. Log every pilot in `prospects.csv` and the ops order tracker.

---

## 2. Getting paid from Lebanon: the critical path, decide by Fri 4 Dec

None of the usual tools is a clean yes for a Lebanon-based seller:
- **Payoneer:** reports say it's blocked or limited in Lebanon, though some existing accounts still receive money ([Skydo](https://www.skydo.com/people-ask/does-payoneer-work-in-lebanon)). Card payments cost up to 3.99% ([Payoneer fees](https://www.payoneer.com/about/fees/)).
- **Wise:** appears not to issue new cards or full account features to Lebanon residents ([guide](https://exiap.ca/guides/using-the-wise-card-in-lebanon); check [Wise's country list](https://wise.com/help/articles/2978049/which-countries-can-i-use-wise-in)).
- **Lemon Squeezy:** a merchant of record for **digital goods**. A done-for-you service is a grey area, and their page says to ask support first ([prohibited products](https://docs.lemonsqueezy.com/help/getting-started/prohibited-products)).
- **Stripe:** I couldn't confirm Lebanon support. Stripe Atlas forms a US company (cost and eligibility to confirm on Stripe's site).

| Order | Option | Do this | Cost |
|---|---|---|---|
| 1 | **Payoneer** (if you already have a working account) | Mon 30 Nov: send yourself a $1 card "request a payment" from a friend abroad; withdraw it | Up to 3.99% on cards, plus withdrawal fees |
| 2 | **Lemon Squeezy** | Mon 30 Nov: email support describing it exactly: "a fixed-price, digitally delivered video file (a localized ad), $95". Only use it if they approve **in writing** | Their published fee (check) |
| 3 | **A freelance marketplace as the payment rail** | The client hires you on a platform they already use (e.g. Upwork) for the $95 pilot | 0–15% freelancer fee, client pays 5% + contract fee. Only for clients you **didn't** meet on that platform; check its terms |
| 4 | **US LLC + Stripe** (Atlas or similar) | **Only if 1–3 fail by Fri 4 Dec**, or after 10 paid pilots | One-off setup plus yearly costs, outside the $42/month plan |

**Rules:**
- Prices stay in **USD**.
- The CFO's 4.9% card-fee assumption covers Payoneer's cards (up to 3.99%), so no model change is needed yet.
- **Register with Lebanon's Ministry of Finance as self-employed** (or the correct status), on a Lebanese accountant's advice, before the first invoice. Ask them how foreign-client service income and Lebanese VAT apply to you.

This is not tax or legal advice.

---

## 3. Countdown (owner: you, unless marked)

★ = **critical path**: if it slips, launch day slips.

### Week 0: Sun 29 Nov – Sat 5 Dec
| Deadline | Task |
|---|---|
| ★ Mon 30 Nov | Payment tests 1–2 (§2) |
| Mon 30 Nov | Check **nativecut.studio / nativecut.co** at a registrar and buy them. Claim the `@nativecut` handles (Instagram, TikTok, X, LinkedIn page). Run UAE, KSA and WIPO trademark searches in Classes 35 and 41 (brand.md) |
| Mon 30 Nov | Post reviewer jobs on Upwork and Mostaql (ops.md §5): Najdi, Emirati, Levantine |
| Mon 30 Nov | Outreach starts: build the first 20 prospects (§7), record 5 teardowns |
| ★ Tue 1 Dec | **CapCut right-to-left render test** (ops.md §2): Arabic + numbers + a Latin brand name, checked on iPhone and Android. Choose the fallback if it breaks |
| ★ Tue 1 Dec | Get a native speaker of each dialect to **validate the reviewer test answer keys** (ops.md §5) |
| Wed 2–Fri 4 Dec | Run paid reviewer tests ($10 each, 3 per dialect) |
| ★ Fri 4 Dec | **Payment rail decided** (§2) |
| Fri 4 Dec | Shortlist ElevenLabs voices: 2 per dialect × gender |

### Week 1: Sun 6 – Sat 12 Dec
| Deadline | Task |
|---|---|
| ★ Mon 7 Dec | **Reviewers hired** (3 primaries); onboarding call; consent to show name and city |
| Tue 8 Dec | Reviewers approve the voice library (1–2 voices per dialect × gender) |
| ★ Wed 9 Dec | **2 demo ads** (Najdi, Emirati) on **your own or licensed footage**, through the full SOP, with timings logged |
| Wed 9 Dec | Templates done (ops.md §4): intake form, transcreation prompt, CapCut presets, adaptation note, split-test guide, emails, tracker, correction log |
| ★ Thu 10 Dec | **Landing page live** on free hosting at nativecut.studio, after the pre-publish checklist (§4) |
| Thu 10 Dec | Simple Terms, Privacy and guarantee terms pages (adapt a template; have a lawyer review later) |
| Thu 10–Fri 11 Dec | **Soft open:** 1–2 real pilots for warm contacts at the full $95, run end to end on the real payment rail. Time every stage |
| Sat 12 Dec | Fix whatever broke in the soft open; update `cfo-inputs.json` hours **only if measured** |

### Launch week: Mon 14 Dec onwards. Run sheet in §5.

---

## 4. Pre-publish checklist for the landing page

- [ ] Every `PILOT_CHECKOUT_URL` and `PACK_CHECKOUT_URL` replaced with a **working** payment link (test a real $1 or $95 payment)
- [ ] The intake form (§6) linked from checkout or the confirmation page
- [ ] Reviewer cards: real first names, cities and dialects, **with written consent**. Otherwise delete the three cards and keep the paragraph
- [ ] Hero mockup replaced with your own demo ad stills (keep "Demo, not a client ad")
- [ ] **Every Arabic line on the page approved by a native reviewer** (the hero hook, بلهجة جمهورك)
- [ ] Comparison table: ranges match competitors.md and say "checked November 2026"
- [ ] Footer: business name and address, working Terms and Privacy links, hello@nativecut.studio forwarding to your inbox
- [ ] **No** testimonials, logos, client counts or result claims anywhere
- [ ] Phone check: iPhone and Android, no sideways scrolling, buttons tappable
- [ ] Analytics: a free, privacy-friendly counter, or none. Don't add tracking pixels without a cookie notice

**Design applied:** Ink `#10202E`, Sand `#F5EFE4`, Signal `#C2410C`; IBM Plex Sans + IBM Plex Sans Arabic, with Noto Kufi Arabic for the tagline; the English control | Arabic side-by-side mockup with the hook outlined in Signal and a back-translation underneath.

**The 9 sections:** ① hero with the $95 call to action · ② what you get · ③ who checks it · ④ the test and the guarantee · ⑤ comparison table · ⑥ best for (the talking-head note) · ⑦ the pricing ladder · ⑧ 22 Jan / 31 Jan deadline · ⑨ FAQ.

---

## 5. Launch day run sheet: Monday 14 December 2026 (Beirut time)

| Time | Action | If it breaks |
|---|---|---|
| 07:30 | Test checkout once with a real payment; check the intake form; check the site on your phone | Payment fails: switch the button to the "Request a pilot" form and invoice by your §2 fallback the same day |
| 08:00 | **DMs to the first 20 prospects**, those who received a teardown last week (KSA 09:00, UAE 10:00) | n/a |
| 09:00 | LinkedIn and X launch post: "Pilots open. Your best English ad in native Najdi or Emirati Arabic, 48 h, $95. Book by 22 Jan for a result before Ramadan." Attach your demo side-by-side | n/a |
| 09:30 | Reply to every comment and DM within 1 hour, all day | n/a |
| 11:00 | Agency outreach: 5 DMs (marketing.md positioning #3: "run it on your smallest client first") | n/a |
| 13:00 | Production block: any orders that came in (SOP stages 1–2) and send scripts to reviewers | Reviewer silent for 4 h: message the backup |
| 15:00 | 5 published-address emails (marketing.md template, with opt-out) | n/a |
| 17:00 | Update `prospects.csv` and the tracker: DMs sent, replies, pilots paid | n/a |
| 18:00 | End-of-day post or story: "What our reviewer changed in today's demo" (your own demo only) | n/a |

**What to do if something goes wrong** (from the ops.md risk register): reviewer down → backup. Right-to-left captions break → typed Arabic layers or image overlays. Late at T+46 h → tell the client, and the pilot is free. Never deliver an unreviewed ad.

---

## 6. The intake form (Tally or Google Forms, linked after payment)

| # | Field | Type | Logic |
|---|---|---|---|
| 1 | Brand name, website | text | required |
| 2 | Your name, role, email, WhatsApp (optional) | text | required except WhatsApp |
| 3 | **The English ad**: upload (MP4/MOV) or link (Ads Library, Drive) | file / URL | required |
| 4 | How long it has been running, and its main KPI today (CPA or ROAS) | text | optional, but used for the test plan |
| 5 | **What kind of ad is it?** ◯ Product / packshot / B-roll ◯ Voiceover over footage ◯ Text-on-screen ◯ **A person talking to camera** | single choice | **If "person talking to camera":** show the next question |
| 5a | **Talking-head ad**: Arabic voice over a face speaking English reads as dubbed. Choose: ◯ Add AI lip-sync (+$60) ◯ Voiceover with on-screen text instead ◯ Let's talk first | single choice | If "Let's talk": hold the order (the clock doesn't start) and reply within 4 h |
| 6 | **Dialect** ◯ Najdi (Riyadh/central KSA) ◯ Hijazi (Jeddah/west) ◯ Emirati ◯ Levantine ◯ Not sure, recommend one | single choice | "Not sure" → ask for the top 3 cities |
| 7 | Audience gender ◯ Women ◯ Men ◯ Mixed | single choice | Sets the gendered imperatives |
| 8 | Age range and the top 3 cities | text | required |
| 9 | **Offer facts**: price in SAR/AED, delivery promise, cash on delivery (Y/N), returns policy, current promo code | text | required. "We only use facts you give us" |
| 10 | Any claims we must keep or must NOT make (health, results, "No.1") | text | flag for the claims check |
| 11 | **Who signs off?** ◯ Our reviewer ◯ My nominated native speaker: name + email | single choice + text | |
| 12 | Platforms ◯ Meta ◯ TikTok ◯ Snapchat · formats ◯ 9:16 ◯ 4:5 | multi | |
| 13 | **Test minimum spend you'll commit per version** (USD for 7 days) | number | The guarantee applies only at or above this figure. Suggest ≈ enough for 30 purchases |
| 14 | Music: is the original track licensed for this use? ◯ Yes ◯ No / not sure | single choice | "No" → we mute it or you supply a licensed track |
| 15 | I confirm I hold the rights to this footage, music and the claims in it, and accept the Terms | checkbox | required |

The confirmation email goes out automatically ★ (brand.md §4). T0 starts at payment, unless question 5a or 6 put the order on hold.

---

## 7. The first 20 prospects

**Build the list** with marketing.md §5 into `prospects.csv` (20 rows ready): Meta Ad Library, Saudi Arabia then the UAE, active ads, English, **running 30+ days**, no Arabic version, product, B-roll or voiceover-led ads first. **Mix:** 8 Saudi D2C brands (beauty, fragrance, modest fashion), 4 UAE D2C brands, 4 small Gulf performance agencies, 4 non-Gulf brands selling on Amazon.sa or Noon.

**The 2-minute Loom teardown script** (record one per prospect, about 15 minutes each including prep):

| Time | Say and show |
|---|---|
| 0:00–0:10 | Title card (Ink): "Teardown · [Brand] · [Product] · Najdi". "Hi [Name], I'm [you] from Native Cut. Two minutes on your [product] ad." |
| 0:10–0:35 | Play their public ad (Ad Library link, don't download or re-cut it). "It's been running since [date] in Saudi, so it's clearly working in English." |
| 0:35–1:10 | **The hook:** "Your first line is '[English hook]'. To a Riyadh viewer, a literal translation lands as [formal/flat/odd] because [one concrete reason: register, idiom, gendered address, a reference that doesn't travel]." |
| 1:10–1:40 | **The rewrite (text on screen, not a produced ad):** show your Najdi line, the back-translation and the *why*. "Native speakers we work with would write something like this." Only use lines a reviewer has approved |
| 1:40–2:00 | "If you want the full ad: $95, back in 48 hours, a native speaker signs off before you spend anything, and you test it against your English version. Book by 22 January for a result before Ramadan. Link below. Either way, hope this helps." |

**DM scripts** (personal and one at a time, never automated. Send Monday–Thursday, 08:00–10:00 Beirut. One follow-up, then stop):

*A. D2C founder or performance marketer (LinkedIn connection note, under 300 characters)*
> Hi [Name], I adapt English D2C ads into native Gulf Arabic. Your [product] ad has been live in KSA since [date], so it's clearly a winner. Can I send a 2-minute teardown of how its hook reads to a Saudi viewer? No pitch attached.

*After they accept:*
> Here it is: [Loom]. Short version: "[English hook]" works better in Najdi as "[Arabic line]" ("[back-translation]") because [reason]. If you want the full ad, it's a $95 pilot: back in 48 h, signed off by a native speaker (yours or ours), with a test plan to run against your English version. [link]

*B. HeyGen or ElevenLabs user* (when their Arabic ads show AI-dub tells, or they say so)
> Not asking you to drop HeyGen. Send one winning ad through us for $95, put it next to your HeyGen version for 7 days, and let CPA pick. If ours loses, the $95 goes toward a pack with a free replacement concept.

*C. Agency lead (positioning #3)*
> Hi [Name], I see [agency] runs [client]'s KSA ads. Most of them are English-only. Want to test a native Najdi version on your smallest client first? $95, 48 h, native sign-off, a test plan your media buyer can read in Ads Manager. Happy to send a 2-minute teardown of one of their live ads first.

*D. Non-Gulf brand selling on Amazon.sa or Noon (no Arabic speaker)*
> Hi [Name], noticed [brand]'s English ads running into Saudi. If nobody on your team reads Arabic, that's exactly what we handle: a native Gulf version of your best ad, a named native reviewer who signs it off, and an English note explaining every line. $95 to test one. Teardown first if useful: [Loom]

*E. X (Twitter) DM or reply*
> Made a quick teardown of how your [product] ad's hook reads to a Saudi viewer, 2 min: [Loom]. If you ever want the native Najdi version: $95, 48 h. No worries if not.

*Follow-up (day 6, the only one)*
> Last nudge from me. Booking by 22 Jan means your test result lands before Ramadan. Test plan attached. If now's not the time, all good.

**Never say:** "Gulf-based studio" or "Dubai team" (you operate from Lebanon; say "native Gulf and Levantine reviewers"), "Arabic beats English", "brands like X trust us", or anything an AI tool "guarantees". Honour every "no" straight away.

---

## 8. The first 30 days and on to Ramadan

**Weekly numbers (every Monday in the tracker):**

| Number | Source | Target | Change something if |
|---|---|---|---|
| DM reply rate (teardown offer) | marketing | ≥ 15% | < 8% after 100 DMs: change the hook or segment |
| Paid pilots per week | marketing / CFO | 2–3 | 0 in a week with 50+ DMs: test the $75 pilot or a free hook sample |
| Founder minutes per ad (by SOP stage) | ops | ≤ 90 pilot, ≤ 60 pack/retainer | > 150 after 5 ads: fix templates before selling more |
| On-time delivery (≤ 48 h) | ops | 100% | any miss: root cause, the backup reviewer, a free pilot |
| Pilot → pack within 14 days of the read-out | CFO (break-even about 2.6%) | ≥ 30% | < 15% after 6 read-outs: quality review with reviewers |
| Retainer clients against fixed costs | CFO | 1 retainer covers all fixed costs (break-even) | n/a |

**Reviews:**
- **Day 7, Mon 21 Dec:**
  - Which DM variant (A–E) gets replies?
  - Did any order hit a talking-head or claims problem at intake?
  - Real minutes per stage against the SOP?
- **Day 14, Mon 28 Dec:**
  - Any test read-outs yet: win or lose, and why?
  - Is the payment rail costing more than 4.9%?
  - Is any reviewer slow?
- **Day 30, Wed 13 Jan:**
  - Are we on the path to 10 pilots by 22 Jan?
  - Pack conversion?
  - Do the measured hours change the CFO model? (Update `cfo-inputs.json` and re-run `/founder-cfo`.)
- **Thu 22 Jan:** last pre-Ramadan pilot booking. Stop pilot outreach; switch to pack and retainer follow-ups.
- **Sun 31 Jan:** founding offer closes. Count packs and retainers against the success line (§1). **If revenue is validated (10 pilots, ≥ 2 packs or 1 retainer), start the entity decision:** UAE free zone or a US LLC, with an accountant. Until then, stay on the $47 setup.
- **1–7 Feb:** deliver Ramadan packs and retainers only. No new pilots, so the 48 h promise holds.

Next: `/founder-plan` compiles everything into the business plan with a verdict.
