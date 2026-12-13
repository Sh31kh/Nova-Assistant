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

## Phase 5 — Intent Understanding and Intelligent Application/Service Selection

**Status:** Planned

**Objective:**

Develop NOVA's ability to understand what the user actually wants, rather than relying on simple keyword matching or predefined voice commands. NOVA should interpret natural language, conversational context, user preferences and the current environment to identify the intended goal, appropriate application or service, and relevant capabilities.

The system should handle ambiguity intelligently, recognise when clarification is necessary, distinguish one-off instructions from persistent preferences, and communicate its interpretation before taking action where appropriate. It should also understand its own supported capabilities and avoid pretending that unavailable or unsupported functionality exists.

This phase focuses on understanding and interpreting requests. Detailed action planning, tool selection, task dependencies, execution order and intelligent decision-making will be handled separately in Phase 6.

**Dependencies:**
- Core voice input and transcription functionality.
- Application detection and application-launching capabilities.
- Persistent configuration and preference storage.
- Application permissions and integration availability information.
- Conversational context and task history.

### 5.1 Natural Language and Intent Understanding

- [ ] Replace reliance on simple keyword matching with a more flexible natural-language intent understanding system.
- [ ] Recognise the user's intended goal rather than interpreting commands too literally.
- [ ] Understand different ways of requesting the same action.
- [ ] Identify relevant parameters, including application names, services, targets and requested actions.
- [ ] Distinguish between explicit instructions, implied intentions and assumptions.
- [ ] Use relevant context to interpret requests, including:
  - Current NOVA mode (e.g. Game or Work).
  - Active application and relevant desktop context.
  - Recent conversational history.
  - Saved preferences and routines.
  - Previous instructions within the current task.
- [ ] Avoid using unrelated context or making assumptions that are not relevant to the request.
- [ ] Recognise when the user changes topic and avoid carrying irrelevant context into a new request.

**Expected behaviour:**

NOVA should understand that:
- "Open Google Sheets" means opening Google Sheets rather than performing a Google search.
- "Put something relaxing on Spotify" requires interpreting the requested mood and selecting an appropriate capability.
- "Find me something to watch" may require identifying an appropriate supported service or asking where the user wants to look.

### 5.2 Conversational Context and Clarification

- [ ] Maintain relevant conversational context across follow-up instructions.
- [ ] Understand references such as:
  - "Open that one."
  - "Choose the second option."
  - "Make it cheaper."
  - "Ignore the location this time."
- [ ] Preserve previously established requirements unless the user explicitly changes them.
- [ ] Recognise when a request is ambiguous or missing important information.
- [ ] Ask concise follow-up questions when missing information could materially affect the result or action.
- [ ] Make reasonable assumptions for straightforward, low-consequence requests.
- [ ] When context strongly suggests an interpretation, communicate the intended interpretation and allow the user to correct it.
- [ ] Adapt clarification behaviour to the consequences of getting the interpretation wrong.
- [ ] Distinguish between harmless ambiguity and ambiguity involving potentially destructive or consequential actions.
- [ ] Require the intended target to be established before carrying out potentially destructive actions.

**Expected behaviour:**

NOVA should not ask unnecessary questions when the intended action is obvious. However, it should not guess when multiple plausible interpretations could produce significantly different outcomes.

### 5.3 Intent Confidence and Interpretation Validation

- [ ] Introduce an internal confidence assessment for interpreting requests.
- [ ] Assess confidence in:
  - The user's overall objective.
  - The intended application or service.
  - The requested action.
  - The relevant parameters and target.
- [ ] Use confidence levels to influence whether NOVA proceeds, asks for clarification or explains its interpretation.
- [ ] Avoid allowing high confidence to bypass permissions, security restrictions or required confirmations.
- [ ] Communicate its interpretation when there is meaningful uncertainty.
- [ ] Ensure that uncertainty about an action's target prevents unintended execution.

**Expected behaviour:**

NOVA should be capable of distinguishing between understanding the general objective and understanding the exact action required. Knowing that the user wants to close something does not necessarily mean knowing which window or tab they intend to close.

