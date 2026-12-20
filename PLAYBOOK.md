# NairaTrack social posting playbook

Weekly automation for NairaTrack's Instagram, Facebook and YouTube, posted through Metricool.

## Accounts
- Metricool brand: **NairaTrack**, blogId `7104314`, timezone `Europe/Helsinki`.
- Networks: Instagram (@nairatrack), Facebook, YouTube. Post every item to **all three**. Post to no other brand or account.
- Plan limit: Metricool free plan, about 20 posts a month. We run **5 posts a week for 4 weeks = 20 posts**, then stop.

## Schedule
| Week | Dates (Helsinki) | Status |
|---|---|---|
| 1 | Sat 10 Oct – Thu 15 Oct 2026 | Done (posts 01, 02, 03, 05, 06 in `week1/`) |
| 2 | Mon 19 – Fri 23 Oct 2026 | Done (posts 01–05 in `week2/`) |
| 3 | Mon 26 – Fri 30 Oct 2026 | Done (posts 01–05 in `week3/`) |
| 4 | Mon 2 – Fri 6 Nov 2026 | Done (posts 01–05 in `week4/`). Series complete |
| 5 | Mon 7 – Fri 11 Dec 2026 (month 2, week 1) | Done (posts 01–05 in `week5/`), run on request on 6 Dec 2026 |
| 6 | Mon 14 – Fri 18 Dec 2026 (month 2, week 2) | Done (posts 01–05 in `week6/`), scheduled 13 Dec 2026 |
| 7 | Mon 21 – Fri 25 Dec 2026 (month 2, week 3) | Done (posts 01–05 in `week7/`, incl. Christmas Day post), scheduled 20 Dec 2026 |
| 8 | Mon 28 Dec 2026 – Fri 1 Jan 2027 (month 2, week 4) | To do |

- One post per day, Monday to Friday, at **20:52 Europe/Helsinki** (18:52 Lagos time).
- Week 2 reuses the unused card `week1/04_part_payment` (part-payment wahala) as one of its 5 posts; render it into `week2/`.
- Month 1 (weeks 1–4) is complete. Month 2 (weeks 5–8) confirmed by the owner on 6 Dec 2026. After week 8 is scheduled, do nothing more until the owner confirms another month.

