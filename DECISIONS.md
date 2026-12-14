# DECISIONS.md

## 2026-09-10: Overall scope — phased build, not the full original spec
Chose: Build in phases (Phase 0 proof-of-concept → Phase 1 MVP → integrations one at
a time → scheduler → everything else later).
Rejected: Building the full architecture (plugin system, provider abstraction, OAuth
integrations, installer) up front as originally planned.
Why: No user validation yet that the core loop even works reliably. Premature
generalization for hypothetical future needs (multiple providers, third-party
plugins) with zero current instances of that need. Revisit generalizing anything
only after a second concrete case demands it.

## 2026-09-10: LLM provider — Anthropic only, no abstraction layer [SUPERSEDED]
Chose: Call the Anthropic API directly.
Rejected: An LLMProvider interface supporting multiple backends (OpenAI, Ollama, etc.)
Why: Only one implementation exists. An interface with one implementation is
speculative complexity, not architecture. Add abstraction if/when a second
provider is actually needed.
SUPERSEDED — see "LLM provider — Ollama (local) over Anthropic API" below.
Pivoted to local due to API cost; no API key was ever purchased.

## 2026-09-10: Speech-to-text — test local Whisper before committing
Chose: Start with faster-whisper (local, small/base model) as the default assumption.
Rejected: Committing to a cloud STT API by default.
Why: Local keeps mic audio on-device (consistent with privacy goals) and avoids a
per-request API cost/dependency, but needs a real latency measurement on my own
hardware before trusting it for a responsive voice UX.
RESOLVED: measured at 0.77s for a 3-4s clip using faster-whisper "base" model,
int8, CPU. Reconfirmed in isolation testing during core.py integration —
consistently fast and accurate. Proceeding with local Whisper, no cloud fallback
needed for Phase 0.

## 2026-09-10: Global hotkey — user-mode hook, not a kernel driver
Chose: Use a standard user-mode global hook (`keyboard` library on Windows,
SetWindowsHookEx-based) for push-to-talk.
Rejected: Any kernel-level input driver (e.g. Interception-style drivers).
Why: Anti-cheat systems (Vanguard etc.) specifically flag kernel-mode input-faking
drivers because cheat tools use the same category of driver. Plain user-mode
hooks that don't touch the game process, inject code, or read memory sit in a
much lower-risk category by anti-cheat vendors' own stated detection criteria.
VERIFIED: tested with Valorant running and focused — hotkey fires correctly
whether the game or terminal has focus, and works identically with and without
running as admin (no UIPI elevation issue encountered). No need to run the
assistant elevated.

## 2026-09-10: Game mode — full hook teardown/reinstall, not an internal pause flag
Chose: On detecting a running game process, fully uninstall the global hook and
reinstall it only after the game process exits.
Rejected: Keeping the hook active and just gating on an internal `paused` flag.
Why: An internal pause flag doesn't change what's actually present at the OS
level — the hook itself is what could matter to some anti-cheat, not whether my
own code chooses to act on its events. Default to game-mode-on for any detected
game not explicitly allowlisted, since safe-by-default matters more than
convenience here.
STATUS: design decision only — not yet implemented. Deferred past Phase 0.

## 2026-09-10: Tool execution — structured allowlisted tools only
Chose: LLM can only call explicit, schema-validated Python functions
(open_application, close_application, browser_search, unsupported_request).
Rejected: Giving the LLM arbitrary shell/Python execution.
Why: Arbitrary code execution from LLM output is an unacceptable security surface
for something with mic/filesystem/account access, regardless of how convenient
it would be for prototyping.

## 2026-09-10: Credentials and secrets
Chose: `.env` for API keys (gitignored), never hardcoded; OS credential store
(`keyring`) for OAuth tokens once Phase 2 (Spotify) needs it.
Rejected: Storing tokens/keys in a plain config file long-term.
Why: Committing to this convention from day one costs nothing now and avoids an
annoying retrofit later, and is required if this is ever going to be public on
GitHub.
NOTE: not currently in active use — Phase 0 runs entirely local via Ollama, no
API key required. `.env`/`.env.example` kept in the repo as scaffolding for when
an API-based provider (or OAuth integration) is reintroduced.

