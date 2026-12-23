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

## Status (23 Dec 2026)
- LIVE: v1.4 (nights 1-31, 7-step flow, stamp and sync fix), published 23 Dec 2026 at Dad's request. Cause of the stamp reset: join() removed #join=CODE from the address, so "Add to Home Screen" on iPhone/iPad saved an icon with no family code and its own empty storage; nothing synced and only a small grey dot showed it. v1.4 keeps the code in the address, shows a "not connected" card, uploads stamps already on a device when it connects, and adds "Fix missing stamps".
- Pending: every family device must show "Synced"; TLW YouTube link (TLW_YT); 2027 reading order and rhythm; logo; app name.
- Test for every release: unjoined device with data -> connect -> data appears on a second device.

## Handover (Claude or ChatGPT)
After each session, update Status above: done, pending, decisions.
