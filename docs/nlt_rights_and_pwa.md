# NLT Rights, Link-outs, PWA Platform Support, Hosting, Sync and Reminders for a Private Family Bible-Study PWA (as of 30 Nov 2026)

## 1. NLT copyright: Tyndale permission guidelines, and legal APIs for NLT text

### Takeaway
Tyndale's fair-use rule lets you quote **up to 500 NLT verses with no written permission**, as long as the verses are **under 25% of the work** and **no complete Bible book** is quoted. The full credit line must be shown. **Tyndale's own free NLT API (api.nlt.to) shuts down for public use on 1 January 2027**, about a month from now. So a new app should not be built on it. Store short quotes within fair use, and link out for full chapters.

### Cited Findings
- You may quote the NLT "up to and inclusive of five hundred (500) verses without express written permission of the publisher", provided the verses "do not account for more than 25 percent of the work in which they are quoted" and "a complete book of the Bible is not quoted." — [Tyndale Permissions and Fair-Use Guidelines](https://tyndale.com/permissions)
- Notice to use when the NLT is the only translation: "Scripture quotations are taken from the Holy Bible, New Living Translation, copyright ©1996, 2004, 2015 by Tyndale House Foundation. Used by permission of Tyndale House Publishers, Carol Stream, Illinois 60188. All rights reserved." — [Tyndale Permissions](https://tyndale.com/permissions)
- Notice to use when several translations appear: "Scripture quotations marked (NLT) are taken from the Holy Bible, New Living Translation, copyright ©1996, 2004, 2015 by Tyndale House Foundation." — [Tyndale Permissions](https://tyndale.com/permissions)
- For non-salable media (example given: church bulletins), "a complete copyright notice is not required, but the initials (NLT) must appear at the end of each quotation." — [Tyndale Permissions](https://tyndale.com/permissions)
- The NLT "may be quoted in any form (written, visual, electronic, or audio)" within these limits. The guidelines have **no separate rules for websites or apps**. — [Tyndale Permissions](https://tyndale.com/permissions)
- Quotes must be exact: "All material quoted from the NLT must be done so accurately, including punctuation, capitalization, italics, etc." A permission granted "applies to the specific use requested" and may not be passed to another person. — [Tyndale Permissions](https://tyndale.com/permissions)
- Uses beyond fair use need the Permissions Questionnaire. Fees depend on "whether it is for commercial or non-commercial use." The guidelines have no separate non-commercial exemption. — [Tyndale Permissions](https://tyndale.com/permissions)
- **NLT API (api.nlt.to):** "Public access to the NLT API ends on January 1, 2027." After that date requests go unanswered, existing keys stop working and sign-ups close. — [api.nlt.to](https://api.nlt.to/)
- NLT API tiers until then:
  - **Anonymous:** 50 verses per request, 500 requests per day.
  - **Free key:** 500 verses per request, 5,000 requests per day.
  - Both tiers are **non-commercial** and must fit Tyndale's purpose.
  - Commercial use must be explained at sign-up.
  - Source: [api.nlt.to](https://api.nlt.to/); the same tiers and the TEST-key mention appear in [faith.tools listing](https://faith.tools/app/nlt-api), a secondary aggregator.
- **API.Bible** (American Bible Society) has a Tyndale partner page that features NLT and links to a "starter" plan. That page does not say what the NLT terms, verse limits or pricing are. — [API.Bible Tyndale partner page](https://api.bible/partners/tyndale)

### Inferences
- A **private family app** counts as non-salable and non-commercial. A small set of memory verses or daily key verses stored in the repo, with each verse marked "(NLT)" and the full notice on an About page, fits within the 500-verse, 25% and no-whole-book limits. **Storing whole chapters or whole books in the repo would break the "no complete book" rule.** A public GitHub repo also makes that text public, which is worse.
- Building on api.nlt.to now is a dead end because of the 1 January 2027 shutdown. API.Bible's possible NLT access would add a third-party service the app depends on at run time, and its terms are unconfirmed. **Linking out for full chapters is the safest choice and needs no permission.**
- Public GitHub Pages is still a "publication" on the open web, even though the audience is a family. The fair-use limits should be treated as applying to it.

### Gaps
- I could not confirm whether API.Bible currently licenses NLT text, on which plan, at what cost, or with which FUMS/attribution rules. Its pricing and terms pages were not fetched.
- I could not find whether Tyndale plans a successor to the NLT API after 2027.
- The Tyndale page does not name a verse limit for software or apps specifically. Only the general 500-verse rule applies.

## 2. Link-out options: YouVersion, Bible Gateway, NLT audio

### Takeaway
**YouVersion (Bible.com) offers the full NLT audio Bible free**, narrated by Theon Hill and published by Tyndale. It has stable deep links of the form `bible.com/bible/116/GEN.1.NLT` for text and `bible.com/audio-bible/116/GEN.1.NLT` for audio. **Bible Gateway has NLT text free** (`?search=Genesis+1&version=NLT`), but the only NLT audio it lists is the **"Breathe" New Testament** recording, not a full Bible.

### Cited Findings
- YouVersion's NLT audio page says "Listen to the Audio Bible online for free." It is narrated by Theon Hill, Ph.D. (Wheaton College), with Tyndale House Publishers as publisher. — [Bible.com NLT audio versions page](https://www.bible.com/audio-bible-app-versions/116)
- YouVersion URL formats:
  - **Audio chapter:** `https://www.bible.com/audio-bible/116/GEN.1.NLT`
  - **Text with listen anchor:** `https://www.bible.com/bible/116/GEN.1.NLT#listen`
  - Version ID **116 = NLT**.
  - Source: [Bible.com NLT audio versions page](https://www.bible.com/audio-bible-app-versions/116)
- The YouVersion Bible App is in the Apple App Store (app id 282935706). — [App Store](https://apps.apple.com/us/app/bible/id282935706)
- Bible Gateway shows NLT Genesis 1 at `https://www.biblegateway.com/passage/?search=Genesis+1&version=NLT` with "copyright © 1996, 2004, 2015 by Tyndale House Foundation… All rights reserved." That passage page showed **no NLT listen option**. — [Bible Gateway Genesis 1 NLT](https://www.biblegateway.com/passage/?search=Genesis+1&version=NLT)
- Bible Gateway's audio list includes "Breathe New Testament (NLT)" at a URL pattern like `https://www.biblegateway.com/audio/breathe/nlt/Mark.1`. That list does not say which recordings are free and which need Bible Gateway Plus. — [Bible Gateway audio info](https://www.biblegateway.com/resources/audio/info/)

### Inferences
- **Best link-out pattern:** "Read" button → `bible.com/bible/116/{BOOK}.{CH}.NLT`; "Listen" button → `bible.com/audio-bible/116/{BOOK}.{CH}.NLT`. Use the OSIS-style book codes (GEN, EXO, MAT, JHN…). On iPhone and iPad these links will probably open the YouVersion app if it is installed (this is an inference; I did not test universal-link behaviour).
- Bible Gateway works as a **backup text link**. For NLT audio it covers the **NT only** (Breathe).

### Gaps
- I did not find official YouVersion developer documentation for the deep-link format. The format above comes from links on YouVersion's own pages.
- I did not verify a free Old Testament NLT audio source on Bible Gateway, or whether Breathe NT is free.
- I did not research nltbible.com or Tyndale's own NLT app.

## 3. PWA support on iOS/iPadOS, macOS Safari, Windows Chrome/Edge

### Takeaway
On iOS and iPadOS 26, **any site added to the Home Screen from Safari opens as a web app by default**. A manifest is optional, and service workers are not required. **Home Screen web apps have their own storage counter**, separate from Safari's 7-day eviction rule. Data can still be evicted under storage pressure unless `navigator.storage.persist()` is granted, and WebKit tends to grant it for Home Screen apps. **Web push works only for Home Screen web apps (iOS 16.4+)**. macOS Sonoma and later support "Add to Dock". Edge and Chrome on Windows install PWAs from the address bar.

### Cited Findings
- **iOS/iPadOS 26:** adding a site from Safari's share sheet now creates a web app by default. An "Open as Web App" switch can be turned off to make a plain bookmark. A manifest is no longer required, but manifest icons are used if present. Service workers are not required ("zero conditions" for installability). — [heise online on iOS 26 web apps](https://heise.de/-10749652); see also [WebKit Features in Safari 26.0](https://webkit.org/blog/17333/webkit-features-in-safari-26-0/)
- **7-day cap (older, from March 2020):** Safari deletes script-writable storage (IndexedDB, LocalStorage, SessionStorage, Service Worker registrations and cache) "after seven days of Safari use without user interaction on the site." However, "Web applications added to the home screen are not part of Safari and thus have their own counter of days of use." — [WebKit blog, 24 Mar 2020](https://webkit.org/blog/10218/full-third-party-cookie-blocking-and-more/)
- **Current MDN wording:** with cross-site tracking prevention on, an origin with no user interaction "in the last seven days of browser use" has its script-created data deleted. The MDN page does not describe a Home Screen exemption. — [MDN Storage quotas and eviction](https://developer.mozilla.org/docs/Web/API/Storage_API/Storage_quotas_and_eviction_criteria)
- **Safari 17+ storage policy (Aug 2023):**
  - Per-origin quota is about 60% of disk for browser apps.
  - A standalone web app "has the same origin quota and overall quota as when it is opened in a browser app."
  - Persistent-mode origins are excluded from eviction.
  - WebKit grants `persist()` "based on heuristics like whether the website is opened as a Home Screen Web App."
  - Source: [WebKit "Updates to Storage Policy", 10 Aug 2023](https://webkit.org/?p=14403)
- Safari and Chromium browsers decide `persist()` requests automatically from interaction history, with no prompt. Chrome and Edge allow an origin up to 60% of disk. — [MDN](https://developer.mozilla.org/docs/Web/API/Storage_API/Storage_quotas_and_eviction_criteria)
- **Web Push (iOS/iPadOS 16.4+, Feb/Mar 2023):** works only for Home Screen web apps whose manifest has `display` set to `standalone` or `fullscreen`. The permission request must come from direct user interaction, such as a tap. The Badging API (`setAppBadge`) is supported. — [WebKit: Web Push for Web Apps on iOS and iPadOS](https://webkit.org/?p=13878); [WebKit: Badging](https://webkit.org/blog/14112/badging-for-home-screen-web-apps/)
- **macOS "Add to Dock"** requires macOS Sonoma 14 or later. You use File > Add to Dock or Share > Add to Dock. The web app "shares no browsing history, cookies, website data, or settings with Safari." Notifications approved inside the web app appear under its own name and can badge the Dock icon. — [Apple Support 104996](https://support.apple.com/en-us/104996)
- **Windows Edge:** an "App available" icon appears in the address bar → Install. The PWA "is displayed like a native app on Windows" and can be pinned to Start and the taskbar. — [Microsoft Learn: PWA UX in Edge](https://learn.microsoft.com/en-us/microsoft-edge/progressive-web-apps/ux)
- EU-specific iOS changes are not relevant for users in the Philippines, so I did not research them.

### Inferences
- **Important:** a web app installed on the Home Screen or Dock has storage **separate from Safari**. Progress saved in Safari will not appear in the installed app, and the reverse is also true. Each family member should install the app first and then use only the installed copy. Every one of the five devices keeps its own separate data unless a sync or export option exists (see section 5).
- Call `navigator.storage.persist()` on first launch, and still provide **export/backup**. Neither MDN nor WebKit guarantees that data is never evicted.
- The Windows behaviour for Chrome is probably similar to Edge (same Chromium base), but I did not verify it with a source.

### Gaps
- I found no 2026 WebKit statement that confirms or withdraws the 2020 "own counter" exemption. MDN's current page does not mention it.
- I did not fetch Chrome-specific install documentation for Windows.

## 4. GitHub Pages: free limits, HTTPS, private repos, privacy

### Takeaway
On GitHub Free, **Pages only works from public repositories**. Private-repo Pages needs **Pro, Team or Enterprise**. **Even then, the published site is public on the internet.** The free limits are far more than a family app needs: 1 GB site, about 100 GB/month soft bandwidth, 10 builds per hour. HTTPS is on by default for `*.github.io`.

### Cited Findings
- "GitHub Pages is available in public repositories with GitHub Free and GitHub Free for organizations, and in public and private repositories with GitHub Pro, GitHub Team, GitHub Enterprise Cloud, and GitHub Enterprise Server." — [GitHub Pages limits](https://docs.github.com/en/pages/getting-started-with-github-pages/github-pages-limits)
- Limits:
  - Recommended source repo size: 1 GB.
  - Published site: no larger than 1 GB.
  - Soft bandwidth limit: 100 GB per month.
  - Soft build limit: 10 builds per hour (does not apply when publishing through a custom Actions workflow).
  - Deployment timeout: 10 minutes.
  - Source: [GitHub Pages limits](https://docs.github.com/en/pages/getting-started-with-github-pages/github-pages-limits)
- Prohibited or discouraged uses: not for running "your online business". Sites "shouldn't be used for sensitive transactions like sending passwords or credit card numbers." — [GitHub Pages limits](https://docs.github.com/en/pages/getting-started-with-github-pages/github-pages-limits)
- "All GitHub Pages sites, including sites that are correctly configured with a custom domain, support HTTPS and HTTPS enforcement." `github.io` sites created after 15 June 2016 use HTTPS by default. "GitHub Pages sites are publicly available on the internet, even if the repository for the site is private." — [Securing your GitHub Pages site with HTTPS](https://docs.github.com/en/pages/getting-started-with-github-pages/securing-your-github-pages-site-with-https)

### Inferences
- **Keep no personal data in the repo or the published site.** That means no children's names, photos, progress or journal entries. Put the app shell and the public-domain or fair-use content in the repo. Keep personal data in on-device storage or a private backend.
- Paying for Pro to make the repo private hides the source code only. The site itself is still public. An obscure URL is not real access control.

### Gaps
- I did not verify the current GitHub Pro price.

## 5. Free cross-device sync without kid accounts, plus child privacy (RA 10173)

### Takeaway
There are four realistic free options:
1. **Export/import JSON file**: no backend, best for privacy.
2. **Google Apps Script + a private Google Sheet**: free, and the data stays in the parent's own Google account.
3. **Firebase Spark with anonymous auth**: generous free limits.
4. **Supabase Free**: 500 MB, but **projects pause after 1 week of inactivity**.

None of these depend on an AI vendor. For the children, the safest design is to store only nicknames or initials, avoid free-text that identifies them, and keep the data in a parent-controlled store.

### Cited Findings
- **Supabase Free:** "500 MB database size per project", "50,000 monthly active users", "Limit of 2 active projects", "5 GB egress", and "Free projects are paused after 1 week of inactivity." — [Supabase pricing](https://supabase.com/pricing)
- **Firebase Spark (no-cost):** Firestore 1 GiB stored, 50K reads per day, 20K writes per day, 20K deletes per day. Hosting 10 GB storage and 360 MB/day transfer. Quotas apply per project. — [Firebase pricing](https://firebase.google.com/pricing)
- **Google Apps Script (consumer gmail.com accounts):** 6 min script runtime per execution, 30 simultaneous executions per user, 20,000 URL Fetch calls per day, 90 min per day total trigger runtime. Quotas are "subject to elimination, reduction, or change at any time, without notice." — [Apps Script quotas](https://developers.google.com/apps-script/guides/services/quotas?hl=en)
- **NPC Advisory on Child-Oriented Transparency** (Ref. DPCD-24-00699, dated 4 March 2024, published Dec 2024):
  - Defines a child as "a person below eighteen (18) years of age."
  - Does not set an age of digital consent ("An advisory is not the proper issuance to establish an age of digital consent").
  - Requires personal information controllers (PICs) to do Child Privacy Impact Assessments and give child-friendly privacy notices.
  - Requires breach notices to go to both the child and the parents.
  - Source: [NPC FAQs on Child-Oriented Transparency](https://privacy.gov.ph/wp-content/uploads/2024/12/FAQs-Advisory-on-Guidelines-on-Child-Oriented-Transparency.pdf); [Advisory PDF](https://privacy.gov.ph/wp-content/uploads/2024/12/Advisory-2024.12.17-Guidelines-on-Child-Oriented-Transparency-w-SGD.pdf)
- Text of the Data Privacy Act of 2012 (RA 10173): [privacy.gov.ph](https://www.privacy.gov.ph/data-privacy-act/); IRR as amended: [NPC IRR PDF](https://privacy.gov.ph/wp-content/uploads/2023/06/IRR_RA-10173-as-amended.pdf)

### Inferences
- **Supabase's 1-week pause is a poor fit** for a family app that may sit unused during holidays. Firebase Spark has no such pause in the pricing data I fetched.
- **Apps Script + Sheet** keeps the data in the family's own Google account and costs nothing. The trade-off is that the web-app URL works like a shared secret, so anyone who has it could write to the Sheet unless a simple token check is added. It is also slower, because each request is a script execution.
- **Export/import or a "family code" JSON file** shared through Google Drive or AirDrop is the lowest-risk option. It needs no server and has no ongoing quota or terms exposure.
- A purely private, in-family app run by a parent is probably low-risk under RA 10173. The NPC child guidance is aimed at PICs offering services to the public. Still, following the spirit of the guidance is cheap: minimal data, nicknames, parental control, no third-party analytics.

### Gaps
- I did not confirm whether RA 10173 has a **personal/household-use exclusion**. The NPC child advisory I fetched does not address it, and I did not read the DPA Section 4 text in detail.
- Apps Script's specific limits for web-app (doGet/doPost) executions were not on the part of the quotas page I fetched.
- I did not confirm Firebase anonymous-auth limits on the Spark plan.

## 6. Google Calendar recurring events as the daily reminder instead of web push

### Takeaway
A **recurring Google Calendar event with notifications** is the most reliable cross-device daily reminder. It works on all five devices (iPhone, iPad, Mac, Windows) with no web-push setup and no requirement to install to the Home Screen. Each event can have **multiple notifications** (phone, browser or email). The event description can include the app link or the YouVersion link.

### Cited Findings
- Calendar-level settings set the default notifications for new events, and each event can override them. Notification channels are "On your phone," "In your web browser," and "By email." You can add more than one reminder per event with "Add notification." — [Google Calendar Help: change notifications](https://support.google.com/calendar/answer/37242)
- By comparison, iOS web push needs a Home Screen web app with a standalone or fullscreen manifest and a permission request triggered by the user. — [WebKit: Web Push for Web Apps](https://webkit.org/?p=13878)

### Inferences
- Web push would also need a push server (VAPID sender) to send messages on a schedule. A static GitHub Pages site cannot do this alone. That makes **Google Calendar the simpler, zero-backend choice**.
- Kids without their own Google accounts can still get reminders on a shared family device, or through a parent's calendar shared to the device.

### Gaps
- The Help article does not cover repeating-event specifics. That recurring events carry notifications follows from standard Calendar behaviour, but this specific source does not confirm it.
