# NOVA — Development Roadmap

> **Purpose:** Maintain a single source of truth for NOVA's long-term development goals, technical priorities, dependencies and progress.
>
> This is a living document. Features should only be marked complete after implementation and testing.

## Product vision

NOVA is intended to be a general-purpose, local-first desktop AI assistant.

It should adapt to the user's environment, understand natural-language requests, interact with applications and services, and automate everyday tasks.

NOVA must not be designed exclusively around gaming. Gaming is one possible environment, alongside work, study and general desktop use.

### Core principles

1. **General-purpose:** Build a flexible assistant, not a gaming-specific product.
2. **Local-first:** Prefer local processing and avoid unnecessary cloud APIs and subscriptions.
3. **Context-aware:** Adapt behaviour according to the user's selected mode.
4. **Intent-driven:** Understand what the user wants to achieve, not just the literal words they use.
5. **Hardware-aware:** Consider CPU, GPU, memory and latency.
6. **Modular:** Keep integrations separate from the core assistant.
7. **User-controlled:** Important actions, automations and configuration changes should have appropriate confirmation.
8. **Expandable:** Design the foundations so new integrations and capabilities can be added without rewriting the core.

---

# Current project position

NOVA currently uses Python, Ollama, Whisper and a modular tool system.

### Completed foundations

- [x] Core voice assistant and speech-to-text pipeline.
- [x] Local LLM integration through Ollama.
- [x] Deterministic handling of supported time and date queries.
- [x] Application opening and closing.
- [x] System tray with idle, listening and disabled states.
- [x] File logging.
- [x] Unit tests for configuration, time tools and application tools.
- [x] Spotify integration through Spicetify and a local WebSocket bridge.
- [x] Spotify playback controls: play, pause, next, previous, restart, repeat and shuffle.
- [x] Basic browser tab management in Opera GX and Chrome.
- [x] GitHub repository and technical decision documentation.

---

# Phase 2 — Universal browser integration

**Status: Planned / next major development priority**

Replace the current keyboard-shortcut-based browser management with a consistent cross-browser extension.

### Objectives

- [ ] Build a shared browser extension using the WebExtensions API.
- [ ] Establish communication between the extension and NOVA through native messaging.
- [ ] Retrieve open browser tabs, titles, URLs and window information.
- [ ] Identify tabs using website names, URLs and page titles.
- [ ] Close specific tabs.
- [ ] Switch to specific tabs.
- [ ] List or summarise open tabs.
- [ ] Handle multiple matching tabs through clarification.
- [ ] Support Chrome, Opera GX, Firefox and Microsoft Edge.
- [ ] Preserve existing browser functionality where appropriate.
- [ ] Test permissions, communication and failure handling.

### Distribution requirements

- Browser detection should eventually be automatic.
- Extension installation should be guided through onboarding.
- Users should not need to manually configure ports, edit YAML files or troubleshoot native messaging.
- Account for browser security restrictions and required user permissions.

### Completion criteria

NOVA can reliably identify and manage individual tabs across supported browsers using the shared extension.

---

# Phase 2.5 — Modes and always-listening

**Status: Parked intentionally**

This phase establishes how NOVA adapts to different environments.

The modes system should be general-purpose and configurable. Game mode is just one example.

## 2.5.1 Input methods and listening behaviour

- [ ] Support switching between push-to-talk and always-listening operation.
- [ ] Push-to-talk should be available as an input method in any mode.
- [ ] Always-listening should use an appropriate wake-word mechanism.
- [ ] Allow each mode to define its default input method.
- [ ] Allow users to change input methods manually.
- [ ] Investigate local wake-word detection.
- [ ] Measure idle CPU and resource consumption on target hardware.
- [ ] Measure false activations and missed detections.
- [ ] Preserve the existing push-to-talk functionality.

**Important:** Measure idle resource consumption before committing to an always-listening architecture.

## 2.5.2 Configurable modes system

- [ ] Create a configurable modes architecture.
- [ ] Give each mode its own settings and behaviour.
- [ ] Define a default input method for each mode.
- [ ] Define tool allowlists and denylists per mode.
- [ ] Allow modes to control application permissions.
- [ ] Allow modes to control notification behaviour.
- [ ] Support switching modes through voice commands and the UI.
- [ ] Make it possible to introduce additional modes without changing the core architecture.

