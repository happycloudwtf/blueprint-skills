# Runtime Lifecycle Blueprint

A platform-neutral method for verifying initialization, asynchronous work, cancellation, reload, reconnect, stale-reference protection, and resource cleanup at runtime.

## Install

```bash
npx skills add happycloudwtf/blueprint-skills --skill runtime-lifecycle-blueprint
```

Or copy this directory to a supported skills location. Keep `SKILL.md`, `README.md`, and `LICENSE` together. It does not require a specific event loop, engine, framework or runtime library.

## Use it

- “Review a web worker shutdown while requests and timers are pending. Define cancellation, readiness, cleanup ownership, and a runtime test for late callbacks.”
- “A game plugin reloads while a delayed player callback is queued. Check generation validity, disconnect/reconnect, duplicate callbacks, and listener cleanup in an isolated server.”
- “A distributed worker restarts after losing its connection. Separate local task lifetime from event-delivery guarantees and verify stale work does not commit.”

Use [Event Architecture](https://github.com/happycloudwtf/blueprint-skills/blob/main/skills/event-architecture-blueprint/SKILL.md) for message-delivery guarantees, [Debugging](https://github.com/happycloudwtf/blueprint-skills/blob/main/skills/debugging-blueprint/SKILL.md) to diagnose a concrete failure, and [Testing & Quality](https://github.com/happycloudwtf/blueprint-skills/blob/main/skills/testing-quality-blueprint/SKILL.md) for overall test strategy.

## Research and adaptations

- [MDN AbortSignal](https://developer.mozilla.org/en-US/docs/Web/API/AbortSignal) informed cancellation concepts; no specific API is required.
- [AWS Well-Architected Reliability Pillar](https://docs.aws.amazon.com/wellarchitected/latest/reliability-pillar/welcome.html) informed runtime failure and recovery verification.
- [Agent Skills specification](https://agentskills.io/specification) informed package structure.

## License

MIT. See [LICENSE](LICENSE).
