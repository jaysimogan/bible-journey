# TLW Family Bible Devotion

Family devotion web app. Live: https://jaysimogan.github.io/bible-journey/ (public repo, main branch, root).

## Build and publish
- Edit files in `src/`, never `index.html` by hand. Run `python3 build.py`, then commit both.
- Before publishing: open index.html in a browser, walk one full night, check the console is clean.
- Publishing is live for the family. Ask before pushing to main.

## Hard rules
- NEVER commit the family code or the family join link. This repo is public.
- NEVER change the sync format, FORM_URL, FORM_ENTRY, READ_URL or localStorage keys without a migration: the family's stamps and journal depend on them.
- Sync: Google Form writes, linked Sheet reads, AES-GCM encrypted with the family code (see main.js.part).
- English only. NLT text: keep within Tyndale fair use (500 verses, under 25% of the work, no complete book) and keep the attribution notice.
- Facts shown to the family must be verified, with a source. No invented facts.
- Works without any AI service. Chrome on iPad, iPhone, Android, Mac, Windows.

## Users
Leaders rotate: Dad, Mom, Kuya (teen), Achii (child). Chibii (toddler) is Sound Crew.
Tone: simple and deep, engaging but not gimmicky. Rejected: lift-off animation, robot voice, act-it-out, point-and-say.

## Nightly flow (v1.3, 7 steps; +1 quiz on Saturday)
OPENING PRAYER, READ (passage + connection verse only), UNDERSTAND, REFLECTIONS (talk + Kuya/Achii cards + one word and takeaway), LIVE IT (family mission + own mission), MEMORY VERSE (+ one line per person), CLOSING PRAYER. Step titles in CAPITALS.
Removed on request: questions before reading, Report back. Do not bring them back.
`family.js.part` holds the monthly family theme per night: how to be a better son/daughter and sibling, beating "later", obeying God.

## Decisions (22 Dec 2026)
YouVersion links; one family, no logins; offline entries queue then sync; one calendar alert; zero budget; no live AI; nicknames only (never real names, ages or birthdays in this public repo); success = finished, shared, enjoyed.

## Status (22 Dec 2026)
- LIVE: v1.2 (nights 1-22, old 9-step flow).
- src/ here is v1.3: nights 1-31 and the new flow. WAITING FOR DAD'S REVIEW. Do not publish index.html until he approves.
- Pending: TLW YouTube channel link (TLW_YT in main.js.part), 2027 reading plan (order being confirmed; starts 1 Jan), logo choice.

## Handover (Claude or ChatGPT)
After each session, update Status above: done, pending, decisions.
