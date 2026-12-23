# Entity structure examples

These are illustrations, not mandatory schemas or documentation sections. Adapt them to the family and project.

## Canonical shape

```text
Entity
├── id / stable key
├── type / family discriminator
├── name and description
├── slug or machine identifier
├── category or grouping
├── icon / visual metadata (when applicable)
├── status and lifecycle state
├── capabilities
├── settings / configuration
├── permissions or availability rules
├── version / compatibility metadata
├── createdAt / updatedAt
└── extension data (only through named extension points)
```

## Registry entry

```json
{
  "id": "chat-overlay",
  "type": "obs-widget",
  "name": "Chat Overlay",
  "category": "community",
  "status": "active",
  "capabilities": ["appearance", "salesControl"],
  "configSchema": "schemas/widgets/chat-overlay.json",
  "version": "1.0.0"
}
```

## Product structure document

```markdown
# Product Structure

## Entity Families
- `Widget` — canonical model and lifecycle
- `Category` — grouping metadata and relationships

## Canonical Contracts
Links to types, schemas, migrations, API contracts, and registries.

## Shared Capabilities
| Capability | Supported by | Contract | Persistence | UI/API behavior |

## Invariants
Rules every family member follows.

## Extension Points
Where family-specific variation is allowed.

## Exceptions and Migrations
Intentional deviations, owner, reason, and exit plan.

## Adding a New Entity
The conformance checklist and verification commands.
```
