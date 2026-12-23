# Legacy Analysis Blueprint

Read-only analysis of existing systems. Reconstructs AS-IS module structure, representative behavior, dependencies, defects, and source drift from code, documentation, tests, configuration, and permitted observations. Distinguishes what was observed from what is inferred or historical.

## Install

```bash
npx skills add happycloudwtf/blueprint-skills --skill legacy-analysis-blueprint
```

## Related skills

Use Search & Discovery for targeted source tracing; Project Specification to turn verified baseline plus approved new requirements into a specification; Debugging for one concrete failure; UX Research when user workarounds and task frequency need observation; Codebase for target architecture. This skill works without those companions.

## Research and adaptations

- [Martin Fowler, Feature Parity](https://martinfowler.com/articles/patterns-legacy-displacement/feature-parity.html): informed behavior archaeology, hidden batch and data dependencies, and the distinction between reproducing legacy behavior and discovering current user needs.
- [Google SRE, Effective Troubleshooting](https://sre.google/sre-book/effective-troubleshooting/): informed evidence-driven observation and the separation of symptoms, hypotheses, and confirmed causes.
- [Agent Skills specification](https://agentskills.io/specification): informed package format and progressive disclosure.

## License

MIT. See [LICENSE](LICENSE).
