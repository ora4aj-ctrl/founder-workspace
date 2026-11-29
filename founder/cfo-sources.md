# CFO sources

Where every input in `numbers.json` and `cfo-inputs.json` comes from. **ESTIMATE** means the founder has not confirmed it, so replace it with a real number and re-run.

| Input | Value | Source / reasoning |
|---|---|---|
| LLM transcreation per ad | $0.25 | Anthropic API price list (cached 2026-11-03): Claude Opus 5.5 $4 / $20 per million input/output tokens. One ad is about 3K tokens in and 3K out per draft (≈ $0.07); 3 drafts ≈ $0.22, rounded to $0.25. On a $20/month chat subscription it becomes a fixed cost instead. |
| AI voice per ad | $0.85 | [ElevenLabs pricing](https://elevenlabs.io/pricing/api): Creator $22/month for 121K credits ≈ $0.00018 per credit. **ESTIMATE**: a 30–60 s script is about 900 characters, and with 4–5 takes per ad that is about 4,500 credits ≈ $0.82. Assumes about 1 credit per character on your chosen model, so check it in your dashboard. Creator covers about 26 ads a month; above that, Pro is $99/month for 600K credits. |
| Editing tool | $19.99/month | [CapCut pricing](https://capcut.com/pricing) and a third-party review of the US Pro price. Prices vary by region and store ($7.99–19.99). |
| Native reviewer per ad | $15.75 ($15 + Upwork's 5% client fee, [Upwork pricing](https://www.upwork.com/pricing)) | **ESTIMATE**. Market references: one Upwork post pays a native Saudi reviewer [$5 per ad-script document](https://www.upwork.com/freelance-jobs/apply/Native-Saudi-Arabic-Proofreader-Reviewer-Needed-For-Scripts_~022063435680240976426/); Fiverr Arabic proofreading runs [$5–10 per 500 words](https://fiverr.com/thearabicstudio/do-arabic-proofreading-proofread-arabic-texts-by-a-native-arabic-proofreader); Fiverr gives a general $25–75/hour range for [Arabic experts](https://www.fiverr.com/hire/arabic). Reviewing the script **and** listening to the voiceover and captions in a video, then writing a signed note, takes roughly 20–30 minutes. $15 sits at the low end of the hourly range. |
| Reviewer per rewrite round | $5.25 (incl. Upwork 5%) | **ESTIMATE**: a re-listen and re-check, about one third of a full review. |
| Card fees | 4.9% + $0.27 | [Stripe UAE](https://stripe.com/de-ae/pricing): 2.9% + AED 1 (≈ $0.27), plus 1% for non-UAE cards and 1% for currency conversion ([Stripe support](https://support.stripe.com/questions/how-much-does-stripe-cost-in-the-uae)). Assumes a foreign card in a non-AED currency, the worst case. A third-party reseller lists the same rates plus 5% VAT on the fee. Your rate depends on where the business is registered. |
| Founder hourly value | $30/hour | **ESTIMATE**, the founder should set this. It sits inside Fiverr's $25–75/hour band for Arabic experts and is roughly what it would cost to pay a freelance editor instead. |
| Hours per pilot ad | 2.0 h | **ESTIMATE**: brief and onboarding 0.3 h, transcreation review 0.3 h, voice takes 0.25 h, edit and right-to-left caption timing 0.75 h, QA, delivery and test-plan email 0.4 h. Time it on your first 5 ads. |
| Hours per pack or retainer ad | 1.5 h | **ESTIMATE**: as above, without per-ad onboarding. |
| Rewrite round | 0.5 h, 1 round on average | **ESTIMATE**. |
| Remix (new hook or angle) | 1.2 h | **ESTIMATE**: a new script section, re-voice and re-edit, re-review. |
| Website, domain, email | $25/month | **ESTIMATE**. |
| Productive hours per month | 140 | **ESTIMATE**: about 35 hours a week of production, with the rest going to sales and admin. |
| Retainer life | 3 months | **ESTIMATE**: no data yet. This is the number real clients will reveal fastest. |
| Business licence or permit | not included | **UNKNOWN**, and it depends on country. A UAE freelance permit or free-zone licence is a real yearly cost; add it to `startup` in `numbers.json`. |
| Ramp (retainer clients by month) | 0,1,1,2,3,4,5,6,7,7,7,7 | **ESTIMATE**, capped at capacity (7 retainers at 19.4 h in 140 h). Sanity check: the 20-buyer quick panel had 12 of 20 say they'd try a $75 pilot, but almost all said they would only move to a pack after a winning test. If 1 in 3 pilots becomes a retainer (an assumption, not data), one new retainer a month needs about 3 pilots a month. With a 3-month retainer life, holding 6–7 clients means replacing about 2 a month plus growth, so roughly 3 new retainers and about 9 pilots a month by month 6. Simulated buyers overstate this, so treat the ramp as optimistic. |
| Sales tax | not included | Revenue is before tax. UAE VAT is 5% and Saudi VAT is 15%; check with an accountant whether you must register and charge it. |
