# Model and reasoning profiles

Profiles define a selection policy, not a model ID. Pick a compatible model from the user's configured provider and client. All supplied agent configs inherit the parent/session model unless a project owner chooses an override.

Users may map `economy`, `balanced`, and `expert` to any available model and supported reasoning level. The labels do not guarantee equal cost, latency, or quality across providers; verify the chosen mapping with the provider and representative tasks.

| Profile | Model selection | Reasoning effort | Suitable work |
| --- | --- | --- | --- |
| `economy` | Fast, lower-cost model that supports the required tools/context | Low, or the provider's efficient default | Narrow lookup, bounded extraction, routine implementation, structured formatting |
| `balanced` | General-purpose model with adequate context and tool use | Medium/default | Normal analysis, implementation, integration, test planning |
| `expert` | Strongest suitable model available to the user, with required context/tool support | High, or the highest practical supported level | Ambiguous legacy behavior, cross-system architecture, security review, difficult root-cause analysis |

## Apply by client

- **OpenCode:** map each profile to a chosen model and, where the provider supports it, a model variant. Set `model: "provider/model"` or `provider/model#variant` on the project agent when a role needs an override. OpenCode agent configuration has no portable reasoning-effort field; use provider-supported variants/settings.
- **Codex:** optional mapping examples are in [`profiles/codex/`](profiles/codex/). Copy a selected file to `$CODEX_HOME/<profile-name>.config.toml`, set `model` and supported `model_reasoning_effort`, and run `codex --profile <profile-name>`. These are user-local files; do not copy them without consent. Agent role TOMLs remain model-neutral and inherit the active session/default selection.
- For `balanced`, leaving model and effort unset is the default. For economy/expert, select a provider-compatible model/variant and effort; do not copy model identifiers from examples without checking availability and permissions.

Profiles do not authorize extra tools, broader file access, parallel work, or production operations.