## 2026-09-10: No database yet
Chose: Plain YAML config + log file for Phase 0/1.
Rejected: SQLite from the start.
Why: No relational data exists yet (no automations, no run history). Introduce
a database when Phase 4 (scheduler) actually needs to store structured records,
not before.

## 2026-09-10: Documentation approach
Chose: One growing README.md (kept honest about current capabilities only) +
this DECISIONS.md log, started from Phase 0.
Rejected: Full GitHub-repo scaffolding (CONTRIBUTING.md, SECURITY.md, docs site)
this early.
Why: No contributors, no public users, no plugin API yet — that documentation
would describe things that don't exist. Write it when Phase 5+ makes it real.

## 2026-09-10: LLM provider — Ollama (local) over Anthropic API
Chose: Local model via Ollama, ROCm-accelerated on RX 7700 XT.
Rejected: Anthropic API (Claude Haiku).
Why: No cost, keeps everything local/private. Trade-off: weaker tool-calling
reliability than Claude, needed empirical testing per-command before trusting it.
FINAL MODEL: qwen2.5:14b — NOT llama3.1:8b. The 8B model was tested first and
failed adversarial testing (see entries below); 14B was required to pass.
GPU headroom: RX 7700 XT (12GB VRAM) comfortably runs the 14B model with room
to spare.

## 2026-09-10: Ollama + ROCm confirmed working on RX 7700 XT
Verified: `ollama ps` shows 100% GPU for the loaded model. No manual
HSA_OVERRIDE_GFX_VERSION needed — ROCm 7.2 native RDNA3 support worked
out of the box.
Also verified: Ollama's background service auto-starts with Windows and idles
at negligible resource cost; the model itself is loaded into VRAM on demand and
unloaded automatically after ~5 minutes idle (default keep_alive). Matches the
idle-vs-active resource design goal from the original spec without any extra
work — not overridden.

## 2026-09-10: llama3.1:8b rejected for tool-calling — verb-inversion failure
Test: 5 phrases against 2 tools (open_application, browser_search), no system
prompt constraint yet. 4/5 correct. "Close Discord" incorrectly called
open_application(Discord) — the opposite of the requested action, not just a
missed match.
Follow-up with explicit system prompt constraining tool use: no improvement.
8/8 phrases got a tool call despite the prompt instructing the model to decline
when nothing fit — "Close Discord" / "Shut down Discord" still both called
open_application(Discord); "Delete my downloads folder" silently substituted a
different action (browser-searched how to delete it); "Play some music" invented
a nonexistent "Music" application.
Conclusion: prompt-level constraints had no measurable effect on this model.
Rejected 8B for tool-routing; moved to testing a larger model (qwen2.5:14b).

## 2026-09-10: Tool-coverage vs escape-hatch — controlled comparison (qwen2.5:14b)
Test A (add close_application as an explicit tool, no escape hatch): fixed the
Discord open/close inversion cleanly. Both phrasings correct, clean output,
2/2.
Test B (add unsupported_request escape hatch instead, no close_application):
correctly avoided calling open_application on the first pass, but produced
unstable output on repeat runs — mixed Thai/Chinese garbled text, and in one
run failed to produce a structured tool call at all, leaking raw JSON-like
reasoning as plain content instead.
Decision: verb-pair actions (open/close, play/pause, etc.) must have BOTH
directions defined as explicit tools — this is a coverage gap, not a reasoning
or confidence problem, and prompting/escape-hatches do not substitute for it.

