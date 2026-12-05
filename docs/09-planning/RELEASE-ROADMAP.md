# Release roadmap: the public ecosystem and the tutorial gate

This is the one authoritative roadmap for the public release of the agentic HOI4 modding ecosystem (D-218). The coordinator keeps it. Every lead reads it at the start of a session and reports changes to the coordinator, who updates it. Decisions live in [decisions in force](../decisions/README.md), and this file points to them instead of repeating them. Last update of the milestone rows: 2026-12-05 12:45. They are being rewritten with a live owner for every row ([D-263](../decisions/operations.md#d-263)).

A row is "verified" only when a run on the public install path proves it, and the lane's record names that run. An implementation that exists is not a state. States: verified, in progress (work running, not verified), open (nobody on it yet), blocked (needs the maintainer, another machine or a release).

## The gate

The maintainer films the "From Zero to Hero" tutorial when all of this is true (D-216, D-218):

- [ ] The software and workflow milestones below are implemented, tested and publicly available.
- [ ] The 3D workflow trailer is finished.
- [ ] The ZIN trailer is finished.
- [ ] The ZIN development video is finished. It is the all-in-one ecosystem trailer, with ZIN as the example mod (D-226).
- [ ] The planned HOI4 Live Tools videos are finished.
- [ ] The all-in-one ecosystem trailer is finished.
- [ ] The whole tutorial workflow has been rehearsed from a clean environment on the public app, tools and install procedures.
- [ ] Remaining blockers are resolved, and accepted limits are stated in the public docs.

Not part of the gate: the AI companion trailer, HOI4 Factory, Urushi integration, other games.

Dates set on 5 December ([D-247](../decisions/operations.md#d-247)): the 3D workflow trailer and the Live Tools videos are finished on the 5th, ideally with ZIN, the ZIN trailer and the all-in-one film. On the 6th the ecosystem is ready for filming: Agent Tools 4.22.1, the kit package that pins it, Setup 1.0.0 after its full audit in containers, and one rehearsal from a clean install. ZIN is made ready for release on the 5th or 6th.

Live Tools videos ([D-257](../decisions/operations.md#d-257)): the trailer and short finished on 5 December were not accepted. They are redone with the Claude Code desktop app and the actual ZIN mod, filmed on the Mac, after the maintainer agrees to a treatment and storyboard. None of them is finished on the 5th.

Tripo MCP ([D-259](../decisions/operations.md#d-259), [D-260](../decisions/operations.md#d-260)): Tripo's own MCP server becomes the primary Tripo route of the 3D workflow. It goes into the tutorial stack of 6 December, so the kit gets a new package tag and Setup 1.0.0 gains a step that connects it. Both wait for a live test.

The gate decides the filming ([D-265](../decisions/operations.md#d-265)): on the evening of 5 December the maintainer set the short list of D-247 beside this gate and chose the gate. The tutorial is filmed when every line above is true, not on a fixed day. The rehearsal includes the 3D step on a clean install with his own Tripo sign-in. The Atlantis example builds its island from an imported map picture, which needs the Agent Tools fix for a new landmass on the base map first ([D-266](../decisions/operations.md#d-266)).

Setup 1.0.0 acceptance ([D-264](../decisions/operations.md#d-264)): on the evening of 5 December about fourteen lines of the 1.0.0 acceptance checklist had no owner. One session works them overnight, and the maintainer decides in the morning, line by line, what ships as a stated limit. The macOS hand check needs his own two security clicks and runs on the Mac after the stream of 6 December unless he says otherwise.

Pacing set on the evening of 5 December ([D-251](../decisions/operations.md#d-251)): the all-in-one film is paused and not attempted on the 5th, ZIN's content makers stop at their evening cutoff except asset generation, which continues at full pace ([D-258](../decisions/operations.md#d-258)), and otherwise only Live Tools runs overnight, so that allowance remains for the maintainer's ZIN fix list, the rehearsal and his filming.

## Software and workflow milestones

| # | Milestone | State | True today | What is left | Lane |
|---|---|---|---|---|---|
| 1 | The app's stable 1.0.0. It keeps its name, HOI4 Mod Setup ([D-227](../decisions/operations.md#d-227)) | open | Latest release is 0.9.8 (4 Dec): diagnostics of a failed run, the Linux Node check before any file changes, the macOS disk image fix and screen fixes. The Update and repair page is in an open pull request with two failing acceptance jobs, and the 3D install step is in another. The first-run problems met on the Mac are in a Setup issue. The 1.0.0 acceptance checklist is in a pull request. A visual tour of 16 screens found 3 critical, 9 major and 18 minor faults. The first name shortlist was declined: the maintainer wants a shorter name of two words | Name chosen by the maintainer. Acceptance criteria written and met with evidence. Linux and macOS lines verified | setup-1-0, release-readiness |
| 2 | A polished, highly automated desktop app | open | No visual tour or click audit of the running app exists yet. Known faults in 0.9.7: 3D setup skipped without a Meshy key, a missing Linux Node found only after files changed, empty diagnostics | Visual tour, defect list, click audit, fixes, screenshot regression tests | setup-1-0 |
| 3 | The web edition at realistic parity | open | Web newcomer fixes are in a pull request. A parity pull request is open with green checks and stays unmerged until its new screens have been looked at. Firefox and WebKit have not run on it. A manual path after an assistant error is approved (D-213). No desktop against web comparison exists | Parity table, no dead controls, browser tests, a parity check in CI | setup-web-parity |
| 4 | A complete and stable agentic modding workflow | in progress | Kit work merged on 4 Dec: burn settle, learning system, Tripo API route, planning round with autonomy levels. Kit package `package-2026-12-04` is published and pins Agent Tools 4.22.0 and hoi4-imagegen 0.4.8. A batch of 15 reviewed branches landed on main after the tag. The Atlantis walk-through on Sonnet stopped at 3 of 13 features | The Atlantis benchmark on the released package. A second batch of reviewed branches. A package tag that carries both batches | kit-atlantis, kit-learning, kit-previews, kit-compat, ecosystem-audit |
| 5 | Reliable install with minimal steps | in progress | The manual install from kit main passed on clean ubuntu-24.04 and macos-15 runners (the kit's Clean install job, `scripts/e2e_clean_install.py`) and in a scratch WSL run. Windows clean-install runs exist. A clean install from the released package ZIP passed on Linux, without the checks that need the game. Setup 0.9.8's fresh installs of the new package on Linux and Windows are not recorded yet, and macOS is not run by hand | The released downloads on all three systems. The macOS checklist on the Mac. Recovery and update scenarios | release-readiness |
| 6 | Provider and harness compatibility | in progress | Inventory done: Setup offers 17 coding clients plus the DeepSeek harness. Codex is not proven, because the ChatGPT sign-in is kept for image generation (D-234) and its runs are recorded as not run. A compatibility table is on a kit branch and a Setup pull request is open | A real run of the same three tasks per installed harness. A tested compatibility table in the kit docs | harness-independence |
| 7 | Context efficiency, persistent learning, adaptive autonomy | in progress | The static context baseline is measured. The learning system and the autonomy levels are merged. A small-model proof of the learning system is running | Task measurements, a context budget check in the kit, the proof result, both ends of autonomy shown on Sonnet | context-efficiency, kit-learning, kit-atlantis |
| 8 | Interactive planning and automatic previews | in progress | The planning round is merged. The preview audit exists, and its gallery has not been reviewed by the maintainer | Preview kinds verified on a fresh install. Gallery reviewed | kit-atlantis, kit-previews |
| 9 | A complete, reliable 3D asset workflow | in progress | The top gap is weapon handling (D-211): grip, direction, use in the attack, penetration. Checks, a weapon close-up sheet and a posed blow are in open pull requests. Every unit must have its sounds (D-233): a kit branch adds a default sound plan and a blocking check, with its full validation and the in-game hearing still open. No fire or cog set is approved. The bootstrap check crashed without numpy on a clean machine. Setup offers the 3D option on Windows only. In-game validation runs only on the Linux copy (D-205) | Weapon checks merged and passing on three weapon kinds. The mounted rider. Sample units approved. A clean-install 3D run. In-game validation of exported assets | 3d-template-3, 3d-research, 3d-public-d193, 3d-fire-cogs |
| 10 | Submods and compatibility-first modding (D-206) | in progress | Lane started on 4 Dec. Nothing verified yet | Skill and checks merged. The Chaos Redux with Kaiserreich benchmark report, with verified and theoretical compatibility kept apart | kit-compat |
| 11 | Clean, documented public tools and MCP servers | in progress | Agent Tools 4.22.0 is released (4 Dec) with the event writer fix. Fix release 4.22.1 (exclusive focus lines, the Intel Mac tools) has its last fix merged and its release branch pushed. The release itself is the next step. hoi4-imagegen 0.4.8 has no blocker. Live Tools: only Windows has a working published install today (1.4.2, the Python server, not tested on game 1.20.1). The published macOS and Linux native runtimes read game 1.19.4.1 only and refuse 1.20.1. Pre-release 1.5.0-beta.2 is published (4 Dec). Its Linux runtime is for developers and unverified. The docs point at 1.4.2 again. The testing mode ran live on the native macOS runtime on 4 Dec | Agent Tools 4.22.1 out. Audit findings fixed. Live Tools: a stable 1.5.0, and a Windows native runtime or a plain statement that Windows stays on the Python server. A build migration for the game patch expected about 10 Dec | at-rust-4, ecosystem-audit, Live Tools coordinator |
| 12 | ZIN finished | in progress | The ZIN lead runs its lanes with its own plans. ZIN has 11 armed unit models, none checked against the weapon rules yet. The roster apply is held until the tag ceiling is proven. ZIN is run on the Mac only to film the Live Tools videos ([D-257](../decisions/operations.md#d-257), which withdrew D-246). Its error log is cleared on the Linux copy by the ZIN lane | The ZIN lead's own list. The Mac start's error log. The 11 armed units through the weapon checks | ZIN lead |
| 13 | End-to-end tests from clean environments | in progress | The thirteen scenarios of D-212 are assigned to lanes. The clean manual install passed on Linux and macOS runners. No other scenario is recorded as passed on the public install path | Each scenario run and recorded with effort, time and faults | every lane |
| 14 | The tutorial rehearsal | open | Not run. It needs the released app, kit package and tools | A full run from one short prompt on Sonnet on a clean install, with every manual step counted | release-readiness |

## Required videos

These five are the first priority of the remaining time (D-223). Video renders get slots and memory before other heavy jobs.

The detailed plan of each video stays with its owner and is not restated here.

| Video | Owner | State | Depends on |
|---|---|---|---|
| 3D workflow trailer | 3d-trailer-4 | Revision 3 was delivered on 5 Dec. It is rebuilt as revision 4, a product launch film ([D-250](../decisions/operations.md#d-250)): a new opening, an edit driven by the music, no presentation cards, a wide range of assets, Tripo shown at work, a mount only with its rider. It shows the whole making of a model as one dramatized run with every interface one to one ([D-253](../decisions/operations.md#d-253)). The first cut and revision 2 are not published, because their end card has no sound. No shot may show a weapon fault (D-211), and every unit shown in game has its sounds (D-233) | Narration in Algieba, authoritative delivery ([D-256](../decisions/operations.md#d-256)). His look at the sheet of candidate assets ([D-252](../decisions/operations.md#d-252)), the batch of new models started on 5 Dec (artillery, a tank, a ship, a plane, a building, a prop, and the three lost models again, [D-254](../decisions/operations.md#d-254)), the mounted knight, the rebuilt cut, his look at revision 4 |
| ZIN trailer | ZIN lead, with the video lead | ZIN game footage is captured only from the stream-ready version that follows the maintainer's own Windows test and the fixes from it ([D-248](../decisions/operations.md#d-248)). Until then this video is built up to its game shots. Decided on 5 Dec ([D-245](../decisions/operations.md#d-245)): the teaser holds game footage and runs on The Ace of Swords. A few game shots are framed on parts that are already presentable ([D-244](../decisions/operations.md#d-244)), come from ZIN's capture lane and are recorded once ([D-243](../decisions/operations.md#d-243)). Earlier state: paused on 5 Dec ([D-238](../decisions/operations.md#d-238)): ZIN is filmed only after its interface review. Plan, two storyboard sheets and a music analysis exist. All seven redrawn pictures are released and a cut exists on both music tracks. A fresh review still names a line shown too briefly and beats without a caption, so the next version comes before the maintainer's comparison. No map shot or model on the map exists before 8 Dec. Fresh stills come from the Linux copy after each build. No armed 3D unit appears before the weapon checks pass | ZIN art in its approved looks, footage from the Linux copy, the ZIN video identity |
| ZIN development video | video-lead | The same video as the all-in-one ecosystem trailer, with ZIN shown as the example mod being built (D-226). No separate making-of video is made. Its state is the ecosystem trailer's row. | [D-226](../decisions/operations.md#d-226) |
| HOI4 Live Tools videos | Live Tools coordinator | Four are planned: the trailer in two acts (draft 2 exists on stand-in footage), the narrated campaign film (outline), the raw full-length run (assembler tested) and a vertical short with clips (drafts). All wait for a clean recorded campaign, by the maintainer's word. The Live Tools coordinator reports his answer of 4 Dec: the tool comes first and the video work starts when the time demands it, and the testing mode gets its own trailer or a part of the main one. Every gameplay shot in the drafts is a stand-in. Real footage so far: two peace-only recordings of 29 Nov | The maintainer's word to record, the Mac for one sitting of several hours and for capture sessions, a build that plays the campaign well, his approval of the cuts |
| All-in-one ecosystem trailer | video-lead | ZIN game footage is captured only from the stream-ready version that follows the maintainer's own Windows test and the fixes from it ([D-248](../decisions/operations.md#d-248)). Until then this video is built up to its game shots. Decided on 5 Dec ([D-245](../decisions/operations.md#d-245)): the concept is "The Chronicle of Aoaz" with the input-line ending, on The Ace of Swords. Storyboard, beat map and transitions are built now, and each shot is recorded when its content is ready or framed on a presentable part ([D-243](../decisions/operations.md#d-243), [D-244](../decisions/operations.md#d-244)). Earlier state: paused on 5 Dec ([D-238](../decisions/operations.md#d-238)): ZIN is filmed only after its interface review. New direction on 4 Dec ([D-231](../decisions/operations.md#d-231)): the flagship launch film, a dramatized story of creating a whole world, showing only ZIN and no demonstration mod, with short prompts written for the trailer and the Claude Code interface as the recurring element. The earlier cuts in the two-act tool-video form are set aside. Three concepts are built. A fresh review still finds faults in the first one's motion test and the other two are not reviewed, so the pack is not ready for the maintainer's choice. The interface is a faithful rebuild of the Claude desktop app, with no terminal. The film cannot be complete before 8 Dec, when ZIN's map material exists | Finished ZIN material for every beat, passed by the ZIN lane (focus trees, map, mechanics windows, portraits, 3D models, game footage, a Live Tools test). The maintainer's choice of concept and music. The app's final name and the released app's real screens |

The agentic video workflow (D-203) serves these five first. Its rendering base stays HyperFrames with a thin per-shot layer.

## Dependencies between projects

- The kit package pins the tool releases, and Setup installs the kit. Order of a release: tools, then the kit package, then Setup (D-40).
- The app keeps its name, HOI4 Mod Setup ([D-227](../decisions/operations.md#d-227)), so no release or public text waits for a rename.
- The weapon checks in the kit are needed by ZIN's armed units, the 3D trailer and the sample units.
- In-game proof depends on Live Tools and on the Linux copy of the game while the Windows game is paused (D-205).
- Harness compatibility and context measurements both need a fresh install made by Setup, so they depend on the kit package and manifest being right.
- Footage for any video is captured from verified builds, after the name and the interface changes that would show in it.

## Waiting for the maintainer

- The 3D workflow trailer: his look at the sheet of candidate assets, then his look at revision 4.
- The Mac: the macOS install checklist, the Live Tools clean campaign run, footage capture.
- Live Tools: whether the trailer's second act is reworked around mod testing now that testing is the main mode.
- The flagship film and the ZIN trailer: concept and music are chosen ([D-245](../decisions/operations.md#d-245)). Next from him: his verdict on each finished cut.
- The ZIN interface review ([D-238](../decisions/operations.md#d-238)): his look at the browsable before and after review once the ZIN lane has it ready. The other lanes restarted on 5 Dec on his word ([D-236](../decisions/operations.md#d-236)).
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