## Content rules
- Audience: Nigerian small business owners (market vendors, fashion designers, retailers, clinics, travel agents, etc.).
- Every post: **hit one pain point, then present NairaTrack as the solution.** Light Nigerian/Pidgin flavour is welcome ("wahala", "I go pay you next week").
- Base pain points on what Nigerian business owners search for: receipt templates, invoice generators, customers owing money, part payments, lost paper receipts, fake bank alerts, record keeping, tracking sales, looking professional.
- Facts about NairaTrack (from nairatrack.com): digital receipts sent on WhatsApp, SMS, Telegram or email; automatic payment reminders; tracks payments and outstanding balances; dashboard; customer management; AI support assistant in English and Pidgin; referral bonus. Don't claim features beyond these.
- **Do not** mention user numbers or counts, prices, or "free trial" / "7-day trial".
- CTA: send people to the website and let them decide. Mostly **nairatrack.com.ng**, sometimes **nairatrack.com**. Phrases: "Visit", "Go to", "Try it at", "Switch at".
- No Claude or AI branding anywhere in posts.
- Topics already used (don't repeat): "I go pay you next week" (debtors/reminders); "But I paid you already" (lost paper receipts); receipt template search; part-payment balance; "A bank alert is not a receipt"; "Still writing receipts in a notebook?"; "Who is owing you right now?" (outstanding balances dashboard); "Show me your sales for last month" (record keeping); "Your customers are scattered everywhere" (customer management); "Customer in Abuja, you in Lagos" (online sellers, receipts on WhatsApp/SMS/Telegram/email); "Big order. Rough receipt." (looking professional); "Your sales girl collected ₦15,000. Where is the record?" (staff collecting money); "December rush: can you track who paid?" (busy season tracking); "Abeg, how I go send this receipt?" (support assistant in English/Pidgin); "Your friend still dey write receipt for paper?" (referral bonus); "Tax time. Where are your records?" (2026 tax rules, records in one dashboard); "Na ₦20,000 we agree o, not ₦25,000!" (price disputes, receipt as proof); "200 payment screenshots is not a record" (payments by customer, balances); "Tired of begging customers for your own money?" (awkward debt chasing, automatic reminders); "The bank asks: Show us your sales" (records for loans/investors/supplier credit); "I don send am. E dey pending." (pending/failed transfers); "Invoice or receipt? Know the difference." (invoice vs receipt explainer); "You sold plenty. Where the money go?" (monthly takings, dashboard); "Your phone fell inside water. Your records?" (records lost with a phone); "How much did your business really make this year?" (year-end review); "₦45,000 just entered. Who sent it?" (unidentified transfers, matching payments to customers); "Christmas credit today. January wahala tomorrow." (festive credit sales, reminders); "Abeg, resend that receipt from March." (finding and resending old receipts); "Shop money or your money?" (mixing business and personal money); "My office needs a proper receipt to refund me." (corporate customers, receipts for reimbursement); Tip: "Take a deposit before you start any custom order."; Tip: "Remind customers before the due date, not after."; Tip: "Give a receipt for every payment. Even ₦2,000."; Tip: "A few customers bring most of your money. Know them."; Christmas tip: "Start January knowing who owes you." (year-end balance list).

## Design
- Brand: NairaTrack logo badge (`tools/logo_circle.png`), green `(38,150,33)`, dark green `(24,110,22)`, navy `(12,35,41)`, light green `(236,247,234)`, white. Font: Inter (`/usr/share/fonts/opentype/inter/`).
- Cards: 1080×1350, logo badge top-left, small tag pill, big headline, supporting line, CTA pill at the bottom, footer line "Digital receipts & payment tracking for Nigerian businesses". See `tools/make_cards.py` for the helper functions (`base`, `tag`, `block`, `footer`) and six worked examples. For a new week, copy it to `weekN/make_weekN.py`, keep the helpers, replace the post sections, run `python3 weekN/make_weekN.py weekN`.
- Vary backgrounds across the week (navy, white, green, light green).
- Check every card by looking at it: no text overflow or overlap, CTA pill clear.
- Videos: `python3 tools/make_vertical.py weekN weekN name:R,G,B ...` (R,G,B = that card's background colour). Produces 1080×1920 9:16 MP4s, 7 s, silent AAC track, text fully visible, CTA pop + pulse. These fit Instagram Reels, Facebook Reels and YouTube Shorts.

## Publishing (Metricool createScheduledPost)
- Commit and push `weekN/` to `main` first. Media URL: `https://raw.githubusercontent.com/Harrisonoriahi/nairatrack-social/main/weekN/<file>.mp4`.
- Providers: instagram, facebook, youtube.
- `instagramData`: `{"type":"REEL","showReelOnFeed":true,"isAiGenerated":false}`
- `facebookData`: `{"type":"REEL"}`
- `youtubeData`: `{"title":"<search-style title> #Shorts","type":"short","privacy":"public","tags":[...],"category":"PEOPLE_BLOGS","madeForKids":false}` (title under 100 characters).
- `videoCoverMilliseconds`: 2000 (so the thumbnail shows the full design).
- Caption: repeat the text from the image first (headline + supporting line) so people who can't play the video can still read it, then 1–2 short lines on the solution, the CTA line "👉 <phrase> nairatrack.com.ng", then 5 hashtags, e.g. #NigerianBusiness #SmallBusinessNigeria #LagosBusiness #DigitalReceipts #ReceiptTemplate #InvoiceNigeria.
- Before scheduling, check `getScheduledPosts` for the week so nothing is doubled. After scheduling, confirm each result's media became a `static.metricool.com` URL.

## YouTube title style (month 2 onwards, agreed 6 Dec 2026)
- Hyper-focused, written like what people type into search, ending in `#Shorts`, under 100 characters. Examples: "How to send a receipt on WhatsApp in Nigeria #Shorts", "Invoice vs receipt: what's the difference? #Shorts", "How to track customers owing you money #Shorts". (Month 1 used "<hook> | NairaTrack #Shorts".)

## Log
- Week 1: 01 published 10 Oct (IG, FB, YT). 02, 03, 05, 06 scheduled 12–15 Oct at 20:52.
- Week 2: 01 part payment (reused), 02 who is owing you, 03 sales records, 04 customers scattered, 05 online seller receipt scheduled 19–23 Oct at 20:52 (IG, FB, YT). Metricool ids 393128090, 393128105, 393128126, 393128151, 393128168.
- Week 3: 01 receipt is your brand, 02 staff collected money, 03 December rush, 04 help in Pidgin, 05 tell your people (referral) scheduled 26–30 Oct at 20:52 (IG, FB, YT). Metricool ids 398957506, 398957526, 398957543, 398957559, 398957576.
- Week 4: 01 tax records, 02 price dispute, 03 screenshots not a record, 04 stop begging (reminders), 05 bank asks for sales scheduled 2–6 Nov at 20:52 (IG, FB, YT). Metricool ids 412728806, 412728813, 412728825, 412728833, 412728837. 4-week series complete.
- Week 5 (month 2, week 1): 01 transfer pending, 02 invoice vs receipt, 03 where the money go, 04 phone records, 05 year-end review scheduled 7–11 Dec at 20:52 (IG, FB, YT), with search-style YouTube titles (e.g. "Invoice vs receipt: what's the difference? #Shorts"). Metricool ids 456280803, 456280836, 456280861, 456280879, 456280900.
- Week 6 (month 2, week 2): 01 who sent it, 02 Christmas credit, 03 resend receipt, 04 shop money, 05 office receipt scheduled 14–18 Dec at 20:52 (IG, FB, YT). Metricool ids 465980740, 465980754, 465980766, 465980774, 465980782.
- Week 7 (month 2, week 3): reworked on 20 Dec at the owner's request into one business tip per post with NairaTrack as the solution, CTA "Visit nairatrack.com.ng": 01 deposit, 02 remind early, 03 every payment, 04 top customers, 05 Christmas year-end list, 21–25 Dec at 20:52 (IG, FB, YT). Metricool ids 476939225, 476939240, 476939261, 476939286, 476939310.
