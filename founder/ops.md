# Operations: Native Cut

How the business runs on day one and at plan volume. It's built on [cfo.md](cfo.md), [pricing.md](pricing.md) and the 5-stage checklist in [brand.md](brand.md) §5.

**Costs changed in this pass:**
- **Upwork adds a 5% client marketplace fee**, plus a one-time contract initiation fee of $0.99–14.99 ([Upwork pricing](https://www.upwork.com/pricing)). So the reviewer costs **$15.75 per ad**, not $15, and **$5.25 per rewrite round**.
- `numbers.json` and `cfo-inputs.json` are updated, and the CFO tool has been re-run. The retainer contribution is **$570 (44%)**, year-1 profit **$29,391**, and cash needed **$392**, including about $135 for reviewer recruiting.

---

## 1. The daily cycle (Gulf time, GMT+3 KSA / GMT+4 UAE)

★ = the customer sees it.

| Time | Step | Who |
|---|---|---|
| 08:30 | Check new orders and intake forms; confirm each one ★ (confirmation email, brand.md §4) | Founder |
| 09:00 | Production block 1: transcreate new orders, send scripts to reviewers | Founder |
| 11:00 | Outreach block (marketing.md §5): log brands, record teardowns, send DMs. 3 h a day in the launch phase, 1 h a day at plan | Founder |
| 14:00 | Apply reviewer script notes, generate voice, start edits | Founder (later the editor) |
| 16:00 | Send finished cuts to reviewers for final QA | Founder |
| 18:00 | Fix QA notes and deliver ★ (delivery email, adaptation note, test plan) | Founder |
| 18:30 | Update the order tracker and the correction log; reply to clients ★ | Founder |

Reviewers work in their own windows. The service level for each check is 12 hours, so script checks sent at 10:00 come back the same day, and final checks sent at 16:00 come back by the next morning.

---

## 2. SOP 1: 48-Hour Pilot Production (target ≤ 1.5 h of founder time per pilot ad, ≤ 1 h per pack or retainer ad)

**The clock starts at payment (T0).** Delivery is promised by T+48 h. The internal target is **T+40 h**, which leaves an 8-hour buffer.

| # | Stage | When | Founder time | Steps |
|---|---|---|---:|---|
| 1 | **Intake** | T0 to T+4 h | **5 min** | The order form (§4) collects the ad file or link, dialect, audience gender, ad type, price in local currency, offer facts, the reviewer they nominate (or "use yours"), and the platform. **Check:** is the ad product, B-roll or voiceover-led? If it's a talking head without the lip-sync add-on, reply with options within 4 hours ★. Assign a reviewer for the dialect and send the confirmation ★ |
| 2 | **Transcreation** | by T+12 h | **25 min** | (a) Transcribe the English script (CapCut or a transcript tool). (b) Run the **transcreation prompt** (§4) with the dialect, gender, audience and offer facts. Produce 2 hook options plus the full script. (c) Edit by hand against brand.md §5 parts A and B: no formal-Arabic (MSA) tells, correct gender, real offer facts, claims check. (d) Write the English back-translation as you go: it *is* the adaptation note |
| 3 | **Reviewer: script check** | T+12 to T+24 h | **5 min** (handoff + applying edits) | Send the script, back-translation and checklist link. The reviewer marks edits and picks the stronger hook. **Script fixes happen here, before voice**, so most rewrite rounds cost 5 minutes instead of a re-record |
| 4 | **Voice** (ElevenLabs) | by T+26 h | **10 min** | Use the **saved voice for that dialect, age and gender** (pre-tested and stored in the voice library). Generate 3 takes of the full script, pick the best, and regenerate any line with a wrong stress or name pronunciation. Export WAV. **Never clone a real person's voice** without their written consent (see §6) |
| 5 | **Edit + right-to-left captions** (CapCut) | by T+30 h | **30 min** | Open the **9:16 project template** (safe-zone guides, caption style, end card). Lay the Arabic voice over the original footage, re-time cuts to the Arabic line lengths, and keep the original music bed if the brand licensed it. **Captions:** paste the *approved script* (don't auto-transcribe it) in the right-to-left caption preset, 2 lines max, inside the TikTok, Reels and Snap safe zones. **Check every line containing numbers or Latin brand names on a phone** (brand.md §5 part D). Export at 1080×1920 |
| 6 | **Reviewer: final QA** | T+30 to T+38 h | **5 min** | Send a private link to the reviewer. They watch with sound on a phone and fill in the sign-off form (brand.md §5 part E). Apply any fixes |
| 7 | **Delivery** | by T+40 h (promise T+48 h) | **10 min** | Delivery email ★ with: the final file(s); the **English adaptation note** (the back-translation with a one-line *why* per change); the **reviewer sign-off** (name, dialect, city); the **split-test guide** (§3). Log it in the tracker and add every reviewer correction to the **correction log** |
| | | | **≈ 90 min** | Pack and retainer ads skip most of intake and reuse the brand's voice and template: **≈ 55–60 min** each |

**If it slips:** at T+36 h with no reviewer QA, send it to the backup reviewer for that dialect. At T+46 h still not ready, warn the client ★ and make the pilot free (brand.md §4). Never deliver an unreviewed file.

**Day-1 test, before the first paid order:** CapCut lists Arabic among its auto-caption languages ([CapCut](https://capcut.com/desktop/captions-for-video)), but **I couldn't confirm that its caption editor handles right-to-left text correctly**. A rival vendor says it doesn't ([CaptionX](https://caption-x.com/capcut-captions/arabic)).
- Render one demo ad with mixed Arabic, numbers and a Latin brand name, and check it on iPhone and Android.
- If the line order breaks, set the captions as text layers typed directly in Arabic, or build caption overlays in a design tool and import them as images.
- Settle this before you sell.

**Measure it:** log the minutes per stage for the first 10 ads. The CFO still assumes **2.5 hours per pilot and 2 hours per pack or retainer ad**, including rewrites. If this SOP hits its targets (**1.5 h and about 1 h**), the margins change a lot (cfo_funnel what-if):
- **pilot −7% → +24%**;
- **retainer 44% → 62%**;
- solo capacity rises to **about 16 retainers, roughly $17K a month in owner earnings**.

Update `cfo-inputs.json` only with *measured* times.

## 3. The split-test guide (sent with every delivery)

One page, Meta and TikTok versions:
1. **Same campaign, same ad set or ad group, same audience and placements.** Add the Arabic ad next to the English control (on Meta, use an A/B test or two ads in one ad set; on TikTok, a split test or two ads in one ad group).
2. **Equal budget, at the same time, for 7 days.** **Minimum spend: enough for each version to get about 30 purchases, or at least the spend the client agreed at checkout.** Below that, the result is noise and the guarantee doesn't apply.
3. **Read CPA and ROAS** (CTR is a secondary signal). Screenshot the comparison at day 7 and reply with it.
4. **If Arabic wins:** pack offer, $95 credited, valid 14 days. **If it loses:** $95 credited and 1 free replacement concept inside the pack (pricing.md §2).

## 4. Templates (build these before 14 December)

| Template | Where | Contents |
|---|---|---|
| Order and intake form | Tally or Google Forms (free tiers) linked from Stripe checkout | The fields in SOP stage 1 |
| Transcreation prompt | Saved text file or snippet | Role: Gulf ad copywriter. Inputs: dialect, city, gender, product, offer facts, English script. Rules: brand.md §5 part B (no MSA tells, keep the hook's job, no new claims). Output: 2 hooks, full script, back-translation table |
| Reviewer brief and sign-off form | Google Form | Script check (edits, hook choice) and final QA (brand.md §5 part E) |
| CapCut project templates | CapCut | 9:16 (and 4:5): safe-zone guides, right-to-left caption preset in IBM Plex Sans Arabic, end card |
| Voice library | ElevenLabs | 1–2 tested voices for each dialect × gender (Najdi M/F, Hijazi M/F, Emirati M/F, Levantine M/F), each approved by that dialect's reviewer |
| Adaptation note | Google Doc | English line → Arabic line → back-translation → why |
| Split-test guide | PDF | §3 |
| Delivery and confirmation emails | Email snippets | brand.md §4 |
| Order tracker | Google Sheet | Order, T0, the stage timestamps, reviewer, minutes per stage, delivered at, read-out, result, upsell |
| Correction log | Google Sheet | Dialect · wrong · right · why · reviewer. This becomes the house style guide |

---

## 5. SOP 2: Native reviewer recruiting and QA

**Target:** 1 primary and 1 backup reviewer for **Najdi, Hijazi, Emirati and Levantine**, which is 4–8 people. Start with 3 primaries (Najdi, Emirati, Levantine) and add Hijazi and the backups once the first orders arrive.

**Where to find them:**
- **Upwork**: client fee 5% plus a $0.99–14.99 contract fee ([pricing](https://www.upwork.com/pricing), [contract fee](https://support.upwork.com/hc/en-us/articles/26106318334611-Contract-Initiation-Fee)).
- **Mostaql** ([mostaql.com](https://mostaql.com)): an Arabic freelance marketplace with escrow. **Client fees aren't clearly published**; check before posting ([third-party review](https://www.jobbers.io/mostaql-vs-khamsat-vs-jobbers-best-arabic-freelance-platform-2026-complete-review/)).
- LinkedIn posts in Gulf marketing groups, and referrals from the first reviewers.

**Market anchor:** one Upwork post pays a native Saudi reviewer [$5 per ad-script document](https://www.upwork.com/freelance-jobs/apply/Native-Saudi-Arabic-Proofreader-Reviewer-Needed-For-Scripts_~022063435680240976426/). **$15 per ad** pays for *two* checks (script and final video) and a named sign-off, so it should attract better people.

**The job post (summary):**
> Native **[Najdi / Hijazi / Emirati / Levantine]** speaker to review short Arabic video ad scripts and finished 30–60 s videos for D2C brands. Two checks per ad, each about 10–15 minutes, each returned within 12 hours. **$15 per ad, $5 per re-check.** About 10–40 ads a month, growing. You must have grown up speaking the dialect and know current social media slang. Your first name, city and dialect appear on the sign-off we send to clients (with your consent). Paid 10-minute test first.

**The 10-minute paid test** ($10 each, estimate; budgeted in `numbers.json` startup). Send the version for the candidate's dialect.

> ⚠️ **Have one trusted native speaker of each dialect validate this test and its answer key before you use it.** I wrote the planted errors from general knowledge, not as a native speaker.

**Part 1 (3 min): adapt a hook.** *"Rewrite this for a woman aged 25–35 in [Riyadh / Jeddah / Dubai / Amman], in the dialect she speaks, as the first line of a skincare ad: 'Stop wasting money on serums that don't work. 3 weeks. Real results. Shop now.'"*
**Pass:** dialect wording, feminine forms (e.g. "اطلبي" rather than "اطلب"), not a literal translation, and short enough for 2 seconds.

**Part 2 (4 min): find and fix the problems.** Each candidate gets the version for their dialect. Each script has 5 planted issues.

*Najdi / Saudi version:*
```
لماذا تضيعين فلوسك على سيروم ما ينفع؟
جربي هالسيروم وسوف تشوفين الفرق
النتيجة كتير واضحة بعد ثلاث أسابيع
اطلب الآن والتوصيل مجاني
```
Key: ① لماذا → ليش (MSA) · ② سوف → بـ/راح, e.g. "وبتشوفين" (MSA future) · ③ كتير → مرة (Levantine word in a Saudi script) · ④ اطلب → اطلبي (wrong gender) · ⑤ الآن → الحين (MSA). Bonus: ثلاث أسابيع → ثلاثة أسابيع.

*Levantine version:*
```
وش رأيك تجربي هالسيروم؟
الحين صار عندك الحل
النتيجة مرة حلوة
سوف تلاحظين الفرق
اطلب الآن
```
Key: ① وش → شو (Gulf) · ② الحين → هلّق (Gulf) · ③ مرة → كتير (Gulf intensifier) · ④ سوف تلاحظين → رح تلاحظي (MSA future, plus a Gulf feminine ending) · ⑤ اطلب الآن → اطلبي هلّق (gender and MSA).

*Emirati version:* adapt the Najdi version. Plant شو/وش and وايد/مرة swaps, ask the validator to confirm the key, and add one Levantine word.

**Part 3 (3 min): ear and back-translation.** Play a 20-second AI voice clip in their dialect with 1 mispronounced brand name and 1 unnatural stress. Ask them to note both, and to write a one-line English back-translation of their Part 1 hook.

**Scoring, out of 10:**
- Part 1: 3 points, for dialect, gender and punch.
- Part 2: 1 point per issue found and fixed, up to 5.
- Part 3: 2 points.

**Hire at 8 or more**, with **zero MSA in Part 1**.

**Automatic fail:** they "correct" the script *into* formal Arabic, add diacritics everywhere, can't write an English back-translation, or miss the gender error.

**Onboarding (30 minutes, paid as 1 ad):** the brand.md checklist, the correction log, the 12-hour turnaround, the sign-off form, and an NDA or confidentiality clause covering unreleased client ads. Get **consent to show their name and city** on sign-offs, and agree the backup arrangement.

**Ongoing QA:**
- **Each month,** re-check 1 delivered ad per reviewer with the *other* reviewer of the same dialect, if there is one. Disagreements go into the correction log.
- **Track** turnaround time, client rewrite requests per reviewer, and any ad flagged by a client's own native speaker.
- **Two misses in a month** (late, or a client-found error): move them to backup and promote the backup.
- **Pay** weekly through the platform, and keep it on the platform.

---

## 6. Tech stack (day 1, fixed ≈ $42 a month)

| Tool | Job | Price | Source |
|---|---|---:|---|
| **ElevenLabs Creator** | Dialect AI voice, commercial licence on paid plans | **$22/mo** (121K credits, about 26 ads) | [pricing](https://elevenlabs.io/pricing/api) · [commercial use](https://elevenlabs.io/docs/help-center/legal/can-i-publish-the-content-i-generate-on-the-platform.md) |
| **CapCut Pro** | Edit, captions, templates | **$19.99/mo** (varies by region and store) | [pricing](https://capcut.com/pricing) |
| **Fixed subtotal** | | **≈ $41.99/mo** | |
| Stripe Payment Links | Checkout for the $95 pilot and pack; invoices for retainers | No monthly fee; 2.9% + AED 1, +1% international card, +1% currency conversion | [Stripe UAE](https://stripe.com/de-ae/pricing) |
| Claude or another LLM | Transcreation drafts | ≈ $0.25/ad on the API (pay as you go) | CFO sources |
| Tally or Google Forms | Intake and reviewer forms | Free tier | n/a |
| Google Drive / Sheets / Docs | Files, tracker, logs, templates | Free tier | n/a |
| Loom | Prospect teardowns (under 2:30) | Free tier; check the current recording limits | n/a |
| Landing page + domain + email | nativecut.studio / .co | In the CFO's $25/mo budget line | n/a |
| Upwork / Mostaql | Reviewer contracts and payment | 5% + contract fee on Upwork; Mostaql: check | above |

**Upgrades and their triggers:**
- **ElevenLabs Pro ($99/mo, 600K credits):** when you go past about 26 ads a month on Creator.
- **A second CapCut seat:** when the editor joins.

## 7. Capacity triggers: when to hire a contract editor

**Hire the editor when either of these happens first:**
1. **Forecast production hours for next month exceed 110** (from the tracker: ads booked × measured minutes per ad), **or**
2. **You sign retainer client #6 and measured time per ad is still above 1.25 hours.**

| | Production hours | Retainer clients at the trigger |
|---|---|---|
| At the CFO's current estimates | 16 h per retainer + pilots and packs | **6–7** |
| If the SOP hits its targets (about 8.4 h per retainer) | | about 13 |

**The editor's role:**
- **Takes:** SOP stages 4–5 (voice assembly and the edit with right-to-left captions) from your approved script, using the CapCut templates.
- **You keep:** intake, transcreation, reviewer handoffs, final check and delivery, about **35–45 minutes per ad**.

**Rate:** Upwork postings for short-form and paid-ad CapCut editors show **$10–27/hour**, with $20–40 for experienced, US-only roles ([examples](https://www.upwork.com/freelance-jobs/apply/High-Converting-DTC-Video-Editor-Meta-TikTok-YouTube-Ads_~021990667287842873669), [2](https://www.upwork.com/freelance-jobs/apply/Video-Editor-Short-Form-Social-Ongoing-Contract-Day-Week_~022066423941202956227/)). **Pay per ad**, about **$12 per ad** (estimate: 0.6 h × $20/h), so cost scales with volume.

**Effect** (cfo_funnel what-if, editor at $12 per ad, founder at about 0.45 h per ad):
- the retainer still clears **64% margin** after your time and the editor;
- your hours fall to **about 4.4 per retainer**;
- 140 hours would cover far more clients than outreach can bring in. **The constraint moves from production to sales.**

**Hiring the editor:** a paid test, re-cutting one demo ad from the template with the right-to-left caption checks. The pass mark is no caption-order errors on a phone. Have a backup editor before Ramadan week.

**Second trigger:** a second editor or a second transcreator when forecast hours exceed 110 *again* with the editor in place, or before Ramadan or White Friday if bookings exceed about 2× normal.

---

## 8. Rota

| Phase | Founder week (about 45 h) | Reviewers | Editor |
|---|---|---|---|
| **Launch (30 Nov–31 Jan), 0–3 retainers + pilots** | Outreach 15 h · production 10–20 h · admin and delivery 5 h · building templates (December) | 3 primaries, 2–10 ads a week | none |
| **At plan (8 retainers)** | Production about 25–30 h at current estimates (about 17 h if the SOP targets hold) · outreach 5 h · account management 5 h | 4 primaries + backups, about 15–20 ads a week | from client #6 or the 110 h trigger |

GCC weekends differ: reviewers in KSA are off Friday–Saturday, in the UAE Saturday–Sunday. Keep a reviewer for each dialect available on the weekend for Ramadan-week orders, or don't take 48-hour orders that land then.

---

## 9. Licences, tax, contracts and rights (checklist; not legal advice, confirm each one)

**Where you live and invoice from decides most of this. Tell me your country and I'll narrow the list.**

| Item | What to check | Official / source |
|---|---|---|
| **Business licence (UAE)** | A freelance permit or free-zone licence for media/marketing activity. Reported at **about AED 5,750–15,000 a year** depending on the zone (SHAMS, RAKEZ, DDA, twofour54). Some Dubai zones reportedly paused individual permits in 2026 | [Middle East Briefing](https://www.middleeastbriefing.com/news/uae-freelance-licence-visa-costs-requirements-2026/), [Khaleej Times](https://www.khaleejtimes.com/life-and-living/visa-and-immigration-in-uae/freelance-visa-in-uae-explained-types-cost-eligibility). **Add the real fee to `numbers.json` startup** |
| **Business licence (KSA)** | The Saudi freelance document (freelance.sa) or a commercial registration. I didn't confirm eligibility | [freelance.sa](https://freelance.sa) |
| **VAT** | Mandatory registration above **AED 375,000** (UAE) or **SAR 375,000** (KSA) of taxable supplies over 12 months; voluntary from 187,500. Year-1 revenue in the CFO plan is about **$68K ≈ AED 251K**, below the mandatory line. **Selling cross-border (for example, to Saudi clients from the UAE) has its own rules; ask an accountant** | [UAE FTA](https://tax.gov.ae/en/content/mandatory.registration.aspx), [ZATCA](https://zatca.gov.sa/en/HelpCenter/FAQs/Pages/FAQ_024.aspx) |
| **Client terms** | Who owns the localized ad (the client does, once paid); our right to show it publicly only with written consent; that the client confirms they hold the rights to the footage, music and claims; the guarantee conditions (minimum spend, test method, 14 days) | A lawyer's template |
| **Reviewer and editor contracts** | Confidentiality for unreleased ads; consent to show reviewer name and city; IP assignment of their edits | Platform contract plus an addendum |
| **AI voice rights** | ElevenLabs: commercial use only on **paid** plans; free-plan output can't be used commercially. **Cloning a real person's voice needs their written consent** | [ElevenLabs help](https://elevenlabs.io/docs/help-center/legal/can-i-publish-the-content-i-generate-on-the-platform.md), [terms](https://elevenlabs.io/terms-of-use-eu) |
| **Music** | Keep the client's original licensed music bed. Don't add CapCut library tracks to paid ads unless the track is licensed for commercial ad use (check CapCut's terms) | CapCut terms |
| **Data protection** | Client files and reviewer personal data fall under the UAE or KSA PDPL. Store files in one place, share links privately, and delete raw files 90 days after delivery unless the client asks you to keep them | marketing.md compliance note |
| **Advertising claims** | Flag health, cosmetic and supplement claims for the brand to clear locally (brand.md §5 part B) | n/a |
| **Insurance** | Optional professional indemnity cover for a creative service. Get a quote once retainers start | Local broker |

---

## 10. Risk register

| # | Risk | Likelihood | Impact | Plan |
|---|---|---|---|---|
| 1 | Reviewer late or unavailable (illness, weekend, Ramadan) | High | High: breaks the 48 h promise | A backup for each dialect; the 12 h service level; switch to the backup at T+36 h; no unreviewed deliveries |
| 2 | CapCut breaks right-to-left caption order (numbers, Latin brand names) | Medium | High: public embarrassment | Day-1 render test; check every line on a phone; fallback to typed Arabic layers or image overlays |
| 3 | ElevenLabs voice sounds off in a dialect, or is unavailable or changes | Medium | High | A reviewer-approved voice library; test new voices before use; human voice actor add-on as the fallback; keep the WAV masters |
| 4 | Time per ad runs well above estimate | Medium | High: margins and capacity collapse (+15% unit costs takes the margin from 44% to 36%) | Log minutes per stage; tighten templates; editor trigger at 110 h |
| 5 | Talking-head ads sold without lip-sync, so they look dubbed | Medium | Medium | The intake gate (SOP stage 1); offer the lip-sync add-on or decline |
| 6 | A client's own native speaker rejects the dialect | Medium | Medium | Rewrite before spend (the guarantee); log the correction; review the reviewer |
| 7 | Pilot losses pile up: many lose, none convert | Medium | Medium | Break-even is about 2.6% pilot → pack; watch the 14-day conversion (marketing.md §7); fix quality before more outreach |
| 8 | Ramadan rush: too many orders in late January | High (if outreach works) | High | Last pre-Ramadan pilot booking 22 January; rush capped at 2 a week; editor backup before February; no new pilots 1–7 February |
| 9 | Licence, VAT or PDPL problem from invoicing before registering | Medium | High | Register before the first invoice; get an accountant to check cross-border VAT; outreach compliance rules (marketing.md) |
| 10 | IP complaint: music, footage or a published teardown | Low | High | Client warrants the rights; no re-cuts published without permission; no library music in paid ads unless licensed |

---

## Open questions (only you can answer)
1. **Which country will you register and invoice from?** It decides the licence, the VAT treatment and the fees.
2. **Your real hourly value**: the CFO uses $30.
3. **Real reviewer rates** after the first job post, and the Mostaql fees.
4. **Measured minutes per stage** for the first 10 ads. Then re-run `/founder-cfo`.

Next: `/founder-launch`, to turn this, marketing.md and brand.md into the dated launch plan.