### 5.4 Speech Recognition and Misinterpretation Handling

- [ ] Improve handling of incorrectly transcribed or misunderstood voice commands.
- [ ] When transcription or interpretation confidence is insufficient, show the user what NOVA heard or understood.
- [ ] Allow the user to repeat or correct the request.
- [ ] Prevent uncertain interpretations from triggering unintended actions.
- [ ] Preserve the corrected instruction within the current conversation where relevant.
- [ ] Distinguish speech recognition errors from errors in NOVA's interpretation of an accurately transcribed request.

**Expected behaviour:**

If NOVA hears "close Chrome" when the user actually said "open Chrome", it should not blindly execute the transcription. It should request clarification when it cannot confidently establish the intended action.

### 5.5 Application and Service Selection

- [ ] Develop intelligent selection of applications and services based on user intent.
- [ ] Resolve natural-language application references to the correct installed application.
- [ ] Distinguish between applications with similar names or overlapping functionality.
- [ ] Use saved application preferences when selecting between suitable alternatives.
- [ ] Consider the current mode, active application and relevant context when selecting an application.
- [ ] When the intended service is uncertain, choose the most likely interpretation where appropriate, explain the intended choice and allow correction before execution.
- [ ] Recognise when an application or capability is not supported or available.
- [ ] Clearly communicate unsupported requests without pretending they have been completed.
- [ ] Where appropriate, explain what part of a request cannot be performed and offer a supported alternative, such as research or providing relevant links.
- [ ] Only advertise capabilities that have been implemented and tested reliably.

**Expected behaviour:**

If the user asks NOVA to open their music and both Spotify and YouTube Music are available, NOVA should use relevant preferences and context to determine the likely choice. If the intended service remains uncertain, it should communicate its interpretation and allow the user to correct it.

If the user requests an unsupported action, NOVA should explain the limitation rather than imply that it can perform it.

### 5.6 Application Preferences and Aliases

- [ ] Support user-defined application aliases.
- [ ] Allow multiple aliases to refer to the same application.
- [ ] Allow aliases to be created during initial setup and modified later through settings or conversation.
- [ ] Suggest useful aliases based on detected applications.
- [ ] Allow users to accept, edit or skip suggested aliases.
- [ ] Detect ambiguous aliases and request clarification when multiple applications match.
- [ ] Keep aliases separate from learned application preferences.
- [ ] Never silently create or modify persistent aliases based on repeated commands.
- [ ] Support application preferences for common categories, including:
  - Web browsers.
  - Music players.
  - Video players.
  - Document editors.
  - Code editors.
  - Other supported application categories.
- [ ] Allow users to override saved application preferences for individual requests without changing their persistent defaults.

**Example aliases:**

| Alias | Application |
|---|---|
| VAL | VALORANT |
| Valve | VALORANT |
| Music | Spotify |
| My browser | Opera GX |
| Code editor | Visual Studio Code |

### 5.7 Application Preference Learning

- [ ] Recognise repeated user choices and corrections involving applications and services.
- [ ] Distinguish one-off requests from sustained changes in user behaviour.
- [ ] Treat individual overrides as temporary unless the user explicitly requests otherwise.
- [ ] Recognise when a previously saved preference may no longer reflect the user's behaviour.
- [ ] Suggest updating a preference when a sufficiently consistent pattern emerges.
- [ ] Ask for explicit approval before saving or replacing a persistent preference.
- [ ] Never silently overwrite preferences configured by the user.
- [ ] Keep application-specific preferences separate from general preferences.
- [ ] Ensure that one-off instructions do not overwrite persistent preferences.

**Expected behaviour:**

If the user normally uses Opera GX but occasionally requests Chrome, NOVA should treat those requests as exceptions. If Chrome becomes the user's frequent choice over time, NOVA may suggest updating the saved preference, but must ask first.

### 5.8 Default Application Awareness

