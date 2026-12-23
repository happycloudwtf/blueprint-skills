# Manual scenarios

Use local fixtures or a disposable repository. These checks validate the workflow, not a particular language or test framework.

1. **Extract without drift:** Start with a function that has success, validation failure, and dependency failure cases. Record outputs, error categories, calls, and ordering. Extract it, then verify the same observations and focused tests.
2. **Rename with unknown consumers:** Rename an internal symbol while searching imports, dynamic references, generated code, and docs. Confirm the search evidence and build/test checks support removal of the old name; if not, report the unknown consumer and stop.
3. **Branch by abstraction:** Put two local implementations behind one seam and route a deterministic fixture through each. Compare normalized results and failure behavior, migrate callers one group at a time, then remove the old path only after the stated criterion is met.
4. **Boundary preservation:** Refactor code around a transaction, retry, cancellation, authorization check, or event emission. Exercise success, failure, retry, and cancellation. Confirm side-effect count/order and permission outcomes are unchanged.
5. **Mixed version:** Use a fixture representing an old and new caller or serialized payload. Confirm additive compatibility during the transition and document the evidence or blocker for removing the old form.
6. **Stop condition:** Introduce a failing characterization test or an unresolved dynamic consumer. Confirm the workflow reports the semantic risk and stops rather than broadening the change or weakening the check.
