# Dependency graph check

Standard-library-only structural check for a small dependency graph exported or assembled from project-owned manifests. It does not contact package registries, install dependencies, compare semantic versions, inspect vulnerabilities, or prove API/ABI/plugin compatibility.

Input format:

```json
{
  "components": [
    {"id": "web-app", "dependencies": [{"id": "http-client", "kind": "required"}]},
    {"id": "http-client", "dependencies": []}
  ]
}
```

Run:

```bash
python -B scripts/check_dependency_graph.py dependency-graph.json
```

Exit 0 / `PASS` means all references exist, IDs are unique, edge kinds are `required` or `optional`, and the graph is acyclic. Exit 1 / `FAIL` lists structural errors. The script reads input only. A cycle may be intentional in a particular host; document and verify its deferred-load semantics rather than treating this generic result as a runtime verdict.