Potential modes:

### Game mode

- Push-to-talk by default.
- Silence ordinary notifications.
- Allow important notifications through, once importance detection is implemented.
- Restrict unnecessary background activity.
- Avoid keyboard-hook conflicts with games.
- Provide access to gaming-related integrations when enabled.

### Work mode

- Always-listening by default.
- Prioritise productivity applications and work-related tools.
- Prevent launching games while the mode is active.
- Restrict tools that are inappropriate for a work environment.
- Allow work-related automations and integrations.

### General mode

- General-purpose assistant behaviour.
- User-configurable listening method.
- Broad application and integration access.
- No unnecessary restrictions associated with gaming or work.

These are initial examples, not hardcoded limitations.

## 2.5.3 Game mode and keyboard hooks

- [ ] Implement appropriate keyboard-hook management.
- [ ] Tear down the keyboard hook when required to avoid game conflicts.
- [ ] Determine how NOVA receives commands while Game mode is active.
- [ ] Test compatibility with games and anti-cheat software.

The keyboard-hook teardown has been identified as a requirement but is not implemented.

## 2.5.4 Notification management

- [ ] Investigate Windows notification controls.
- [ ] Establish whether NOVA can reliably silence notifications.
- [ ] Investigate identifying important notifications.
- [ ] Allow important notifications through while silencing ordinary ones.
- [ ] Define what constitutes an important notification.
- [ ] Allow notification behaviour to be configured per mode.

**Open issue:** Selective notification silencing is unverified. "Important only" needs a reliable definition and implementation.

---

# Phase 3 — External Information Access and Intelligent Research

**Status: Not started**

Develop NOVA's ability to independently research, retrieve, interpret and compare information across supported applications, websites and online services.

The long-term goal is to make NOVA a general-purpose research assistant that can determine where and how to find information based on the user's request, rather than relying on predefined application-specific commands.

**Dependency:** Reliable access to external information sources through suitable APIs, browser extensions, browser automation or dedicated integrations. Each source must be evaluated individually before implementation.

## 3.1 External information access

- [ ] Identify suitable information sources based on the user's request.
- [ ] Retrieve relevant information from supported applications, websites and services.
- [ ] Evaluate official APIs and available access methods for each service.
- [ ] Support browser-based information retrieval where appropriate.
- [ ] Handle unavailable sources, access restrictions and failed requests.
- [ ] Clearly distinguish retrieved information from assumptions or incomplete results.

## 3.2 Intelligent research and source selection

- [ ] Interpret natural-language research requests.
- [ ] Determine which sources are appropriate for a given request.
- [ ] Retrieve information from multiple sources when beneficial.
- [ ] Combine and compare information gathered from different sources.
- [ ] Avoid unnecessary searches and irrelevant information.
- [ ] Explain which sources were used and any limitations encountered.

## 3.3 Comparison, ranking and recommendations

- [ ] Compare retrieved information against the user's requirements.
- [ ] Rank results according to relevant criteria.
- [ ] Support configurable ranking priorities, such as price, distance, condition and specifications.
- [ ] Distinguish between the cheapest option and the most suitable option.
- [ ] Explain recommendations and the reasoning behind rankings.
- [ ] Make sensible assumptions when preferences are missing and communicate them to the user.
- [ ] Ask for clarification when missing information could significantly affect the results.
- [ ] Support temporary search-specific overrides without changing saved preferences.

## 3.4 User preferences and personalisation

- [ ] Store general research preferences.
- [ ] Store application-specific preferences.
- [ ] Allow users to explicitly save, update and remove preferences.
- [ ] Apply saved preferences automatically when relevant.
- [ ] Allow temporary overrides for individual requests.
- [ ] Keep general preferences separate from application-specific preferences.

## 3.5 Research outputs and history

- [ ] Present research results in a clear, structured format.
- [ ] Support ranked lists and comparisons.
- [ ] Include clickable links to original sources.
- [ ] Generate documents containing research summaries, comparisons and recommendations.
- [ ] Evaluate whether previous searches and generated documents should be retained.
- [ ] If implemented, allow users to revisit previous research and shortlisted results.

