# On Edge — design decisions

This records what Dan asked for, how "good" was defined, and why the app is built the way it is. Read it before changing content or UI. When a decision changes, update this file in the same commit.

## Who it's for

- **Dan**: an adult, **goofy** rider (right foot forward). He trained at The Snow Centre, Hemel Hempstead: passed level 5, did a level 5–6 day, and can ride a button lift in switch.
- **Starting point (Nov 2026):** linked skidded turns on blue are done; grippy turns are being learned.
- **Weak spots:** speed control on steeper pitches, and getting stuck on flats.
- **Trip:** Tignes / Val d'Isère (Espace Killy), 27 Dec 2026 – 10 Jan 2027, about 10 riding days. Mix of lesson days and solo days.
- **Trip goal:** comfortable on reds and first carves (skills marked ★).
- **Device:** Samsung Galaxy Z Fold. **Both the cover screen (~390 px) and the inner screen (~700 px) must work well.**

## Purpose

The main job is to **plan what to practise next**. Tracking progress comes second. Practise happens mostly abroad, with lesson-vs-solo mattering.

## Content rules

- **Teaching standard:** order and terminology follow how **BASI** (British Association of Snowsports Instructors) teaches: basic → skidded → carved/dynamic turns, with edge, pivot and pressure language (e.g. "progressive edging"). BASI's Central Theme manual isn't public, so reviews have checked against general BASI practice.
- **No Hemel level tags.** Skills used to carry a loose "≈ Hemel 6" / "Beyond Hemel" tag. Removed in Nov 2026 because Dan has worked through the Hemel levels, so they no longer help.
- **Every skill has:**
  - `pp` (optional): links to Progresspedia guides (progresspedia.org/courses/snowboarding/) as `[title, slug]`, shown as a compact row of link pills right under the skill's description at the top of the details sheet. Only link a page whose content really covers the skill; leave it out otherwise. The row notes that guides need signal and may describe a regular stance.
  - `desc`: one plain line (about 110 characters max) saying what the skill is. No left/right in it.
  - `test`: a measurable done-when test, using a rep count and/or a terrain grade or feature size (e.g. "10 linked turns on a red", "small kicker, table up to 4 m"). Avoid vague tests like "feels good" or "the steepest blue you know".
  - `drills`
  - `mistakes`
  - `tag`: `lesson` / `solo` / `either`
  - `area`: an **area-level** tip for Tignes / Val d'Isère. Don't name specific runs unless you've verified them against the current piste map.
  - `safety`: required for anything off-piste or in the park.
- **Goofy-specific directions:**
  - The right foot is front and the left foot is back.
  - Toeside turns go to the rider's **left** and heelside turns to the **right**.
  - In switch, the left shoulder leads.
  - Re-check every left/right/front/back reference when editing.
- **Off-piste safety is shown as notes, not as locks.** It must mention avalanche kit and training, a guide, the avalanche forecast, and insurance for off-piste rescue in France.
- **Not generic:** content should be tied to Dan's level, stance, weak spots (`weak: "speed" | "flats"`) and the trip.

## Structure

- **Core riding** (`trunk`) is on by default and, like every branch, has its own switch in the branch chooser (made switchable in Nov 2026 for consistency). It starts from the root skill T1 and splits into three lanes: **Turns**, **Speed control**, and **Terrain & switch**. Switch is folded into core riding rather than being its own branch.
- **Early core order follows Hemel's levels 1–5** (Nov 2026, Dan's call after comparing with Hemel and Progresspedia): hockey stops (T13) come straight after turn-shape speed control (T2) and before short turns (T7), because Hemel teaches stopping safely in stage 5 and Progresspedia builds short turns on hockey stops. Skating & one-foot (T5, a Hemel stage 1 skill) needs only T1 and comes before flat-base gliding (T4).
- **Foundations** (`found`, S1–S5) record Hemel stages 1–4 (heel sideslip, falling leaf, single turns, button lift, linking turns with traverses). It is an ordinary branch with its own switch in the branch chooser, **off by default**; when shown it sits above core riding because T1 needs S5. Its skills start as done. Added Nov 2026 at Dan's request (an earlier fold-out row was replaced by the switch).
- **Optional branches** can be toggled in ☰ → Branches or with the ⚙ next to the legend:
  - Carving and Freeride: on by default, both go all the way to expert.
  - Core riding: on by default.
  - Foundations: off by default.
  - Ground tricks, Jumps, Rails & boxes, Halfpipe, Backcountry, Boardercross: off by default.
