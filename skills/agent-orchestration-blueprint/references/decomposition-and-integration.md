# Decomposition and integration guide

## Good parallel boundaries

- Independent read-only research questions with distinct sources or outputs.
- Changes to separate packages or files behind an already agreed interface.
- An isolated review of a complete diff while implementation has stopped.
- Independent verification tasks that do not mutate shared state.

## Poor parallel boundaries

- Multiple contributors changing the same file or schema concurrently.
- Frontend and backend work whose contract is not yet decided.
- Tasks that need frequent shared decisions or the same incomplete context.
- Broad duplicate reviews with no defined comparison question.
- Work that cannot be integrated or validated until every branch is finished.

## Integration checks

1. Confirm each result matches its assigned deliverable and uses the agreed interface.
2. Check changed-file ownership and inspect combined diffs for collisions, duplicated work, omissions, and unauthorized scope.
3. Verify cross-package contracts, ordering, data assumptions, and shared terminology.
4. Run focused checks for each merged boundary, then the smallest adequate end-to-end or repository-level checks.
5. Report evidence and any results that remain isolated, simulated, or unverified.

## References

- [GitHub Actions workflow syntax](https://docs.github.com/en/actions/reference/workflows-and-actions/workflow-syntax) documents explicit job dependencies and matrix execution; it informed separating parallel work from dependency-ordered integration without requiring a particular agent platform.
- [Agent Skills specification](https://agentskills.io/specification) informed progressive disclosure.