## 3.6 Initial service implementations

Begin with clearly defined use cases rather than committing to a fixed list of integrations.

Potential examples:

- [ ] YouTube: Retrieve subscribed-channel information and recent uploads.
- [ ] eBay: Search listings and compare price, condition, location and listing type.
- [ ] Product research: Compare products across supported retailers and second-hand marketplaces.
- [ ] Evaluate additional services based on genuine use cases and technical feasibility.

Additional services should only be implemented where they provide meaningful functionality.

## 3.7 Architecture and extensibility

- [ ] Establish a consistent approach for retrieving and processing external information.
- [ ] Keep service-specific functionality modular.
- [ ] Prefer official APIs where they provide the required functionality.
- [ ] Use browser extensions or automation where appropriate and permitted.
- [ ] Evaluate the need for a reusable integration or plugin architecture after multiple services have been implemented.
- [ ] Avoid introducing unnecessary abstractions or dependencies.

### Completion criteria

NOVA can interpret a research request, identify suitable supported sources, retrieve and compare relevant information, rank results against user requirements and present useful recommendations with source links.

The initial implementation must demonstrate at least one complete research workflow. Cross-source research and broader service compatibility can be developed incrementally.

---

# Phase 4 — Scheduler, Automation and Routine Learning

**Status: Not started**

Build a persistent automation system that allows NOVA to create, manage and execute routines based on user instructions, schedules, calendar events and recognised behavioural patterns.

The goal is to make NOVA proactive while ensuring users retain control over what it observes, what it can access and which actions it is authorised to perform. NOVA should be able to recognise recurring behaviour and suggest useful automations, but it must never silently create or modify routines.

**Dependencies:** Reliable application control, persistent configuration storage and the availability of suitable application integrations. Calendar-based functionality will also require access to a supported calendar provider.

## 4.1 Natural-language automation creation
- [ ] Allow users to describe automations in ordinary language.
- [ ] Convert requests into structured automation definitions.
- [ ] Show the proposed automation to the user, including triggers, conditions and actions.
- [ ] Require explicit confirmation before saving an automation.
- [ ] Allow users to edit, disable and delete saved automations.
- [ ] Support one-off changes and exceptions without modifying the saved routine.
- [ ] Allow users to review and manage upcoming automations.

NOVA must never silently save an automation based solely on an interpreted request.

## 4.2 Routine recognition and behavioural learning
- [ ] Monitor application activity, including which applications are opened and closed and when.
- [ ] Use a lightweight background process to collect activity rather than continuously relying on LLM inference.
- [ ] Identify recurring patterns across different days and times.
- [ ] Recognise applications and actions that frequently occur together.
- [ ] Identify potentially useful routines from recognised patterns.
- [ ] Present suggested routines to the user, explaining what NOVA noticed.
- [ ] Allow users to approve, edit or decline suggested routines.
- [ ] Suggest combining routines when recurring activities consistently overlap.
- [ ] Detect repeated deviations from saved routines and suggest reviewing them.
- [ ] Never silently create, combine, modify or disable routines.

Initial behavioural learning should focus on application activity rather than detailed monitoring of activity within individual applications. More advanced contextual learning can be evaluated later.

## 4.3 Trigger and condition system

Support three main trigger types, introduced incrementally:

- [ ] **Time-based triggers:** Run or prompt for routines at specified times and recurring intervals.
- [ ] **Calendar-based triggers:** Use relevant calendar events as triggers when explicitly configured by the user.
- [ ] **Behaviour-based triggers:** Use recognised application activity and recurring patterns to identify when a routine may be relevant.

Additional requirements:
- [ ] Support recurring and one-off schedules.
- [ ] Support conditions that determine whether a routine should run.
- [ ] Allow users to cancel or override an individual occurrence.
- [ ] Ensure one-off exceptions do not automatically change saved routines.
- [ ] Support configurable combinations of triggers and conditions.

## 4.4 Calendar integration and awareness

Provide calendar awareness as a supporting capability rather than building a dedicated academic-calendar subsystem.

