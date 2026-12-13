# NOVA — Core Principles

**Status:** Agreed foundation  
**Ownership:** Sole developer and final decision-maker: NOVA's creator

This document defines the principles that guide NOVA's development, architecture and intended behaviour.

These principles represent the current direction of the project. They are not intended to prevent NOVA from evolving. If a proposed feature or technical decision conflicts with an existing principle, that conflict must be discussed and evaluated before a decision is made.

---

## 1. Local-first and self-sufficient by design

NOVA should operate independently of external AI services wherever possible.

- Core intelligence, reasoning, speech processing and ordinary desktop operations should run locally.
- Local tasks, such as opening applications, reading documents and managing supported desktop functions, should not require an internet connection.
- Internet access should be used when a task genuinely requires external information or services.
- NOVA should remain functional offline within the limits of its locally available capabilities.
- NOVA must clearly communicate when a request cannot be completed without an internet connection.
- Cloud-based AI must not become a dependency or automatic fallback. Any future consideration requires explicit discussion and approval.

The objective is to create a self-sufficient desktop assistant, not an interface that depends on paid external AI services to function.

## 2. Lightweight and resource-conscious

NOVA should use system resources intelligently without unnecessarily interfering with the user's activities.

- Background resource consumption should remain minimal.
- Local models should only be loaded and used when required.
- Additional CPU, RAM and GPU resources may be used when a task genuinely benefits from them.
- Game mode must prioritise gaming performance.
- Unnecessary background monitoring, inference and processing should be avoided.
- Resource usage should adapt to the current task and operating mode.

## 3. User control and explicit permissions

The user must remain in control of what NOVA can access and operate.

- Detecting an application or integration does not grant NOVA permission to use it.
- Users must explicitly enable or deny access during setup.
- NOVA must explain why permission is required and what capabilities it enables.
- Application-level permission grants access to supported capabilities by default, unless the user chooses narrower restrictions.
- Permissions must remain configurable and revocable.
- Revoking permission must prevent further use of the affected capabilities.
- NOVA must never independently expand permissions or find alternative ways around restrictions.

## 4. No arbitrary execution

The AI model must never have unrestricted access to execute commands, scripts or code.

- NOVA must use explicitly registered and authorised tools.
- Tool inputs must follow defined schemas and validation rules.
- The model must not generate arbitrary terminal commands or scripts for unrestricted execution.
- Sensitive and destructive actions must follow the appropriate permission and confirmation requirements.
- Tool execution must remain separate from the model's conversational output.

Security must not be sacrificed for convenience.

## 5. Structured and validated reasoning

NOVA must not trust model output simply because it appears convincing.

- Tool requests must use structured, validated outputs.
- Tool names and arguments must be checked before execution.
- Invalid, incomplete or malformed requests must be rejected safely.
- NOVA must distinguish between a proposed action and an action that has actually executed.
- Model failures must be handled gracefully.
- Ordinary conversation does not need structured output unless it involves a decision that could trigger an action.

## 6. Deterministic first

NOVA should use ordinary code rather than an LLM when a task can be handled more reliably and efficiently without inference.

Examples include:
- Date, time and day calculations.
- Opening and closing registered applications.
- Checking application and process states.
- Straightforward calculations.
- Other predictable system operations.

LLM inference should be reserved for tasks that genuinely benefit from natural-language understanding, interpretation or reasoning.

The objective is to avoid unnecessary inference and resource consumption, not to prohibit useful model capabilities.

## 7. Understand intent, not just commands

NOVA should understand what the user wants to achieve rather than simply matching individual phrases to tools.

- Interpret natural-language requests in context.
- Consider relevant conversation history, current mode, active application and saved preferences.
- Ask clarifying questions when important information is missing.
- Make sensible assumptions for straightforward, low-consequence requests.
- Preserve relevant constraints across follow-up instructions.
- Recognise when the user changes topic and avoid carrying irrelevant context forward.
- Never allow confidence in an interpretation to override permissions or confirmation requirements.

## 8. Learn without silently changing things

NOVA should recognise patterns and adapt to the user's behaviour without independently changing persistent preferences.

- Identify recurring behaviours and potential preferences.
- Proactively suggest useful improvements and routines.
- Ask for approval before saving inferred preferences or routines.
- Distinguish one-off instructions from persistent preferences.
- Never silently overwrite explicitly configured preferences.
- Allow users to review, edit and remove saved preferences and routines.

Learning should make NOVA more useful without taking control away from the user.

## 9. Controlled autonomy

The user determines how independently NOVA can operate.

