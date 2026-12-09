# Release roadmap: the public ecosystem and the tutorial gate

This is the one authoritative roadmap for the public release of the agentic HOI4 modding ecosystem (D-218). The coordinator keeps it. Every lead reads it at the start of a session and reports changes to the coordinator, who updates it. Decisions live in [decisions in force](../decisions/README.md), and this file points to them instead of repeating them. Last update of the milestone rows: they were rewritten on 2026-12-05 at 21:30 with a live owner for every row ([D-263](../decisions/operations.md#d-263)).

A row is "verified" only when a run on the public install path proves it, and the lane's record names that run. An implementation that exists is not a state. States: verified, in progress (work running, not verified), open (nobody on it yet), blocked (needs the maintainer, another machine or a release).

## The gate

The maintainer films the "From Zero to Hero" tutorial when all of this is true (D-216, D-218):

- [ ] The software and workflow milestones below are implemented, tested and publicly available.
- [x] The 3D workflow trailer is finished. It is published, by the maintainer's word of 9 December ([D-294](../decisions/operations.md#d-294)).
- [ ] The ZIN trailer is finished.
- [ ] The ZIN development video is finished. It is the all-in-one ecosystem trailer, with ZIN as the example mod (D-226).
- [ ] The planned HOI4 Live Tools videos are finished.
- [ ] The all-in-one ecosystem trailer is finished.
- [ ] The whole tutorial workflow has been rehearsed from a clean environment on the public app, tools and install procedures.
- [ ] Urushi is ready for the filming: its recording, editing and dress rehearsal gates are passed ([D-293](../decisions/operations.md#d-293)).
- [ ] Remaining blockers are resolved, and accepted limits are stated in the public docs.

Not part of the gate: the AI companion trailer, HOI4 Factory, other games. HOI4 Live Tools on Linux and Windows is not part of it either ([D-268](../decisions/operations.md#d-268)): it is done after the tutorial, at full parity with macOS, and until then the public docs state the limit.

### Urushi readiness

Urushi is the application the tutorial is recorded and edited in ([D-293](../decisions/operations.md#d-293)). Its coordinator owns these gates and reports each with its test evidence. State of 9 December, evening: gate A is reached.

| Gate | Meaning | State |
|---|---|---|
| A | Existing application audited and recovered, working build shown | reached 9 December: audit, roadmap and test matrix written, the packaged build passes 9 of 10 native smoke tests. Never yet run on Windows with real devices |
| B | Recording ready on the Windows PC ([D-296](../decisions/operations.md#d-296)): screen, webcam and audio, recoverable, one short real recording with the maintainer | in progress, nothing proven yet |
| C | Editing ready: a real sample imported, edited, captioned, mixed and exported | in progress |
| D | Production ready: a representative video with Shorts and metadata | not started |
| E | Publishing ready: official connections and safe test uploads. A separate gate from recording and editing | not started |
| F | Tutorial dress rehearsal of capture, editing, export and publishing preparation | not started |

Order from the late evening of 5 December ([D-270](../decisions/operations.md#d-270)): HOI4 Live Tools comes first, and the remaining weekly usage goes to its development and its videos. Every other lane named in the tables below is parked with its work pushed and a resume note, and continues when Live Tools is finished and its videos are published. Only ZIN's asset work runs beside it. The rows keep their owners as the lanes to restart.

Decisions of 6 December that change rows below, until each row is rewritten in the next cycle. The park of the PC lanes is over: the 3D models, the 3D workflow and its trailer come first on the PC and Setup 1.0.0 second ([D-277](../decisions/operations.md#d-277)). A session is started and initialized for each of these rows and waits for the next cycle: the 3D trailer, the 3D models, the 3D research, Setup, HOI4 Live Tools on Windows and Linux, the Agent Tools landmass with the Atlantis island, the tutorial gate with the kit docs, and the ecosystem research ([D-278](../decisions/operations.md#d-278)). Public documentation may state real limits and promotional pieces show none ([D-276](../decisions/operations.md#d-276)). The Windows game runs at night again ([D-280](../decisions/operations.md#d-280)).

Decisions of the night of 5 December that change rows below, until each row is rewritten at the resume. Row 1: both faults of the acceptance run are fixed before 1.0.0 ([D-272](../decisions/operations.md#d-272)), and the app shows a link to the Discord server at the bottom of its window ([D-275](../decisions/operations.md#d-275)). Rows 6 and 7: the public docs list no limits for the harness table and the learning feature and present them as working (D-275). Row 9: the mounted knight is ZIN's light cavalry lancer ([D-274](../decisions/operations.md#d-274)). Row 10: one load of Chaos Redux with Kaiserreich in the game is approved ([D-273](../decisions/operations.md#d-273)). Row 11: a lane on the Windows PC, lt-ports, works on Live Tools for Windows and Linux from that night ([D-271](../decisions/operations.md#d-271)), so this part of the row has a live owner and is no longer parked.

Dates set on 5 December ([D-247](../decisions/operations.md#d-247)): the 3D workflow trailer and the Live Tools videos are finished on the 5th, ideally with ZIN, the ZIN trailer and the all-in-one film. On the 6th the ecosystem is ready for filming: Agent Tools 4.22.1, the kit package that pins it, Setup 1.0.0 after its full audit in containers, and one rehearsal from a clean install. ZIN is made ready for release on the 5th or 6th.

Live Tools videos ([D-257](../decisions/operations.md#d-257)): the trailer and short finished on 5 December were not accepted. They are redone with the Claude Code desktop app and the actual ZIN mod, filmed on the Mac, after the maintainer agrees to a treatment and storyboard. None of them is finished on the 5th.

Tripo MCP ([D-259](../decisions/operations.md#d-259), [D-260](../decisions/operations.md#d-260)): Tripo's own MCP server becomes the primary Tripo route of the 3D workflow. It goes into the tutorial stack of 6 December, so the kit gets a new package tag and Setup 1.0.0 gains a step that connects it. Both wait for a live test.

The gate decides the filming ([D-265](../decisions/operations.md#d-265)): on the evening of 5 December the maintainer set the short list of D-247 beside this gate and chose the gate. The tutorial is filmed when every line above is true, not on a fixed day. The rehearsal includes the 3D step on a clean install with his own Tripo sign-in. The Atlantis example builds its island from an imported map picture, which needs the Agent Tools fix for a new landmass on the base map first ([D-266](../decisions/operations.md#d-266)).

Setup 1.0.0 acceptance ([D-264](../decisions/operations.md#d-264)): on the evening of 5 December about fourteen lines of the 1.0.0 acceptance checklist had no owner. One session works them overnight, and the maintainer decides in the morning, line by line, what ships as a stated limit. The macOS hand check needs his own two security clicks and runs on the Mac after the stream of 6 December unless he says otherwise.

Pacing set on the evening of 5 December ([D-251](../decisions/operations.md#d-251)): the all-in-one film is paused and not attempted on the 5th, ZIN's content makers stop at their evening cutoff except asset generation, which continues at full pace ([D-258](../decisions/operations.md#d-258)), and otherwise only Live Tools runs overnight, so that allowance remains for the maintainer's ZIN fix list, the rehearsal and his filming.

## Software and workflow milestones

| # | Milestone | State | True today | What is left | Lane |
|---|---|---|---|---|---|
| 1 | The app's stable 1.0.0, under its new name HOI4 Agentic Setup (the repository and ids keep `HOI4-Mod-Setup`) | in progress | The latest release is 0.9.8. Setup pull requests 238, 254, 255, 256, 258, 259 and 260 are merged. Open: 261 (the Tripo step), 262 (web audit follow-up) and 228 (full release acceptance). | The acceptance table, the maintainer's line-by-line decision ([D-264](../decisions/operations.md#d-264)) and the tag. The Linux and macOS lines verified | setup-2 (release pull request, stops at ready to tag), setup-accept (the acceptance lines that had no owner, D-264), the Mac Live Tools coordinator (macOS hand check) |
| 2 | A polished, highly automated desktop app | in progress | The install-flow audit and the click audit fixes are merged (pull requests 254, 258, 259). | The remaining click audit items, the macOS first-run issue 257 and screenshot regression tests | setup-2 |
| 3 | The web edition at realistic parity | in progress | The parity pull request 255 and the web audit 260 are merged. Pull request 262 is open. It explains the Firefox crash and gates all browser engines. | Pull request 262 merged with both browsers rerun. The parity table, no dead controls, and a parity check in CI | setup-2 |
| 4 | A complete and stable agentic modding workflow | in progress | Kit package `package-2026-12-05.1` is published and pins Agent Tools 4.22.1. The Atlantis proof on a pre-release kit was judged once: 7 of 13 features pass, 5 are partial and 1 fails. The fail is the new island (Agent Tools issue 357). | The island built from an imported map picture ([D-266](../decisions/operations.md#d-266)), the five partial features, and the proof on the released package inside the rehearsal. One kit package that pins Agent Tools 4.22.3 and holds the Tripo MCP change | kit-atlantis-2 (Atlantis proof), kit-release-2 (package), at-landmass (Agent Tools 4.22.3) |
| 5 | Reliable install with minimal steps | in progress | A ZIP install of the released package passed on Linux in WSL with a scratch home folder, without the checks that need the game. The manual install from kit main passed on clean ubuntu-24.04 and macos-15 runners. Windows clean-install runs exist. macOS is not run by hand. | The released downloads on all three systems, the macOS checklist, and recovery and update scenarios | kit-release-2 (the released ZIP on Linux), setup-accept (the app side on Linux and what the Windows CI job proves), the Mac Live Tools coordinator (macOS) |
| 6 | Provider and harness compatibility | open | Inventory done: Setup offers 17 coding clients plus the DeepSeek harness. Codex is not proven, because the ChatGPT sign-in is kept for image generation (D-234) and its runs are recorded as not run. A compatibility table is on a kit branch and a Setup pull request is open. | A real run of the same three tasks per installed harness. A tested compatibility table in the kit docs | gate-rows (one lane for rows 6, 7, 8, 10 and 13, started on the evening of 5 December, a plan per row first) |
| 7 | Context efficiency, persistent learning, adaptive autonomy | open | The static context baseline is measured. The learning system and the autonomy levels are merged. No small-model proof result of the learning system is recorded yet. | Task measurements, a context budget check in the kit, the proof result, both ends of autonomy shown on Sonnet | gate-rows (one lane for rows 6, 7, 8, 10 and 13, started on the evening of 5 December, a plan per row first) |
| 8 | Interactive planning and automatic previews | open | The planning round is merged. The preview audit exists, and its gallery has not been reviewed by the maintainer. | Preview kinds verified on a fresh install. Gallery reviewed | gate-rows (one lane for rows 6, 7, 8, 10 and 13, started on the evening of 5 December, a plan per row first) |
| 9 | A complete, reliable 3D asset workflow | in progress | A side-by-side trial ([D-262](../decisions/operations.md#d-262)) ranked "the weapon in the reference picture, the model rigged whole by Tripo" first, at model stage only. A lighthouse, a fortress, a battleship and a tank passed their offline review and are not loaded in the game yet. Kit pull request 280 (the Tripo MCP route) is open. | The armed route carried to game files on one unit, the mounted knight, sounds in every unit (D-233), the Linux load of every passed model, and the clean-install 3D run. The weapon checks passing on three weapon kinds (D-211). Sample units approved | 3d-models-batch (every model kind, the Linux load and the sounds of each model), 3d-methods (the armed-unit route, the mounted knight), tripo-mcp (the Tripo MCP route in the kit, kit pull request 280), kit-atlantis-2 (the clean-install 3D run, a phase of the rehearsal) |
| 10 | Submods and compatibility-first modding (D-206) | open | Lane started on 4 Dec. Nothing verified yet. | Skill and checks merged. The Chaos Redux with Kaiserreich benchmark report, with verified and theoretical compatibility kept apart | gate-rows (one lane for rows 6, 7, 8, 10 and 13, started on the evening of 5 December, a plan per row first) |
| 11 | Clean, documented public tools and MCP servers | in progress | Agent Tools 4.22.1 and 4.22.2 are released. Live Tools: only Windows has a working published install today (1.4.2, the Python server, not tested on game 1.20.1). The published macOS and Linux native runtimes read game 1.19.4.1 only and refuse 1.20.1. Pre-release 1.5.0-beta.2 is published. Its Linux runtime is for developers and unverified. | Agent Tools 4.22.3 with the landmass fix. The ecosystem audit's findings fixed. A stable Live Tools 1.5.0 on macOS, and its build migration for the game patch expected about 10 Dec. The limit for Linux and Windows stated in the public docs. After the tutorial, not in the gate ([D-268](../decisions/operations.md#d-268)): Live Tools on Linux and Windows at full parity with macOS, which needs a lane on the Windows PC for every live part | at-landmass (Agent Tools 4.22.3), the Mac Live Tools coordinator (macOS), kit-release-2 and setup-2 (the stated limit). Live Tools on Linux and Windows: parked until after the tutorial, no lane |
| 12 | ZIN finished | in progress | The Windows-ready build is applied and boots on the Linux copy with an empty error log. The maintainer is testing it on Windows. | His fix list, the stream-ready build, and the ZIN lead's own list. The Mac start's error log. The 11 armed units through the weapon checks | ZIN lead |
| 13 | End-to-end tests from clean environments | open | The thirteen scenarios of D-212 exist. The clean manual install passed on Linux and macOS runners. No other scenario is recorded as passed on the public install path. | Each scenario run and recorded with effort, time and faults | gate-rows (one lane for rows 6, 7, 8, 10 and 13, started on the evening of 5 December, a plan per row first) |
| 14 | The tutorial rehearsal | open | Not run. One plan and one script exist with every phase named, the 3D step and the island included. | A full run from one short prompt on Sonnet on a clean install, with every manual step counted: the run on the released Setup 1.0.0, Agent Tools 4.22.3 and the kit package that pins it, with one stop for the maintainer's Tripo sign-in ([D-265](../decisions/operations.md#d-265)) | kit-atlantis-2, the one owner |

## Required videos

These five are the first priority of the remaining time (D-223). Video renders get slots and memory before other heavy jobs.

The detailed plan of each video stays with its owner and is not restated here.

| Video | Owner | State | Depends on |
|---|---|---|---|
| 3D workflow trailer | 3d-trailer-5 (restarted on the evening of 5 December) | Revision 3 was delivered on 5 Dec. The narration of revision 4 is recorded and the cut is not built. It is rebuilt as revision 4, a product launch film ([D-250](../decisions/operations.md#d-250)): a new opening, an edit driven by the music, no presentation cards, a wide range of assets, Tripo shown at work, a mount only with its rider. It shows the whole making of a model as one dramatized run with every interface one to one ([D-253](../decisions/operations.md#d-253)). The first cut and revision 2 are not published, because their end card has no sound. No shot may show a weapon fault (D-211), and every unit shown in game has its sounds (D-233) | Narration in Algieba, authoritative delivery ([D-256](../decisions/operations.md#d-256)). His look at the sheet of candidate assets ([D-252](../decisions/operations.md#d-252)), the batch of new models started on 5 Dec (artillery, a tank, a ship, a plane, a building, a prop, and the three lost models again, [D-254](../decisions/operations.md#d-254)), the mounted knight, the rebuilt cut, his look at revision 4 |
| ZIN trailer | ZIN lead, with the video lead (restarts when the stream-ready ZIN build exists) | ZIN game footage is captured only from the stream-ready version that follows the maintainer's own Windows test and the fixes from it ([D-248](../decisions/operations.md#d-248)). Until then this video is built up to its game shots. Decided on 5 Dec ([D-245](../decisions/operations.md#d-245)): the teaser holds game footage and runs on The Ace of Swords. A few game shots are framed on parts that are already presentable ([D-244](../decisions/operations.md#d-244)), come from ZIN's capture lane and are recorded once ([D-243](../decisions/operations.md#d-243)). Earlier state: paused on 5 Dec ([D-238](../decisions/operations.md#d-238)): ZIN is filmed only after its interface review. Plan, two storyboard sheets and a music analysis exist. All seven redrawn pictures are released and a cut exists on both music tracks. A fresh review still names a line shown too briefly and beats without a caption, so the next version comes before the maintainer's comparison. No map shot or model on the map exists before 8 Dec. Fresh stills come from the Linux copy after each build. No armed 3D unit appears before the weapon checks pass | ZIN art in its approved looks, footage from the Linux copy, the ZIN video identity |
| ZIN development video | video lead (parked under [D-251](../decisions/operations.md#d-251), restarts when ZIN footage is allowed) | The same video as the all-in-one ecosystem trailer, with ZIN shown as the example mod being built (D-226). No separate making-of video is made. Its state is the ecosystem trailer's row. | [D-226](../decisions/operations.md#d-226) |
| HOI4 Live Tools videos | Live Tools coordinator (Mac) | The trailer and short of 5 Dec were not accepted ([D-257](../decisions/operations.md#d-257)). A treatment and storyboard go to the maintainer for his yes. The stream of 6 Dec at 12:00 runs only on a build that passed its re-test. | His yes to the treatment, the Mac for capture sessions, a build that passed its re-test, his approval of the cuts |
| All-in-one ecosystem trailer | video lead (parked under [D-251](../decisions/operations.md#d-251), restarts when ZIN footage is allowed) | ZIN game footage is captured only from the stream-ready version that follows the maintainer's own Windows test and the fixes from it ([D-248](../decisions/operations.md#d-248)). Until then this video is built up to its game shots. Decided on 5 Dec ([D-245](../decisions/operations.md#d-245)): the concept is "The Chronicle of Aoaz" with the input-line ending, on The Ace of Swords. Storyboard, beat map and transitions are built now, and each shot is recorded when its content is ready or framed on a presentable part ([D-243](../decisions/operations.md#d-243), [D-244](../decisions/operations.md#d-244)). Earlier state: paused on 5 Dec ([D-238](../decisions/operations.md#d-238)): ZIN is filmed only after its interface review. New direction on 4 Dec ([D-231](../decisions/operations.md#d-231)): the flagship launch film, a dramatized story of creating a whole world, showing only ZIN and no demonstration mod, with short prompts written for the trailer and the Claude Code interface as the recurring element. The earlier cuts in the two-act tool-video form are set aside. Three concepts are built. A fresh review still finds faults in the first one's motion test and the other two are not reviewed, so the pack is not ready for the maintainer's choice. The interface is a faithful rebuild of the Claude desktop app, with no terminal. The film cannot be complete before 8 Dec, when ZIN's map material exists | Finished ZIN material for every beat, passed by the ZIN lane (focus trees, map, mechanics windows, portraits, 3D models, game footage, a Live Tools test). The maintainer's choice of concept and music. The app's final name and the released app's real screens |

The agentic video workflow (D-203) serves these five first. Its rendering base stays HyperFrames with a thin per-shot layer.

## Dependencies between projects

- The kit package pins the tool releases, and Setup installs the kit. Order of a release: tools, then the kit package, then Setup (D-40).
- The app is now called HOI4 Agentic Setup. The rename replaced D-227 (keep the name HOI4 Mod Setup) and changed only user-facing text: the repository, release file names and ids keep `HOI4-Mod-Setup`.
- The weapon checks in the kit are needed by ZIN's armed units, the 3D trailer and the sample units.
- In-game proof depends on Live Tools and on the Linux copy of the game while the Windows game is paused (D-205).
- Harness compatibility and context measurements both need a fresh install made by Setup, so they depend on the kit package and manifest being right.
- Footage for any video is captured from verified builds, after the name and the interface changes that would show in it.

## Waiting for the maintainer

- His decision on the Setup 1.0.0 acceptance table ([D-264](../decisions/operations.md#d-264)).
- His verdict and fix list after the ZIN Windows test.
- His Tripo sign-in when the rehearsal reaches the 3D step ([D-265](../decisions/operations.md#d-265)).
- His yes to the Live Tools treatment.
- The Mac for the macOS install checklist.
- His look at revision 4 of the 3D workflow trailer.
- Windows availability: the Windows game is paused (D-205), and Setup is never started on the Windows machine (D-220).

## Scope classes

- **Release requirement:** the gate above.
- **Supports the release:** fixes for faults found by the benchmarks, the context budget, regression tests.
- **Optional:** the AI companion trailer, further showcase videos, further library breadth in 3D.
- **Long-term, recorded and not started:** HOI4 Factory as the dedicated harness built on this ecosystem. AI gaming partners (real-time play with a real-time companion, HOI4 first, other games much later). Urushi as the later home of the video, recording and companion work.

A controlled feature freeze is in force (D-222). Everything inside the release scope keeps improving: unfinished capabilities, automation, reliability, output quality, context use, learning, the 3D pipeline, install and tests. A small tool or skill that fixes a demonstrated problem is in scope. New projects, large unrelated capabilities, speculative infrastructure and rebuilding systems that work wait until after the public release.

## Research put to use

Research ends in an engineering decision (D-222). Each lead keeps one short findings register for its area. Every significant finding has a status (from discovered to tested and verified, or already covered, rejected, deferred, superseded), the reason, and for a deferred one the condition for looking again. Agents read the register on demand and never load the whole research collection. New research starts from a named problem. A finding that applies to another area goes to that lead.

## How each lead works with this file

Each lead keeps a short record of its own state (what works with the run behind it, what merged, what is open and ranked, the next step) and a resume note that a new session can start from. The coordinator joins the records into this file. When a decision changes, the coordinator updates the decision record and this file, and tells the affected leads.