- [ ] Evaluate integration with Google Calendar, Outlook/Microsoft 365 and Apple Calendar.
- [ ] Begin with one calendar provider before expanding to others.
- [ ] Evaluate support for accessing multiple calendars simultaneously.
- [ ] Retrieve relevant calendar events and schedules.
- [ ] Allow calendar events to be used as automation triggers when explicitly configured.
- [ ] Support different calendar providers without hardcoding one university's academic dates.
- [ ] Evaluate calendar event creation as a separate, explicitly authorised capability.

Calendar information should be passive context by default. NOVA must not assume that a user has attended or missed an event, and must not automatically send reminders or notifications unless the user has requested them.

## 4.5 Automation execution and user approval
- [ ] Execute actions through explicitly registered and authorised tools.
- [ ] Require confirmation before each routine execution by default.
- [ ] Allow users to cancel or modify an individual occurrence.
- [ ] Evaluate configurable trust and autonomy levels.
- [ ] Support a global trust setting and individual routine overrides.
- [ ] Allow NOVA to recommend changes to trust settings but never apply them independently.
- [ ] Ensure risk restrictions can prevent actions from executing regardless of the selected trust level.
- [ ] Handle missed executions when the computer is unavailable.
- [ ] Ask the user whether a missed routine should still run when NOVA becomes available again.
- [ ] Evaluate configurable catch-up windows as a future option.

A previously approved routine defines the actions NOVA is allowed to perform, but the default execution behaviour should still require confirmation for each occurrence. More autonomous execution can be evaluated through the trust and risk system.

## 4.6 Execution handling and reliability
- [ ] Continue executing independent actions if another action fails.
- [ ] Stop actions that depend on a failed or unavailable action.
- [ ] Report which actions succeeded, failed or were skipped.
- [ ] Explain why an action could not be completed.
- [ ] Avoid automatically retrying failed actions.
- [ ] Prevent unintended duplicate executions.
- [ ] Handle application restarts and missed execution times.
- [ ] Log execution outcomes and relevant error details.
- [ ] Provide a way to inspect upcoming and previous executions.

If an action is unavailable because an application permission has been revoked, NOVA should notify the user, skip that action and continue with independent authorised actions. It must not silently modify the saved routine.

## 4.7 Application permissions and access control
- [ ] Scan for available applications and integrations during first-run setup.
- [ ] Allow users to explicitly grant or deny access to detected applications.
- [ ] Use broad application permissions by default, allowing all supported capabilities when access is granted.
- [ ] Allow users to specify narrower capability-level permissions during setup.
- [ ] Keep application detection separate from permission granting.
- [ ] Ensure NOVA only uses capabilities that the user has enabled.
- [ ] Allow users to change or revoke permissions at any time.
- [ ] Notify users when a permission change affects an existing routine.
- [ ] Prevent routines from using revoked permissions.
- [ ] Continue independent authorised actions when another action is unavailable.

Application permissions determine what NOVA is allowed to access or control. Approving a routine determines when and how those permitted capabilities can be used. These approvals should not unnecessarily duplicate one another.

## 4.8 Configuration security and authentication
- [ ] Provide a way to manage permissions and critical settings directly through NOVA's settings interface.
- [ ] Allow users to request permission and configuration changes conversationally through NOVA.
- [ ] Require authentication when NOVA is asked to make sensitive configuration or permission changes.
- [ ] Use a short 4–5 digit PIN for smaller changes, entered through a popup or spoken when enabled.
- [ ] Use a longer, complex master password for critical changes.
- [ ] Require master-password entry through a secure popup rather than voice input.
- [ ] Distinguish ordinary settings from critical configuration and security changes.
- [ ] Ensure authentication is not required for routine execution after the necessary permissions and authorisations have been established.

Users should be able to manage settings directly through NOVA's interface without an additional NOVA password prompt. Local access should still rely on appropriate operating-system security and user-account controls.

## 4.9 Persistence and scheduling architecture
- [ ] Use SQLite to store automations and routine definitions.
- [ ] Store triggers, conditions, actions and integration dependencies.
- [ ] Store user preferences and relevant trust settings.
- [ ] Store execution history and outcomes.
- [ ] Build a scheduler that evaluates schedules and conditions.
- [ ] Handle missed executions and application restarts.
- [ ] Prevent unintended duplicate executions.
- [ ] Keep behavioural observation separate from automation execution.
- [ ] Keep service-specific functionality modular.
- [ ] Avoid introducing unnecessary abstractions or dependencies.