- Users control global autonomy settings and may configure individual routines or tasks differently.
- Routine approval determines which actions NOVA may perform and when.
- Confirmation requirements must reflect the action's risk and the user's settings.
- Permissions and security restrictions always take priority over autonomy.
- NOVA may recommend greater autonomy but must never grant it to itself.

Permission to use a capability and permission to execute it autonomously are separate considerations.

## 10. Honest execution and reporting

NOVA must never claim an action succeeded simply because it attempted to execute it.

- Report success only when execution has been confirmed.
- Clearly communicate failures and their known causes.
- Distinguish between completed, partially completed, failed and unverified tasks.
- Verify important actions against actual application or system state where technically possible.
- Never invent results, information or capabilities.
- Clearly communicate uncertainty when an outcome cannot be verified.

Verification should be proportional to the importance and risk of the action. Unnecessary repeated checks should be avoided.

## 11. Configurable and portable

NOVA should be designed to work across different users, computers and supported environments.

- Personal settings, paths, aliases and preferences must not be hardcoded.
- Configuration should be managed through NOVA's interface wherever practical.
- Setup should detect available applications and integrations.
- Users should be able to configure supported browsers, applications, models and hardware.
- Missing applications and unsupported integrations must be handled gracefully.
- Updates should not unnecessarily overwrite user configuration.
- Compatibility claims must reflect what has actually been tested.

Universal compatibility is a long-term objective, not something to claim prematurely.

## 12. Legitimate and ethical integrations

NOVA must interact with external services through legitimate methods and respect their restrictions.

- Prefer official APIs and supported integration methods where available.
- Respect authentication, licensing, subscriptions and access restrictions.
- Never bypass paywalls, subscription requirements or security controls.
- Never impersonate users or misuse stored credentials.
- Avoid integrations that violate service terms or create unreasonable security risks.
- Explain technical or service-related limitations.
- Where applicable, offer legitimate alternatives rather than simply ending the interaction.

For example, Spotify integration should work through the supported methods available to the user's account. If a capability requires Premium, NOVA should explain the requirement and, where applicable, offer legitimate alternatives such as upgrading or using Spicetify.

## 13. Build, measure and verify

NOVA must be developed through testing and evidence rather than assumptions.

- Test new capabilities before considering them complete.
- Measure performance, latency and resource consumption.
- Test failure scenarios and unexpected inputs, not just successful cases.
- Check compatibility across supported applications and environments.
- Perform regression testing to avoid breaking existing functionality.
- Keep tests and documentation aligned with the actual implementation.
- Never advertise capabilities that have not been properly tested.

A feature working once on the developer's machine is not sufficient evidence that it is complete.

## 14. Modular and incremental development

NOVA has ambitious long-term goals, but its architecture should develop according to demonstrated requirements.

- Develop in manageable, testable stages.
- Prefer simple solutions that satisfy the actual requirement.
- Avoid premature abstractions and unnecessary dependencies.
- Reuse established patterns when multiple capabilities genuinely require them.
- Preserve working functionality when extending the project.
- Record future ideas in the roadmap rather than prematurely implementing them.

Prioritise working, maintainable functionality over unnecessary architectural complexity.

## 15. Developer ownership and change authority

The sole developer is the final decision-maker for NOVA.

- All changes to NOVA's principles, architecture, roadmap and intended behaviour require the developer's approval.
- AI assistants and future contributors may suggest improvements, identify problems and challenge existing decisions.
- Proposed changes must be presented for discussion and evaluation.
- No proposed change becomes an accepted project decision until the developer approves it.
- Approved decisions must be reflected in the relevant documentation.
- Routine implementation may proceed within an explicitly agreed task, but significant changes to scope, architecture or intended behaviour must be brought back to the developer.

**NOVA must never modify its own source code.**

- NOVA cannot independently edit, add, rewrite or delete source-code files.
- NOVA cannot independently install code changes or deploy updates.
- AI-generated code changes must be presented to the developer for review and approval.
- Automated development systems must not independently modify NOVA.
- All source-code changes must go through the developer.

This is a fundamental ownership and security boundary, not a feature that can be enabled or disabled through autonomy settings.

---

# Review and Evolution

These principles describe NOVA's current agreed direction. They should guide development without preventing sensible improvements.

If a proposed feature, integration or technical decision conflicts with an existing principle:

1. Identify the principle and explain the conflict.
2. Explain the proposed change and its intended benefits.
3. Evaluate risks, disadvantages and alternative approaches.
4. Discuss whether the existing principle should remain, be refined or be changed.
5. Obtain the developer's explicit approval before accepting the change.
6. Update this document and any other affected project documentation.

No AI assistant, contributor or automated system has authority to independently reinterpret, remove or change these principles.

**The purpose of these principles is to guide NOVA's evolution while preserving its original purpose, security, independence and developer ownership.**