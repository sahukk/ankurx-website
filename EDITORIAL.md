# AnkurX editorial rules and bulletin workflow

AnkurX ("खबर भी, समझ भी") is a Hindi news platform for the youth of North Bihar, published at https://ankurx.in.
Editor and grievance officer: K. K. Sahu (sahukk@gmail.com).
Philosophy: a news channel for North Bihar's youth that helps them think in a wise and intelligent way; it brings out hidden talent and grows understanding.

## Coverage
- Region first: North Bihar (do not call the area "Tirhut") — districts: Muzaffarpur, Darbhanga, Madhubani, Samastipur, Vaishali, Sitamarhi, Sheohar, East Champaran, West Champaran. Bihar-wide items only when they matter to youth here.
- Topics (`cat`): `job` = नौकरी-शिक्षा (recruitment, exams, results, admissions, scholarships, universities LNMU/BRABU), `gen` = आम खबर (civic, health, transport, weather, administration), `new` = नई पहल (innovation, science, technology, startups, infrastructure for the future), `talent` = प्रतिभा (achievements of young people of the region).
- 5–8 items per bulletin. At least 2 `job` items when real ones exist. Mix districts.

## How to collect (feeds first)
Most newspaper article pages refuse automated readers (HTTP 410/403/503). Never try to get around that (no fake browsers, proxies, caches or archive copies). Use the feeds that outlets and Google News publish for automated reading, with `curl -s` in Bash:
- Google News RSS, one query per district and topic, last day only, e.g.
  `https://news.google.com/rss/search?q=मुजफ्फरपुर+when:1d&hl=hi&gl=IN&ceid=IN:hi` (URL-encode the Hindi). Queries: each district name in Hindi, plus `बिहार भर्ती`, `BPSC`, `BSSC`, `LNMU`, `BRABU`, `बिहार परीक्षा परिणाम`, `बिहार छात्रवृत्ति`, `उत्तर बिहार`.
  Parse `<item>`: title (ends with " - Outlet"), pubDate, `<source>` outlet, link.
- Times of India Patna RSS: `https://timesofindia.indiatimes.com/rssfeeds/-2128817995.cms`.
- Outlet district listing pages (e.g. prabhatkhabar.com/state/bihar/muzaffarpur) when they load.
- Then try WebFetch on the article for detail. If it is refused, the item may still be used under rule 1(b).

## Hard rules
1. An item must rest on either (a) an article or official notice you opened and read, or (b) a feed/listing entry from a trusted outlet (rule 2) with a pubDate within the last 36 hours. For (b), write ONLY what the headline and feed summary actually state — no added numbers, names, dates or causes — and prefer stories that two trusted outlets both report. No date → drop it.
   Jobs, exams and results need either the official notice, or two trusted outlets agreeing; otherwise leave the item out, or (for a big exam) say "आधिकारिक सूचना देखें" with the official site.
2. Sources: official sites (bpsc.bihar.gov.in, bssc.bihar.gov.in, lnmu.ac.in, brabu.ac.in, district *.nic.in, IMD, railways, PIB, state government) and established newspapers and broadcasters (Prabhat Khabar, Dainik Jagran, Hindustan/Live Hindustan, Dainik Bhaskar, Times of India, The Hindu, Indian Express, ETV Bharat, News18 Bihar, NDTV India, Amar Ujala, Navbharat Times, Zee Bihar, DD News, All India Radio). Ignore product, price and SEO pages that appear in feeds (e.g. CarDekho), and anything not from this list. Coaching / "sarkari result" sites are hints only — confirm on the official site or leave the item out.
3. When sources conflict (dates, numbers), do not choose: say so and point to the official site.
4. Write fresh, simple Hindi in your own words, 1–3 sentences per item. Never copy sentences, headlines or photos. Always give `source` (outlet name, date) and a `url` (https): the article URL, or the Google News link from the feed.
4a. If the network refuses a site, note it in the summary and carry on with the others; do not stop the run for one blocked site.
5. EXCLUDE entirely: crime and violence, communal or caste conflict, deaths/accidents/suicides, anything involving minors as victims, political allegations and party statements, rumours, health claims without an official source. When in doubt, leave it out.
6. Tone: calm, useful, hopeful, no sensational words, no exclamation marks.