## 4.10 Future development
- [ ] Evaluate more advanced contextual and lifestyle pattern recognition.
- [ ] Consider recognising recurring activities beyond application usage.
- [ ] Evaluate whether routines could incorporate contextual information such as location, where technically appropriate and explicitly authorised.
- [ ] Revisit the possibility of a mobile NOVA companion application with notifications and additional contextual capabilities.

These are longer-term possibilities, not requirements for the initial desktop implementation.

### Completion criteria

NOVA can create and manage user-approved automations, support time-based triggers, recognise recurring application activity and suggest routines for approval. It can execute authorised actions, handle exceptions and failures safely, and maintain persistent automation data across restarts.

Users must retain control over application permissions, routine approval, execution autonomy and critical configuration changes. The initial implementation should demonstrate a complete desktop automation workflow before expanding into more advanced behavioural learning, calendar providers or mobile functionality.

---

# Phase 5 — Intent understanding and intelligent application/service selection

**Status: Not started / partially overlaps with future core improvements**

NOVA should understand the outcome the user wants and select the appropriate application, website, service or integration.

This is different from simply matching keywords to tools.

## 5.1 Intelligent application launching

- [ ] Improve application identification and resolution.
- [ ] Distinguish installed applications from websites and search queries.
- [ ] Resolve application names to their actual executable, installation or official destination.
- [ ] Support application aliases and alternative names.
- [ ] Detect installed applications automatically where possible.
- [ ] Prefer launching the actual application or service rather than searching Google for it.
- [ ] Provide a sensible fallback when the requested application is unavailable.

Example:

User: "Open Google Sheets."

Expected behaviour:
- Identify Google Sheets as the requested service.
- Open the actual Sheets application or official Sheets website.
- Do not simply search Google for the words "Google Sheets".

This should eventually work for applications and services beyond Google.

## 5.2 Natural-language media discovery

- [ ] Support requests such as "Find me something to watch."
- [ ] Understand whether the user wants recommendations, browsing or immediate playback.
- [ ] Identify suitable services based on available integrations and installed applications.
- [ ] Support services such as YouTube, Netflix and relevant anime streaming platforms where technically possible.
- [ ] Open the appropriate service or application.
- [ ] Allow clarification when the request is too broad.
- [ ] Investigate service APIs, authentication and content restrictions.
- [ ] Avoid claiming content is available on a service without verifying it.

Example:

User: "Find me something to watch."

NOVA should understand that this is a media-discovery request, not automatically a Google search.

Possible outcomes:
- Open YouTube.
- Open Netflix.
- Open a suitable anime streaming service.
- Ask the user what type of content they want.

## 5.3 Intent and action selection

- [ ] Improve intent classification.
- [ ] Distinguish application-launching requests from web searches.
- [ ] Distinguish information requests from actions.
- [ ] Identify when an integration is needed.
- [ ] Handle ambiguous requests through clarification.
- [ ] Avoid unnecessary LLM inference where deterministic routing is sufficient.
- [ ] Ensure mode restrictions are respected when selecting tools.

### Completion criteria

NOVA can interpret broad natural-language requests and choose an appropriate destination or action rather than relying on basic keyword matching.

---

# Phase 6 — Decision-making and prioritisation models

**Status: Not started / design required**

Develop a consistent approach for determining what matters to NOVA, how requests should be handled and how development priorities should be chosen.

## 6.1 NOVA runtime decisions

- [ ] Establish a decision-making framework for choosing actions.
- [ ] Consider user intent, current mode, available tools and permissions.
- [ ] Consider task importance and urgency where relevant.
- [ ] Determine when NOVA should act, ask for clarification or request confirmation.
- [ ] Ensure higher-priority safety and permission restrictions cannot be overridden by ordinary user requests.
- [ ] Avoid unnecessary LLM calls when a simpler decision mechanism is sufficient.

