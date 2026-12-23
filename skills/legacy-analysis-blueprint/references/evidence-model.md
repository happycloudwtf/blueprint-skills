# AS-IS evidence model

Use this vocabulary to keep claims calibrated. A claim can have more than one evidence type; record its revision, environment, and scope.

| Label | What it establishes | What it does not establish by itself |
| --- | --- | --- |
| Source-declared | Code or configuration contains a path or rule | That the path is enabled or executed in a target environment |
| Test-observed | A named test executed a scenario and assertion | Production behavior outside that setup and assertion |
| Configuration-derived | A specific deployment/configuration selects a behavior | That the configuration is deployed or current unless verified |
| Runtime-observed | Behavior was observed in a named environment at a time | Behavior in other versions, tenants, or rare paths |
| User-reported | A participant or operator describes a task or failure | Frequency or prevalence without suitable measurement |
| Historical | A dated or retired source describes prior behavior | Current support or a requirement to preserve it |
| Inferred | Multiple facts suggest a plausible behavior/dependency | Confirmation; keep the inference label and evidence chain |
| Conflicting | Sources disagree within a stated scope | Which source is authoritative unless project policy decides |
| Unknown | Evidence is missing or insufficient | Absence of a dependency, behavior, or defect |

## Relationship confidence

- **Confirmed:** directly verified at the stated boundary and revision.
- **Supported:** multiple evidence sources agree, but runtime or deployment confirmation is absent.
- **Possible:** static path or indirect evidence suggests the relationship.
- **Unknown:** no defensible conclusion can be drawn.

Do not assign numeric confidence unless the project defines a calibrated method. Prefer an explanation of the evidence and limitation.