- Each branch in `BINFO` (app.html) has a short description and a level range (1 Beginner – 4 Expert). The chooser sorts branches from easiest to hardest to start.
- **Prerequisites are soft.** Everything can be ticked. A skill whose prerequisites are all done shows as "Next up".
- **Statuses:** locked / learning / done. When a skill moves from learning to done is **Dan's call**; the test is a guide. There's no XP or gamification ("keep it practical").
- Notes, date achieved and video links are logged per skill.

## Ski tree

Added Dec 2026. Dan also skis and will ski the **second week** of the trip, with **lessons**. He skied reds on his last trip.

- **Switch:** ☰ → Sport (🏂 Snowboard / ⛷ Ski), saved as `sport`. The header shows "· Ski" when the ski tree is on. Switching clears focus, highlight and details.
- **Progress:** each sport has its own statuses, notes, homework, videos, dates, plan, branch switches and hidden tiles. Snowboard progress stays at the top level of the save, so old saves and older app versions are unaffected. Ski progress lives in `S.ski`, with defaults from `mergeSki()`. Theme, backup state and Dropbox are shared, and backups include both sports.
- **Content:** in `skills_ski.js` (`SKI_SKILLS`, `SKI_SHORT`, `SKI_BINFO`). IDs are prefixed with `K`. It follows the BASI ski order (plough → plough-parallel → basic parallel → dynamic parallel), uses outside/inside/downhill ski instead of goofy left/right, and has the same field rules as the snowboard tree. It was independently reviewed in Dec 2026.
- **Branches:** Foundations (done, off by default), Core skiing (lanes: Turns, Speed control, Terrain), and Carving and Freeride (on by default). Moguls, Park, Gates and Touring are off by default and reuse the colours of Ground tricks, Jumps, Boardercross and Backcountry.
- **Starting point (Dan, Dec 2026):** foundations and basic parallel on blue are done. Sideslip/hockey stop, skating, turn shape, pole plant, edging and parallel on red are being learned.
- **Ski goals (★):** short turns on reds, railroad tracks, and linked carves. The weak spot is assumed to be speed control on steeper pitches, the same as on the board.
- **Progresspedia links** for ski point to progresspedia.org/courses/skiing/, and the note has no goofy mirroring hint. In Dec 2026 most ski pages were still empty placeholders, so only pages with real content are linked (15 skills). Recheck as the course fills in: carving, short turns, moguls, powder, steeps and park.
- **Small drops** (KF7, Freeride) was added at Dan's request. Progresspedia's small-drops page was empty, so the content follows general practice and the natural-features guide, and was independently reviewed.
- **Today's plan and the instructor brief** use the active sport. The ski brief describes Dan as a skier, not goofy and not Hemel levels.

## Today's plan

Reworked Nov 2026 after Dan pointed out that on lesson days the instructor decides, and on other days Dan rides with **Sophie**, a snowboarder. Assume a similar level to Dan and make no other assumptions about Sophie's level (Dan's call).

- Three kinds of day: **🎓 Lesson**, **👥 With buddy**, **Solo**.
- **Lesson:** the app doesn't pick the lesson. It shows a **brief for the instructor** (goofy, Hemel level, what Dan is learning, what's next, weak spots, trip goal and last homework), and a form to log **homework** afterwards.
- **Homework** is a free-text note on a skill, saved in `S.notes` with `hw:true` and shown with a "Homework" tag in the skill's notes. There's no due date or tick; the plan shows the homework from the **most recent lesson date**, and Dan deletes a homework note when it's finished.
- **With buddy** and **Solo:** homework from the last lesson comes first, then **2** (buddy) or **3** (solo) skills to practise. Homework skills always qualify and rank top (+40), whatever their status or tag. Other picks skip lesson-only skills.
- Buddy picks use partner versions of the drills: take turns and watch for the first common mistake, film each other and check each other on the test. Both riders do the same skill.
- Each pick says why it was chosen, plus Dan's last (non-homework) note. Only today's plan is kept, and skills in switched-off branches are left out.
- The plan doesn't adapt to snow or energy ("keep it simple").

## UI decisions

- **Look:** video-game styling (dark, glowing) but **readable in bright sun**.
- **Themes** (☰ → Theme, saved as `theme`): **Night** (default, dark glow), **Bluebird** (sky blue, white cards), **Bubblegum** (candy pink, extra-round), **Paper** (minimal warm off-white, red-orange accent), **Slate** (minimal cool grey, teal accent) and **Sun** (high contrast for bright days). Dan asked for fun options in Nov 2026. Every theme must keep Done/Learning/Next up/Locked clearly distinct. Old saves with `sun:true` load as the Sun theme.
- **Layout:** straight lanes plus **focus mode**.
  - The always-on lines only join adjacent skills within a lane.
  - Tapping a skill highlights what it needs (pink) and what it unlocks (blue), and opens a bottom bar with status buttons.
  - The bar also shows the skill's one-line `desc`, so Dan can tell at a glance what it is and whether he's done it. The same line sits at the top of the details sheet.
  - Tapping the same skill again opens its details. Tapping any blank area closes focus.