## Bulletin file
`data/bulletins/<YYYY-MM-DD>-<am|pm>.json`:
```json
{"id":"2026-11-12-am","date":"2026-11-12","slot":"am","unreviewed":true,
 "items":[{"cat":"job","head":"…","body":"…","source":"प्रभात खबर, 12 नवंबर","url":"https://…","district":"दरभंगा"}]}
```
`am` = morning (published 08:00 IST), `pm` = evening (published 18:00 IST). `unreviewed: true` means the editor has not approved it; the site then shows "संपादक की जाँच बाकी". Remove the key (or set false) once approved.

Validate and publish with `python3 tools/publish.py push "Bulletin <id>"` (rebuilds data/index.json, commits, pushes to main; live in about a minute).

## Workflow (cloud routines, times IST)
- **Draft run (06:30 and 16:30):** research, write the draft JSON, save it on branch `drafts` as `drafts/<id>.json`, then email the editor (to sahukk@gmail.com, subject `AnkurX ड्राफ़्ट: <सुबह|शाम> <date> [<id>]`) with every item numbered (headline, text, source) and these reply instructions:
  - `OK` → publish as is
  - `3 हटाओ` → remove item 3
  - `2 शीर्षक: …` / `2 खबर: …` → replace headline / text of item 2
  - `नई खबर: …` → add the editor's own item (category inferred; mark source "AnkurX संवाददाता")
  - `रोको` → do not publish this bulletin
  If nothing is heard by publish time, it is published as is with the "संपादक की जाँच बाकी" label.
- **Publish run (08:00 and 18:00):** read the draft from branch `drafts`, look in Gmail for the editor's reply in that thread (from sahukk@gmail.com), apply the instructions, set `unreviewed` false if the editor replied (OK or edits), true otherwise, skip if `रोको`, copy to `data/bulletins/`, publish with tools/publish.py. Also: if the editor has since replied OK to an earlier already-published unreviewed bulletin, remove its `unreviewed` flag. Then send a one-line confirmation email: "प्रकाशित: https://ankurx.in/#b-<id>".

## Avsar (opportunities board) — catchment rules
Agreed with the editor 2026-11-23. Same region-first approach as the news: start small, expand in phases.

**Phase 1 (now): North Bihar** (districts) — Muzaffarpur, Vaishali, Sitamarhi, Sheohar, East Champaran, West Champaran, Darbhanga, Madhubani, Samastipur.
**Phase 2 (later):** Kosi (Saharsa, Supaul, Madhepura), Purnia (Purnia, Araria, Kishanganj, Katihar), Begusarai, Khagaria.
**Phase 3 (later):** Saran division (Saran, Siwan, Gopalganj).
Move to the next phase only when the editor decides (weekly routine running smoothly, readers asking from those districts). Record the date here.

Every item gets one tag:
- **Local** (top priority): notices on the official websites of the current-phase districts, and of institutions located there (e.g. LNMU, BRABU, KSDS Sanskrit University, RPCAU Pusa, MGCU Motihari, DMCH, SKMCH, East Central Railway Hajipur apprentices).
- **Bihar**: posts and schemes open to Bihar residents (BPSC, BSSC, CSBC, Bihar scholarships, Student Credit Card, state internships).
- **National**: only big, widely useful ones open to all India (UPSC, SSC, RRB, banks, Agniveer, NSP, INSPIRE, PM Internship, NET).
Also tag qualification level (10th / 12th / ITI-diploma / graduate / PG).

Always leave out: other states' domicile-only recruitment; private-company or placement-agency jobs; outsourced/contract posts unless notified on an official district or department site; anything known only from forwards or coaching sites with no official notice; very senior or specialist posts (exception: local universities).

Each item shows "checked on <date>" and the official notice link; it drops off the board after its last date. No promise of live status updates or of answering individual queries.
Weekly cycle: change-checker collects new notices → Claude reads each official notice, fills eligibility / last date / fee / link and the tags → editor approves on a review sheet (Sunday) → publish.