- [ ] Where supported, identify whether a preferred application is currently configured as the Windows default for relevant file types or protocols.
- [ ] Recognise when a user's preferred application differs from the current Windows default.
- [ ] Offer to open the relevant Windows Default Apps settings when changing the default would be useful.
- [ ] Require the user to make and confirm system-level changes themselves.
- [ ] Do not require an application to be the Windows default before NOVA can launch it directly.
- [ ] Apply this behaviour consistently across supported application categories rather than limiting it to web browsers.
- [ ] Avoid assuming that every application category has one universal default setting.

**Expected behaviour:**

If the user consistently prefers Opera GX while Chrome remains their Windows default browser, NOVA may offer to open the relevant Windows settings. The user remains responsible for making the change.

### 5.9 Application Detection and Integration Awareness

- [ ] Integrate with the application detection and permission system established during earlier development phases.
- [ ] Identify installed applications and their basic launch information.
- [ ] Identify supported integrations and capabilities for detected applications.
- [ ] Present available capabilities to the user during setup.
- [ ] Require explicit permission before enabling application access.
- [ ] Distinguish between:
  - **Detected:** The application is installed.
  - **Available:** NOVA has successfully established the relevant integration.
  - **Unavailable:** The application exists, but the integration is not currently working.
  - **Not supported:** NOVA does not currently support the requested capability.
- [ ] Do not treat application detection as permission to access or control it.
- [ ] Keep detection and integration checks within the scope of explicitly authorised setup and supported functionality.
- [ ] Do not independently inspect applications beyond what is required and authorised.
- [ ] If an application or integration stops working, report the issue and explain what is known.
- [ ] Do not independently rediscover applications, inspect their files or attempt alternative integration methods without an explicit user request.
- [ ] Allow the user to request troubleshooting or rediscovery when necessary.

**Example:**

During setup, NOVA may identify Spotify's supported playback controls and Opera GX's supported browser controls. It should present these capabilities and let the user decide whether to grant access.

If Spotify is installed but its integration cannot be established, NOVA should report that it is detected but unavailable. It should not automatically probe alternative integration methods.

### 5.10 Guided First-Run Personalisation

- [ ] Introduce a guided first-run setup wizard that establishes the user's initial preferences.
- [ ] Divide setup into essential configuration and optional personalisation.
- [ ] Include application detection and permission selection.
- [ ] Allow users to select preferred applications for common categories.
- [ ] Suggest useful application aliases and allow users to configure them.
- [ ] Include basic voice and input preferences.
- [ ] Offer optional configuration for modes, notification behaviour, integrations and additional preferences.
- [ ] Allow users to skip optional sections.
- [ ] Explain what each preference controls.
- [ ] Make all setup preferences accessible and editable later through NOVA's settings.
- [ ] Avoid making the setup process unnecessarily lengthy or requiring users to configure every available feature.
- [ ] Treat preferences explicitly configured during setup as authoritative over subsequently inferred preferences.
- [ ] Allow NOVA to recognise changes in behaviour and suggest updating preferences, subject to user approval.

**Expected behaviour:**

The setup wizard should establish a useful starting profile rather than attempting to configure every aspect of NOVA. Users should be able to personalise further over time through normal use.

### 5.11 Contextual Feedback and User Communication

- [ ] Communicate NOVA's interpretation and relevant progress clearly.
- [ ] Adapt feedback to the current mode and the user's configured notification preferences.
- [ ] Support voice feedback, desktop notifications and a task interface.
- [ ] Allow users to configure which communication methods are used.
- [ ] Provide brief progress updates for routine, low-importance events.
- [ ] Provide more detailed explanations and request input when review or approval is required.
- [ ] Clearly explain significant failures, blocked actions and their implications.
- [ ] Avoid interrupting users unnecessarily, particularly during gameplay or conversations.
- [ ] Ensure that feedback and notification importance never grant permission to perform an action.

**Expected behaviour:**

NOVA should adapt its communication to the user's current activity. For example, non-essential voice feedback may be suppressed during Game mode, while important issues remain visible through the configured notification methods.

### 5.12 Separation from Execution Decision-Making

- [ ] Keep intent understanding separate from the execution-planning system developed in Phase 6.
- [ ] Phase 5 should establish:
  - What the user wants to achieve.
  - Which application, service or capability is appropriate.
  - Which preferences and context are relevant.
  - Whether clarification is necessary.
  - Whether the requested capability is supported and available.