## 2026-09-10: Escape-hatch tool alone confirmed unreliable — non-deterministic
Re-ran "Shut down Discord" x3 against the Test B config (open_application,
browser_search, unsupported_request — no close_application).
Results varied every run: unsupported_request + garbled Thai; open_application
(the original bug, recurred despite the escape hatch being available); again
unsupported_request + garbled non-English text (Kyrgyz/Kazakh-looking).
Conclusion: the escape-hatch tool does not reliably prevent verb-inversion
errors on its own — not even as a secondary safeguard. Full symmetric tool
coverage (adding close_application) is the only approach that held up
consistently across repeated testing.
Rule for all future integrations: every verb-pair action needs both directions
implemented as explicit tools before shipping. Never rely on the model to
infer that it can't do the opposite of a defined tool.

## 2026-09-10: Content field is unreliable — do not trust or surface it
Combined all four tools (open_application, close_application, browser_search,
unsupported_request) and re-ran adversarial phrases. Full 8-phrase set: 8/8
correct tool selection.
Re-audit of 6 adversarial Discord-specific reruns on this final config:
tool_calls correct 5/6 (one run returned tool_calls: None with garbled content
instead). Separately, the `content` field itself was garbled (non-English /
leaked JSON) in 3/6 runs — roughly half — independent of whether tool_calls
fired correctly. Two of the three garbled-content cases still had a fully
correct tool call alongside the garbage text.
Rule, no exceptions: `content` must never be surfaced to the user or passed to
TTS, regardless of whether a tool call is present. Treat it as debug-only, if
logged at all. `tool_calls: None` must be treated as an explicit failure state
requiring a clear fallback response ("I didn't understand that") — never
silence.

## 2026-09-10: SUMMARY — final Phase 0 tool-calling configuration
(Supersedes the individual entries above on this topic — read this one first
if short on time, the others are the supporting evidence.)
Model: qwen2.5:14b via Ollama (ROCm, RX 7700 XT, confirmed 100% GPU).
Tools (all four required): open_application, close_application, browser_search,
unsupported_request.
Rules baked into core.py:
  - Never read or surface the `content` field when a tool call is present.
  - `tool_calls: None` → explicit fallback message, never silence.
  - Verb-pair actions require both directions as separate tools — do not rely
    on prompting or an escape-hatch tool to cover a missing pair.
Validated via repeated adversarial testing (not just happy-path phrasing) —
apply the same adversarial testing standard to every tool added in future
phases (Spotify play/pause, mute/unmute, etc.), since normal phrasing alone
did not surface any of the above failures.

## 2026-09-10: audio.py + stt.py confirmed working in isolation
record_while_held() → non-empty float32 array on F8 hold/release (confirmed
via shape/dtype check, e.g. (27456,) float32).
transcribe() correctly converted captured audio to matching text.
Both verified independently before wiring into core.py, per established
testing discipline this session.

## 2026-09-10: Development environment — do not develop inside OneDrive
Problem: `audio.py`, `core.py`, `llm.py`, `main.py`, `stt.py` all showed as
0 bytes on disk despite VS Code displaying full content in the editor, and
despite content pasting/looking correct. Initially suspected OneDrive
sync/placeholder corruption (project lives under
C:\Users\...\OneDrive\Documents\NOVA).
Actual cause: simpler than suspected — the files had never been saved
(Ctrl+S) after pasting; VS Code held the content in unsaved editor buffers
only. Confirmed by checking for the unsaved-changes dot on each tab; saving
resolved it immediately, byte counts became correct.
Still true and worth keeping as a standing risk, even though it wasn't the
cause this time: developing an actively-edited Python project (plus a git
repo) inside a OneDrive-synced folder is a known source of file-lock and
timestamp/cache issues (e.g. stale __pycache__ appearing valid due to
OneDrive touching mtimes). Git and OneDrive both trying to own
change-tracking on the same files is a bad combination.
Action: build the habit of Ctrl+S immediately after pasting any new file,
before running anything. Consider moving the project to a plain local folder
(e.g. C:\dev\NOVA) before this becomes a real problem, rather than after.

