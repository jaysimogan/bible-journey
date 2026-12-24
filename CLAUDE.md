# The Limitless Way: Family Bible Reflections 2027

Family Bible web app (named Family Bible Devotion until 24 Dec 2026). Live: https://jaysimogan.github.io/bible-journey/ (public repo, main branch, root).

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

## 2027 rules (Dad, 24 Dec 2026)
6 reading nights + Sunday review (5 questions, explain in your own words, check the mission, catch up). Hear all chapters, study ONE focus passage. One family mission a week. One memory verse a week. Missed a night: go to today, catch up by audio. Content written four weeks ahead; Dad reviews monthly.
Reading order (draft): story order, whole books in time order, link chapters read beside the main book. See the RFI sheet, tab 2027 PLAN; final OK pending (C36).

## Status (24 Dec 2026)
- LIVE: v1.5 (nights 1-31, 7-step flow, sync fix from v1.4, new name). NEVER rename the crypto salt "tlw-family-devotion-2027".
- Next: 2027 engine (dates, night keys and content must not collide with December keys such as stamp:1), January nights for review, monthly content files.
- Pending from Dad: C36 plan OK, C37 Gospels, TLW YouTube link, logo pick.
- Test for every release: unjoined device with data -> connect -> data appears on a second device.

## Handover (Claude or ChatGPT)
After each session, update Status above: done, pending, decisions.