- [ ] Pass a structured interpretation of the user's request to Phase 6.
- [ ] Avoid duplicating execution-planning responsibilities within the intent understanding system.
- [ ] Ensure Phase 6 can make execution decisions without having to independently reinterpret the original user request.

**Architectural distinction:**

Phase 5 determines what the user wants and identifies the appropriate capabilities. Phase 6 determines how to achieve the objective, including tool selection, task breakdown, dependencies, execution order, parallel operations and failure handling.

### Completion Criteria

- [ ] NOVA can interpret a range of natural-language requests without relying solely on predefined keywords.
- [ ] NOVA can use relevant conversational context and saved preferences to resolve requests.
- [ ] NOVA can identify ambiguity and ask appropriate clarification questions.
- [ ] NOVA can recognise and safely handle uncertain speech transcriptions and misunderstood instructions.
- [ ] NOVA can distinguish between user intent, assumptions and explicit instructions.
- [ ] NOVA can select appropriate applications and services based on intent, context and preferences.
- [ ] NOVA supports user-defined application aliases and persistent application preferences.
- [ ] NOVA can recognise repeated preference changes and request approval before saving them.
- [ ] NOVA can identify relevant Windows default application settings and offer appropriate guidance.
- [ ] NOVA can distinguish detected applications from available integrations and supported capabilities.
- [ ] NOVA respects application permissions and does not independently inspect or recover integrations beyond authorised functionality.
- [ ] NOVA provides a guided first-run setup experience with optional personalisation.
- [ ] NOVA adapts feedback to the user's current mode and configured notification preferences.
- [ ] NOVA can pass a structured interpretation of user requests to Phase 6 without duplicating its execution-planning responsibilities.
- [ ] All advertised capabilities are implemented and tested sufficiently to be presented as supported functionality.

---

# Phase 6 — Decision-making and prioritisation models

**Status: Not started / design required**

Develop a consistent central decision-making framework for determining how NOVA handles requests, selects actions and evaluates priorities. Establish a separate approach for deciding which features should be developed next.

## 6.1 NOVA runtime decisions

- [ ] Establish a central decision-making framework for evaluating requests and choosing actions.
- [ ] Consider user intent, current mode, available tools, permissions and relevant context.
- [ ] Consider task importance, urgency and risk where relevant.
- [ ] Determine when NOVA should act, ask for clarification or request confirmation.
- [ ] Ensure higher-priority security, safety and permission restrictions cannot be overridden by ordinary user requests.
- [ ] Avoid unnecessary LLM calls when deterministic logic or simpler decision mechanisms are sufficient.
- [ ] Keep decision-making centralised while individual components remain responsible for their technical execution.
- [ ] Ensure decision-making follows the agreed principles and user-configured autonomy settings.

## 6.2 Project prioritisation

- [ ] Establish consistent criteria for deciding which features should be developed.
- [ ] Consider user value, usefulness, technical feasibility, dependencies and development effort.
- [ ] Consider reliability, maintenance costs and long-term architectural implications.
- [ ] Prioritise capabilities that strengthen NOVA's core purpose.
- [ ] Avoid building features simply because they are technically interesting.
- [ ] Allow priorities to be reviewed as the project develops.
- [ ] Allow NOVA to recommend development priorities, but require explicit developer approval before changing the roadmap.

### Completion criteria

NOVA has a documented central decision-making framework for runtime behaviour and a consistent approach to evaluating development priorities. Runtime decisions respect permissions, security boundaries and user-configured autonomy. The developer retains final authority over project priorities and roadmap changes.

---

# Phase 7+ — Future integrations and product development

**Status: Backlog / long-term development**

A flexible backlog for potential future capabilities, integrations and product improvements. Items are not guaranteed features or fixed commitments. Priorities may change as NOVA develops, based on practical use cases, testing results and developer decisions.

## 7.1 Additional integrations

**Status: Backlog / subject to change**

Potential integrations include:

