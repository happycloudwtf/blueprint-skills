# Layout and project map examples

Adapt these illustrations to the project; do not create empty folders or copy examples as requirements.

## Project layout

```text
project/
├── PROJECT.md                 # project map: where things live and how they connect
├── README.md
├── docs/                      # decisions, requirements, operations, API guides
├── apps/                      # deployable applications (when there is more than one)
│   ├── web/                   # UI, routes/pages, components, client state
│   └── api/                   # transport, use cases, domain, adapters
├── packages/                  # intentionally reusable libraries/contracts
│   └── contracts/
├── src/                       # use instead of apps/ for a single application
├── tests/                     # integration/e2e; unit tests may be colocated
├── assets/                    # images, icons, fonts, media
├── scripts/                   # developer/automation scripts, grouped by purpose
├── config/                    # non-secret configuration and schemas
└── infrastructure/            # deployment, containers, IaC, observability
```

## Project map

```markdown
# Project Map

## Purpose
What the system does and its deployable units.

## Structure
- `src/` — application source; entrypoint: `src/...`
- `apps/web/` — frontend; communicates with API through `packages/contracts/`
- `apps/api/` — backend and external adapters
- `packages/` — reusable code with dependency rules
- `tests/` — integration and end-to-end tests
- `docs/` — decisions and operational documentation
- `assets/` — tracked static resources

## Dependency Rules
- UI depends on contracts, never backend internals.
- Domain does not depend on transport or infrastructure.
- Shared packages stay framework-light.

## Change Guide
Where to add a feature, endpoint, component, test, migration, asset, and configuration.

## Commands
Install, develop, test, lint, build, and deploy commands.

## Decisions
Short links or references to important architecture decisions.
```