- **Back button** (Android back gesture): each open layer is a history entry, so back closes the top one instead of leaving the app: details → the previous skill (after following Needs/Unlocks) → focus → the tree. Today's plan, the menu and the branch chooser close the same way. Closing with ✕ or a tap removes the entry, so back never has to be pressed twice. Added Nov 2026 at Dan's request; see `tests/test_back.py`.
  - Dotted lines across the whole tree were rejected as unclear.
- **Branch identity:** each branch has a colour stripe on its cards and a tinted lane. Tapping a lane heading highlights that branch.
- **Progress tiles are show/hide switches** (Dan asked for hiding, not greying out). Tapping a tile removes that branch's skills from the main screen, including Core riding; the tile stays, dimmed and marked "hidden", so it can be tapped back on. This is view-only and saved as `hidden`: Today's plan still uses every branch switched on in the branch chooser.
- **Tap targets are at least 44 px.** Cards use short names (`SHORT` in app.html) so three lanes fit on the cover screen.
- **Rarely used controls are kept small or in ☰.** For example, the branch chooser is a cog, and the branch on/off controls are switches without text.
- **Logging speed:** changing a status plus adding a note should take under 15 seconds.

## Data and offline

- The app is an **offline PWA on GitHub Pages**. It's installed to the home screen and opens from scratch with no signal.
- Hosted claude.ai artifacts were rejected because they don't allow service workers or downloads.
- Progress is stored in `localStorage` under key `sbtree.v1`, on each device only.
- **Never lose progress.** There's backup export (file download or copied text) and restore, and the app nudges for a backup after changes.
- `merge()` must keep old saved data loading, so new fields need defaults.
- Updating the app may require re-importing a backup; that's acceptable.
- **Dropbox automatic backup** (Nov 2026). Dan only uses Android and wants automatic backup, not sync between devices, so it's **upload-only** and needs no merge.
  - Browser-only OAuth with PKCE, so there's no server and no secret. The Dropbox app has **App folder** access only (Dropbox/Apps/On Edge/). `DBX_KEY` in app.html holds the public app key; when it's empty the Dropbox card is hidden.
  - The refresh token is kept in `localStorage` under its own key, `sbtree.dbx`, so it **never goes into backup files**.
  - Every saved change uploads `progress.json` about 4 s later. With no signal it stays pending (also across closing the app) and uploads on the next open, `online` event or return to the app. The first upload each day also writes `backups/YYYY-MM-DD.json`, so a bad change or a reset can't wipe out older copies. Dropbox's own version history is a further safety net.
  - A successful upload counts as a backup: it sets `lastBackup` and clears the change count, so the backup nudge only appears when uploads have been waiting for days.
  - **Connecting never overwrites an existing Dropbox backup without asking** (e.g. a new phone): the app offers "Restore it to this phone" or "Replace it with this phone's progress".
  - ☰ also has Restore from Dropbox (with a confirm) and Disconnect (revokes the token and keeps the files). File export and restore stay as a fallback.
  - Android only: an installed PWA and Chrome share storage, so the normal redirect sign-in works. iOS would need a paste-the-code sign-in, which wasn't built.
  - **Setup:** in the Dropbox App Console (dropbox.com/developers/apps), create an app with **Scoped access** and **App folder**. Under Permissions, tick `files.content.write` and `files.content.read` and submit. Under Settings, add the redirect URI `https://dan-cao.github.io/snowboard-skill-tree/` (exactly, with the trailing slash), and leave "Allow public clients (Implicit Grant & PKCE)" on Allow. Paste the App key into `DBX_KEY`. The app can stay in development status.

## Verification process

These were agreed as acceptance checks:

1. **Before shipping content changes,** an independent review against BASI practice, checking goofy left/right, measurable tests, prerequisites and safety. Use a separate agent that didn't write the content.
2. **Phone-size tests** at 390 px and 700 px: no sideways overflow, no overlapping cards, tap targets at least 44 px, no JS errors. See `tests/`.
3. **Offline and backup:** the service worker serves the app with no network, and backup → wipe → restore round-trips.
4. **Sport switch:** `tests/test_sport.py` checks that an old save loads, ski progress is kept separate, the ski plan and brief are used, layout works at both sizes, and backup restores both sports.
5. **Dropbox backup:** `tests/test_dropbox.py` runs against a fake Dropbox: connect, upload after a change, token refresh, no signal then catch-up, new phone restore without overwriting, disconnect and revoked access.