- [ ] Maps and location services.
- [ ] Discord.
- [ ] OBS / Streamlabs.
- [ ] Steam.
- [ ] Additional browser automation, potentially using Playwright.
- [ ] Other applications or services identified through practical use.

Integration priorities should be based on genuine use cases, technical feasibility, security, reliability and maintenance requirements.

The list is not exhaustive. Integrations can be added, removed or replaced as NOVA develops. Spotify is currently implemented; the remaining items are possibilities, not confirmed development commitments.

## 7.2 Setup wizard and onboarding

**Status: Planned**

Develop a user-friendly first-run setup experience so NOVA can be installed and configured by people other than its developer.

- [ ] Detect available hardware and relevant system capabilities.
- [ ] Detect installed applications and browsers.
- [ ] Guide users through installing or selecting a suitable local AI model.
- [ ] Guide browser extension installation where required.
- [ ] Configure application permissions and preferred applications.
- [ ] Validate integrations and identify setup problems.
- [ ] Provide clear setup, troubleshooting and recovery guidance.
- [ ] Avoid requiring users to manually edit configuration files or configure technical settings wherever practical.
- [ ] Separate essential setup from optional personalisation and advanced configuration.

## 7.3 Third-party plugin system

**Status: Parked / not approved**

Do not develop a third-party plugin system at this stage.

Reconsider only after NOVA's core functionality is stable and extensive alpha and beta testing has taken place.

Any future consideration must account for:

- Security and permission boundaries.
- Compatibility and version management.
- Developer requirements and integration standards.
- Enforcement of NOVA's core principles and behavioural rules.
- Quality control and potential risks introduced by external developers.

The developer retains full authority over whether third-party integrations are ever supported.

## 7.4 Provider abstraction

**Status: Parked / revisit later**

Do not introduce generic provider abstractions prematurely.

- [ ] Reassess whether interchangeable AI model, speech or service providers would provide meaningful value.
- [ ] Consider abstraction only when multiple concrete providers or use cases justify it.
- [ ] Avoid unnecessary interfaces and architectural complexity.

## 7.5 Packaging and distribution

**Status: Planned / dependent on core stability**

Prepare NOVA for installation and testing on other Windows machines.

- [ ] Evaluate packaging options, including PyInstaller and Nuitka.
- [ ] Develop a Windows installer.
- [ ] Handle dependencies and local model installation.
- [ ] Keep user configuration and data separate from application files.
- [ ] Consider a reliable update mechanism.
- [ ] Test installation, operation and removal on clean Windows systems.
- [ ] Ensure setup does not depend on the developer's personal machine configuration.

Packaging should follow sufficient core development and testing.

## 7.6 Documentation, licensing and distribution model

**Status: Partially planned / commercial direction undecided**

Maintain the documentation needed to support NOVA's development, testing and eventual distribution.

- [ ] Maintain clear README and installation instructions.
- [ ] Create security and privacy documentation.
- [ ] Document local processing, network access and data handling.
- [ ] Maintain a changelog.
- [ ] Document hardware requirements, supported environments and known limitations.
- [ ] Provide troubleshooting guidance.
- [ ] Revisit licensing, source-code availability and contribution policies once NOVA's longer-term direction is clearer.

NOVA may eventually become part of a commercial or paid service. Do not assume it will be open-source or accept public contributions without a deliberate decision.

Track the licences and distribution requirements of dependencies, models and integrations throughout development.

## Development principles

Refer to `PRINCIPLES.md` as the authoritative source for NOVA's development principles. Do not maintain a separate duplicate list here.

## Progress and prioritisation

- `[x]` Completed and tested.
- `[ ]` Not completed.
- `In progress` — actively being developed.
- `Parked` — deliberately postponed.
- `Blocked` — unable to proceed due to an unresolved dependency or issue.

An initial implementation does not count as complete. Features must be sufficiently tested and verified against their intended requirements.

This backlog is a guide, not a fixed development contract. Priorities can change through deliberate discussion and developer approval.

## Long-term vision

Develop NOVA into a general-purpose, context-aware desktop assistant capable of understanding requests, interacting with applications and services, and automating useful workflows while remaining local-first, secure, resource-conscious and under user control.