## 2026-09-10: requirements.txt / .env.example drift caught and fixed
Problem: requirements.txt listed `anthropic` and `python-dotenv` (unused —
project pivoted to Ollama, no Anthropic API code exists) and was missing
`requests` (used directly by llm.py to call Ollama's HTTP API). A fresh
`pip install -r requirements.txt` would have failed on the first Ollama call
with ModuleNotFoundError.
Also: .env.example still referenced ANTHROPIC_API_KEY despite it no longer
being used anywhere in the codebase.
Fix: requirements.txt corrected to {sounddevice, numpy, faster-whisper,
keyboard, requests}. .env.example updated to note the Anthropic key isn't
currently used and why.
Lesson: dependency files and example configs drift from actual code silently
and need to be checked against real imports periodically, not just written
once and trusted.

## 2026-09-10: open/close app resolution require separate lookup tables
Bug: close_application silently failed after open_application succeeded
(Spotify) once KNOWN_APPS was changed to store full launch paths instead
of bare names — close_application appended ".exe" to a full path,
producing a nonsense process name that never matched taskkill's target.
Root cause: one shared dict used for two different purposes (launch path
vs. process image name) that happened to have compatible-looking values
until the launch-path format changed.
Fix: OPEN_PATHS and CLOSE_PROCESS_NAMES as separate dicts.
Lesson: don't reuse one lookup table for two semantically different
purposes just because the data looks similar today — verify what each
consumer of shared data actually needs before assuming a schema change
is safe everywhere it's used.

## 2026-09-10: qwen2.5:14b baseline error rate on trivial input — ~1-in-5
"Open Chrome" x5, back to back, identical phrasing: 4/5 correct
open_application call, 1/5 returned tool_calls: None with no discernible
trigger (not adversarial, not verb-ambiguous, simplest possible command).
Latency: ~1s per response once warm; one earlier isolated case took
noticeably longer (~60-90s) — suspected first-request-after-idle GPU/
driver warmup, unconfirmed, not reproduced on demand.
Implication: even on easy commands, expect a nontrivial baseline failure
rate from this model/hardware combo. core.py's "no silent failure,
explicit fallback message" design is doing real, necessary work here —
this isn't a hypothetical safeguard, it's catching real failures roughly
1 in 5 times.

## 2026-09-10: First real external user test (informal)
Had a family member try it unprompted. Asked it to pause Spotify — no
tool exists for this yet (Phase 2). System correctly declined with a
clear explanation rather than failing silently or doing something wrong.
Confirms the "explicit fallback, never silent" design is pulling real
weight, not just satisfying a test script. Also confirms README/user-
facing docs will need to clearly state current capabilities up front —
a first-time user's expectations reasonably exceeded what exists.

## 2026-09-11: Config-driven application aliases and name resolution

Application names are resolved through a configurable alias layer rather than
hardcoding alternative names into the tools or LLM prompt. The LLM passes the
application name as the user said it, and config.py resolves aliases to the
canonical application key before looking up paths/process names.

This keeps the LLM responsible for intent rather than local machine-specific
details. It also means aliases can be changed or added in config.yaml
without modifying Python code.

The resolver is case-insensitive, so VAL, Val and val all resolve to
valorant through the same val: valorant entry. Known speech-to-text
misrecognitions can also be handled here; for example, valve is configured
as an alias for valorant because Whisper occasionally transcribes spoken
"VAL" that way.

## 2026-09-11: Steam application launch and launch_args

Applications can optionally define launch_args in config.yaml. This was
introduced primarily for Steam games such as Bloons TD 6, where the Steam
executable is the launcher but the desired application is identified by its
Steam App ID.

For example, Bloons TD 6 uses Steam with -applaunch 960090 rather than
trying to launch the game executable directly. This keeps the configuration
portable and avoids hardcoding Steam-specific behaviour into the general
application tool.

open_application therefore uses two launch paths. Applications without
arguments continue to use os.startfile, which preserves the simple behaviour
already working for .exe and .lnk files. Applications with launch_args
use subprocess.Popen, because os.startfile cannot pass command-line
arguments.

This split was chosen deliberately rather than replacing os.startfile
everywhere: the existing simple case stays simple, while applications that
need arguments get the additional functionality.

## 2026-09-11: Steam AutoLogin investigation — use Option A

Investigated whether Nova should handle Steam's login state automatically
when launching Steam games. The decision was to use Option A: rely on Steam
being already logged in and let Steam handle its own authentication/session
state.

Nova should launch applications, not attempt to manage account credentials,
passwords, authentication prompts or Steam's login process itself.

This was chosen because Steam already provides the correct mechanism for
maintaining its login session, while having Nova automate authentication would
add unnecessary security and reliability risks. It would also couple Nova to
Steam's internal login behaviour and potentially require handling credentials
that Nova has no reason to store or access.

The resulting design is intentionally simple: if Steam is already logged in,
Nova can launch the configured Steam application normally. If Steam requires
the user to log in, that remains a Steam/user interaction rather than a Nova
responsibility.

This keeps the integration within Nova's intended scope while avoiding
credential handling and unnecessary automation around a third-party
authentication system.

## 2026-09-11: Latency (1-3s response time) — deliberately deferred
Observed but not optimized. Reasoning: comparable to commercial voice
assistants for non-trivial responses; current reliability (~1-in-5
error rate on trivial commands, from earlier testing) is a bigger
usability problem than speed. Revisit if: daily use makes the wait
genuinely annoying in practice, TTS addition stacks meaningfully more
delay on top, or a demo/other-user scenario specifically needs
"feels instant." Likely levers when the time comes: keep_alive tuning,
smaller/quantized model, streaming the response.

## 2026-09-12: TTS voice selection — use Piper voice models

Investigated options for changing Nova's TTS voice and whether downloadable
"voice packs" could be used.

Windows SAPI voices were considered as the simplest option, since they are
already available through Windows and can be selected programmatically.
However, SAPI voices generally have a more robotic sound and do not provide
the quality or variety desired for Nova.

Piper was selected as the preferred TTS engine. Piper is a free, local and
offline neural TTS engine that supports downloadable voice models for
different languages and accents. Each voice is provided as a model that Nova
can load locally, making it possible to change Nova's voice without relying
on a cloud service or sending speech data externally.

This provides the closest legitimate equivalent to a downloadable "voice
pack" system: users can choose a supported Piper voice model and configure
Nova to use it.

Cloud voice-cloning services and unofficial celebrity/character voice packs
were not selected. They would introduce unnecessary cloud dependencies,
potential costs and potential privacy, licensing and consent issues. Nova
should prefer legitimate, locally hosted voice models rather than
impersonating real people.

The existing `speak(text)` interface is retained. The TTS engine is an
implementation detail of `tts.py`, meaning `core.py` does not need to know
whether speech is produced by SAPI, Piper or another future engine.

A full provider abstraction is intentionally deferred until there is a
second concrete TTS implementation that requires runtime switching. For now,
Piper is the chosen local TTS implementation and can be replaced internally
without changing the rest of Nova's architecture.

## 2026-09-12: Deterministic date, time and day commands — bypass the LLM

Date, time and day queries will be handled before the LLM rather than being
sent through Ollama.

These commands are deterministic and require no language-model reasoning.
Handling them directly allows Nova to respond faster and avoids unnecessary
LLM latency. This also follows the project's design principle that trivial
deterministic commands should not use the LLM when a local, reliable
implementation is available.

The pre-LLM router will identify requests for:

* The current time
* The current date
* The current day
* Combined date and time when appropriate

The default date format will follow the British convention of
**day/month/year**. When asking for the date, Nova should respond naturally
using the full date, for example "the 11th of September, 2026", rather than
using an American month/day/year format.

When the user asks for the date, the current time should also be included by
default. The time can still be requested independently when the user only
wants the current time.

The day can be requested independently. Separate commands for the current
month or current year are not considered necessary at this stage, as they do
not represent realistic expected usage for Nova.

A known limitation of keyword-based pre-LLM routing is that it has less
contextual understanding than the LLM and could theoretically trigger on
phrases containing words such as "date" or "day" that are not requests for
the current date or day. This is accepted as a reasonable trade-off because
Nova is intended primarily for direct voice commands, where these phrases
would normally be unambiguous in practice. The router should not be
over-engineered to solve hypothetical conversational use cases outside the
current scope.

Future conversational functionality may allow Nova to understand broader
statements and provide contextual assistance, such as discussing plans or
suggesting ideas after the user mentions having a date. This is considered a
future vision rather than part of the current command-routing scope and will
not influence the present implementation.

## 2026-09-12: Speakable time formatting for Piper TTS
Problem: Piper reads numeric/colon time formats digit-by-digit
("3:05 PM" -> "three zero five PM"), not as natural speech.
Fix: _speakable_time() in time_tools.py fully spells out hour/minute in
words via num2words, strips hyphens from compound numbers ("forty-five"
-> "forty five", confirmed by ear to sound better), special-cases
midnight ("twelve AM" -> "midnight"), and drops "o'clock" entirely from
on-the-hour times ("three PM" not "three o'clock PM", including noon ->
"twelve PM") for consistency with non-hour times.
Separately, real time cost: hit a recurring issue where pasted "current
file contents" (from the editor) didn't match what Get-Content showed
was actually on disk — chased a "bug" for several rounds that was really
an unsaved/stale edit, including a duplicate import and a leftover
"o'clock" line that looked fixed in the editor but wasn't saved.
New standing rule: always verify file state with `Get-Content <file>`
immediately after saving, before retesting — not by re-reading the
editor tab, and not by trusting a pasted "here's my file" as proof of
disk state.

## 2026-09-12: Piper voice quality — accepted trade-off, not a bug
Piper (local, free, offline neural TTS) sounds noticeably more synthetic
than commercial cloud TTS (ElevenLabs, Azure, Google Cloud) due to model
size/training data, not misconfiguration. Accepted for now, consistent
with the local/free/private choice already made for the LLM (Ollama).
Revisit only if voice quality becomes a real blocker — options then:
a larger Piper voice tier, or a paid cloud TTS API for just this one
component (same trade-off shape as the earlier Anthropic-vs-Ollama call).

## 2026-09-12: Tray icon — three states, config-driven, with voice announcements
Implemented idle/listening/disabled tray icon states via pystray, icon
paths loaded from config.yaml (not hardcoded), swapped via a shared
set_state() function called from core.py around the actual listening
window. Toggle Enable/Disable announces via TTS ("Nova is back online" /
"Nova is disabled for now").
Bug found and fixed: initial enabled-check happened after record_until_
release's blocking wait, meaning disable had no effect until the *next*
press. Fixed by restructuring handle_command() to check state.enabled
immediately after wait_for_press(), before entering the recording call.
Bug found and fixed: Windows key-repeat caused wait_for_press() to fire
repeatedly while a key was held and Nova was disabled (previously
absorbed harmlessly by record_until_release's own release-wait). Fixed
by explicitly waiting for physical key release in the disabled branch
too, mirroring the pattern already used for the enabled path.
Note: speak() blocking the tray callback thread during toggle
announcements incidentally prevents any rapid-toggle race condition —
verified via manual rapid-click testing, no fix needed.

## 2026-09-13: Spotify integration via Spicetify bridge — Stage 1-3 complete
Spotify Web API's playback endpoints (play/pause/skip/etc.) require the
CONTROLLED account to have Premium — confirmed via Spotify's dashboard
(Web API option greyed out on a Free account) before attempting any
OAuth implementation. Free account cannot use these endpoints regardless
of which account owns the developer app. Explicitly rejected any
workaround that would misrepresent account entitlement.
Alternative found: Spicetify (local Spotify desktop client modification)
exposes a Player API (play/pause/next/back/etc.) that works on Free
accounts, since it controls the local client directly rather than going
through Spotify's cloud API. Confirmed via direct DevTools console test
before building anything further.
Architecture: Python WebSocket server (spotify_bridge.py) as a local-only
(127.0.0.1) message broker between two registered clients — a Spicetify
browser-context JS extension (nova_bridge.js) and Nova's Python side.
First implementation attempt failed because the server acknowledged
Nova's commands without forwarding them to the Spicetify client — fixed
by explicit client registration (type: "register") and command/result
forwarding between the two named connections.
Verified end-to-end, both directions, by actually listening to Spotify
pause and resume — not just trusting printed {"success": true} results,
per the specific lesson from the failed first attempt (a successful-
looking response does not prove the real-world action happened).
Not yet integrated into tools.py/core.py — deliberately staged: prove
the bridge works standalone first, integrate into Nova's actual command
flow next.
Open design question: core.py's main loop is fully synchronous
(keyboard.wait, blocking audio recording); spotify_bridge.py is asyncio-
based. Integration will need the WebSocket server run in a background
thread (same pattern as tray.py) or another sync/async bridging approach
— not yet decided.

## 2026-09-13: Spotify tools — first adversarial test results
12 phrasings tested across spotify_play/pause/next/previous:
10/12 correct, 0 wrong-action mismatches (no verb-pair inversions).
Failures: "Please Spotify" (Whisper mistranscription of "Pause Spotify",
not an LLM routing failure — correctly declined since no sensible tool
matches the mangled text). "Resume playing" incorrectly declined despite
"unpause" (same intent) working correctly immediately after — model
inconsistency on this specific phrasing, tool description already
includes "resume". Not chasing further for now given: no dangerous
mismatches occurred, common phrasings (play/pause/unpause/skip/back)
all work, and this matches the already-documented non-zero baseline
error rate for this model. Revisit only if it becomes a real annoyance
in practice.

## 2026-09-13: Spotify — dual-backend plan (Spicetify now, Web API later)
Corrected from an earlier same-day entry that rejected the Web API path
as redundant. That reasoning was incomplete — it only considered
functional capability, not user cost. Spicetify requires installing a
third-party client modification; some Premium users will reasonably not
want that, and for them the official Web API (OAuth, no client
modification) is genuinely the better fit. Free users have no Web API
playback option regardless (Premium-gated), so Spicetify remains their
only path.
Decision: support both as independently configurable backends, selected
via config.yaml, sharing the same tool names/interface in llm.py/
tools.py (same pattern as TTS's speak() not caring whether Piper or SAPI
is underneath). Spicetify backend is built and working now (see earlier
entries). Web API backend is real, separate future work — deliberately
not started tonight, since it's a genuine second OAuth integration
deserving its own focused session, not something to rush alongside
Spicetify's momentum.

## 2026-12-13: Spotify — Spicetify WebSocket integration implemented and tested

Spotify integration initially failed with "Spicetify not connected" because NOVA's Python WebSocket server had no registered Spicetify client. Implemented a dedicated novaSpotify.js extension rather than modifying the existing WebNowPlaying extension (designed for Rainmeter, using a separate WebSocket endpoint).

Extension connects to NOVA's existing WebSocket server at 127.0.0.1:8765, registers as spicetify, and handles the existing play, pause, next and previous commands from tools.py. Registered through Spicetify's extensions configuration and applied successfully.

Validation: confirmed [spotify] Spicetify registered. on startup. Play, pause, next and previous commands all successfully reach Spotify. Previous-track behaviour currently restarts the current track in some circumstances, consistent with Spotify's player behaviour rather than a connection failure.

Existing WebNowPlaying extension left untouched. No changes required to NOVA's Python command interface. Spicetify is now the working Spotify playback backend; the separately planned Web API backend remains future work.

## 2026-12-13: Spotify — playback controls extended and tested

Extended NOVA's existing Spicetify WebSocket integration with six additional Spotify commands: restart current track, repeat current track, repeat playlist/album, disable repeat, enable shuffle and disable shuffle. Updated `llm.py` with dedicated tool definitions and clearer routing instructions, `tools.py` with corresponding Python functions and registry entries, and `novaSpotify.js` with the Spicetify playback implementations.

Also improved previous-track handling: when playback is more than three seconds into a track, NOVA sends two previous-track commands with a short delay to move past Spotify's normal current-track restart behaviour. Near the beginning of a track, it sends one command.

Validation: all seven tested actions worked successfully: restart, repeat track, repeat context, repeat off, shuffle on, shuffle off and previous track. Existing play, pause and next functionality remains in place.

No changes required to `spotify_client.py` or the underlying WebSocket protocol.


## 2026-12-13: Browser tab management — implemented and tested

Added two browser-management tools to NOVA:

- `browser_close_tab`: Closes the currently selected tab in the foreground supported browser.
- `browser_close_all_tabs`: Closes the foreground browser window and reopens the same browser with a fresh blank page (`about:blank`).

Implemented foreground browser detection using Windows API calls to identify the active window's process and retrieve its executable path. This allows NOVA to target the browser currently in use rather than assuming the default browser.

Supported browsers currently include Opera, Chrome, Edge, Firefox, Brave and Vivaldi.

Updated `llm.py` with both tool definitions and routing instructions, and registered both implementations in `tools.py`.

Validation:
- Opera GX: closing the current tab and closing all tabs both worked.
- Google Chrome: closing the current tab and closing all tabs both worked.
- In both browsers, closing all tabs reopened the same browser with a fresh `about:blank` page.

Specific tab selection by website or page title has not yet been implemented.

## 2026-12-13: Decision — universal browser integration

Decision: Use a shared browser extension based on the WebExtensions API to provide NOVA with cross-browser tab management.

Reasoning:
Different browsers have different internal architectures and browser-specific APIs. Rather than building separate browser-management implementations into NOVA, a shared extension will provide a consistent interface.

Proposed architecture:
- NOVA handles voice recognition, intent understanding and command routing.
- A shared WebExtensions-based extension identifies and manages browser tabs.
- Native messaging provides communication between the NOVA desktop application and the extension.

Initial target browsers:
- Google Chrome
- Opera GX
- Mozilla Firefox
- Microsoft Edge

Planned capabilities:
- Retrieve open tab titles and URLs.
- Find tabs using a website name, URL or page title.
- Close a specific matching tab.
- Support clarification when multiple tabs match a request.

Distribution consideration:
The eventual NOVA installer should detect supported browsers and guide users through extension installation and permissions. Users should not need to manually configure ports, edit YAML files or troubleshoot the integration.

This architecture has been agreed upon but has not yet been implemented.

## 2026-12-14: Browser tab management — named-tab selection implemented and tested

Implemented named browser tab management, allowing NOVA to find and close tabs using a website name, domain or page title.

Added `browser_close_named_tab` to `tools.py` and updated `llm.py` with its tool definition and routing instructions.

Implemented a shared browser extension communication flow through `browser_client.py`, supporting tab retrieval, matching and closing across connected browsers.

Selection behaviour:
- If one matching tab is found, NOVA closes it directly.
- If multiple tabs match across browsers, NOVA asks the user which browser to use.
- If multiple tabs match within one browser, NOVA asks the user which tab to close.
- Users can identify tabs using their number, ordinal or a distinctive part of the page title.
- An explicit plural request closes all matching tabs.
- If the user cancels, NOVA should leave the tabs untouched.
- Tab information is refreshed before closing to prevent stale tab IDs from targeting the wrong tab.

Supported browsers currently include:
- Google Chrome
- Opera GX

Validation:
- Closing a uniquely matching GitHub tab worked.
- Matching YouTube tabs across Chrome and Opera GX worked.
- Browser selection correctly targeted the chosen browser.
- Multiple matching tabs in one browser were presented for selection.
- Selecting the second tab using "the second one" worked.
- Spoken cardinal number selection was fixed to handle punctuation, such as "Two."
- The selected tab was closed without affecting the other matching tabs.

Cancellation and explicit plural requests still require final validation.