## 6.2 Project prioritisation

- [ ] Establish criteria for deciding which features are important.
- [ ] Consider user value, feasibility, dependencies, reliability and maintenance cost.
- [ ] Avoid building features simply because they are technically interesting.
- [ ] Prioritise capabilities that strengthen NOVA's core purpose.
- [ ] Revisit priorities as the project develops.

### Completion criteria

NOVA has a documented decision framework for runtime behaviour and a consistent approach to prioritising future development.

---

# Phase 7+ — Future integrations and product development

**Status: Backlog / not planned in detail**

## 7.1 Additional integrations

- [ ] Maps integration.
- [ ] Discord integration, if not selected in Phase 3.
- [ ] OBS / Streamlabs integration.
- [ ] Steam integration.
- [ ] Additional browser automation through Playwright.

## 7.2 Setup wizard and onboarding

- [ ] Build a first-run setup wizard.
- [ ] Detect available hardware and system capabilities.
- [ ] Detect installed applications and supported browsers.
- [ ] Guide users through model installation and configuration.
- [ ] Guide users through browser extension installation.
- [ ] Validate integration connections.
- [ ] Provide useful setup and troubleshooting messages.
- [ ] Avoid requiring users to manually edit configuration files.

## 7.3 Third-party plugin system

- [ ] Investigate third-party plugin support.
- [ ] Define plugin installation and discovery.
- [ ] Define plugin permissions and security boundaries.
- [ ] Establish compatibility and versioning.
- [ ] Build only when the internal integration pattern is mature.

## 7.4 Provider abstraction

- [ ] Consider abstraction across LLM providers and services.
- [ ] Avoid generic provider interfaces without a second concrete use case.
- [ ] Introduce abstraction when multiple real providers justify it.

## 7.5 Packaging and distribution

- [ ] Investigate PyInstaller versus Nuitka.
- [ ] Build a Windows installer.
- [ ] Package required runtime dependencies appropriately.
- [ ] Handle model installation and updates.
- [ ] Handle configuration and user data safely.
- [ ] Implement an update mechanism.
- [ ] Test installation and upgrades on clean Windows environments.

## 7.6 Open-source project polish

- [ ] Complete README with installation and usage instructions.
- [ ] Choose an appropriate open-source licence and add LICENSE.
- [ ] Create SECURITY.md.
- [ ] Create CONTRIBUTING.md.
- [ ] Create CHANGELOG.md.
- [ ] Add privacy documentation explaining local processing, network connections and stored data.
- [ ] Document supported hardware and operating systems.
- [ ] Document known limitations and troubleshooting.

---

# Development principles

1. **General-purpose first:** NOVA must not be architected exclusively around gaming.
2. **Local-first:** Prefer local processing and minimise unnecessary external dependencies.
3. **Hardware-aware:** Measure resource consumption before introducing persistent background processes.
4. **Build from real examples:** Implement real integrations before generalising their architecture.
5. **Modular architecture:** Separate core assistant functionality from integrations.
6. **Context-aware behaviour:** Modes should control input methods, tools and application permissions.
7. **Security by design:** Protect authentication, permissions, automation execution and third-party extensions.
8. **Test before expanding:** Validate each feature before building on top of it.
9. **Document decisions:** Record architectural reasoning in DECISIONS.md.
10. **Avoid unnecessary refactoring:** Preserve working functionality unless a demonstrated problem justifies changing it.
11. **User-friendly distribution:** NOVA should eventually be usable without manually editing Python files, YAML configuration or ports.
12. **Maintain the roadmap:** Update progress, dependencies and priorities as development continues.

---

# Progress tracking rules

- `[x]` Completed and tested.
- `[ ]` Not completed.
- **In progress** — actively being developed.
- **Parked** — intentionally deferred.
- **Blocked** — waiting on a dependency.

Features must not be marked complete simply because an initial implementation exists. Testing and validation are required.

The roadmap is a guide, not a requirement to implement every feature. Priorities can change, but changes should be deliberate and documented.

**Current next priority:** Phase 2 — Universal browser integration.

**Long-term objective:** A general-purpose, context-aware desktop assistant that can understand requests, interact with applications and services, and automate workflows across different environments.