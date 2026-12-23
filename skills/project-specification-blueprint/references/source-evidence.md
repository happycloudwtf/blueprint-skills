# Source and evidence handling

Use this reference when the project has many documents, overlapping indexes, versioned material, or conflicting claims. It adapts requirements-engineering concepts into a lightweight, evidence-first synthesis; it is not a substitute for a regulated process or the full ISO/IEC/IEEE 29148 standard.

## Source inventory

Start with entry points and provenance before reading every page:

1. Inspect repository instructions, documentation indexes, project maps, ADR indexes, roadmap, release notes, and document metadata.
2. Enumerate candidate files and group by capability, actor, lifecycle, system boundary, and source type.
3. Record path, title, document owner, version/date, explicit status, and links to superseding material when available.
4. Search focused terms and follow links around in-scope requirements. Read nearby context so a sentence is not detached from exceptions or status.
5. Sample each relevant topic's current canonical record and known history. Expand to additional documents where references, contradictions, or gaps require it.
6. Compare documented claims with source code, tests, API schemas, database migrations, or runtime evidence only when those materials are provided and safe to inspect.

For large sets, record coverage by topic and batch. Keep an explicit unreviewed list. Search hits, summaries, embeddings, and generated indexes are navigation aids; confirm cited claims in the original source.

## Evidence record

Use one source identifier per source and cite precise locations. Prefer repository-relative paths plus headings, anchors, requirement IDs, page numbers, or line ranges. For unstable web material, include the URL and access date. Quote only enough to disambiguate the claim; link to the source for full context.

| Attribute | Record |
| --- | --- |
| Source ID | Stable identifier such as `SRC-014` |
| Location | Relative path or URL, plus heading/page/anchor/ID |
| Provenance | Authoring team/role or unknown |
| Version and date | As stated by the source; do not infer missing dates |
| Declared status | Draft, approved, superseded, historical, or unstated |
| Claim supported | Short paraphrase; distinguish fact from interpretation |
| Verification | Document only, implementation/test verified, or not checked |
| Limitations | Missing pages, stale link, uncertain ownership, or partial search |

## Authority and conflicts

Apply only an authority policy the project has established. A signed/approved decision record may supersede a proposal; an explicit current contract may govern an interface; implementation may verify what code does without proving that behavior is desired. A modified timestamp, search ranking, repetition across copied documents, or a link from an index does not by itself establish authority.

When claims disagree:

- preserve each material claim and its source;
- classify whether the disagreement concerns current behavior, target requirements, policy, or document status;
- identify the impact of choosing each interpretation;
- ask the accountable decision-maker to resolve it;
- record the decision and confirmation evidence before changing the requirement status.

Do not erase a minority or historical claim when it explains migration risk, compatibility, audit history, or a still-supported user path. Link it as context rather than repeat it as a current requirement.

## Traceability and review

Maintain a bidirectional path for important requirements:

`source or confirmed decision → requirement ID → acceptance criterion → affected boundary/contract → verification evidence`

Check that every in-scope source need maps to a requirement, an explicit non-goal, or an open decision. Check that every requirement has a source/decision or is visibly marked as an inference. Check that each acceptance criterion verifies its requirement rather than merely restating it. Keep status labels consistent across the specification and project records.

## References

- [ISO/IEC/IEEE 29148:2018](https://standards.ieee.org/standard/29148-2018.html) informed the lifecycle-oriented treatment of requirements engineering and management. The full standard is not reproduced here.
- [arc42: Introduction and Goals](https://docs.arc42.org/section-1/), [Architecture Constraints](https://docs.arc42.org/section-2/), and [Context and Scope](https://docs.arc42.org/section-3/) informed optional prompts for stakeholders, quality goals, constraints, boundaries, and interfaces.
- [GitHub Spec Kit](https://github.com/github/spec-kit) informed keeping the specification stage distinct from later technical planning and task breakdown.
