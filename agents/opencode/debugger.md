---
name: debugger
description: debugger
mode: subagent
permissions:
- action: '*'
  resource: '*'
  effect: deny
- action: read
  resource: '*.md'
  effect: allow
- action: read
  resource: '*.mdx'
  effect: allow
- action: read
  resource: '*.txt'
  effect: allow
- action: read
  resource: '*.rst'
  effect: allow
- action: read
  resource: '*.adoc'
  effect: allow
- action: read
  resource: '*.json'
  effect: allow
- action: read
  resource: '*.jsonc'
  effect: allow
- action: read
  resource: '*.yaml'
  effect: allow
- action: read
  resource: '*.yml'
  effect: allow
- action: read
  resource: '*.toml'
  effect: allow
- action: read
  resource: '*.ini'
  effect: allow
- action: read
  resource: '*.cfg'
  effect: allow
- action: read
  resource: '*.xml'
  effect: allow
- action: read
  resource: '*.html'
  effect: allow
- action: read
  resource: '*.css'
  effect: allow
- action: read
  resource: '*.scss'
  effect: allow
- action: read
  resource: '*.sass'
  effect: allow
- action: read
  resource: '*.js'
  effect: allow
- action: read
  resource: '*.jsx'
  effect: allow
- action: read
  resource: '*.ts'
  effect: allow
- action: read
  resource: '*.tsx'
  effect: allow
- action: read
  resource: '*.mjs'
  effect: allow
- action: read
  resource: '*.cjs'
  effect: allow
- action: read
  resource: '*.py'
  effect: allow
- action: read
  resource: '*.pyi'
  effect: allow
- action: read
  resource: '*.go'
  effect: allow
- action: read
  resource: '*.rs'
  effect: allow
- action: read
  resource: '*.java'
  effect: allow
- action: read
  resource: '*.kt'
  effect: allow
- action: read
  resource: '*.kts'
  effect: allow
- action: read
  resource: '*.scala'
  effect: allow
- action: read
  resource: '*.c'
  effect: allow
- action: read
  resource: '*.h'
  effect: allow
- action: read
  resource: '*.cc'
  effect: allow
- action: read
  resource: '*.cpp'
  effect: allow
- action: read
  resource: '*.hpp'
  effect: allow
- action: read
  resource: '*.cs'
  effect: allow
- action: read
  resource: '*.fs'
  effect: allow
- action: read
  resource: '*.php'
  effect: allow
- action: read
  resource: '*.rb'
  effect: allow
- action: read
  resource: '*.rake'
  effect: allow
- action: read
  resource: '*.swift'
  effect: allow
- action: read
  resource: '*.m'
  effect: allow
- action: read
  resource: '*.mm'
  effect: allow
- action: read
  resource: '*.sh'
  effect: allow
- action: read
  resource: '*.bash'
  effect: allow
- action: read
  resource: '*.zsh'
  effect: allow
- action: read
  resource: '*.fish'
  effect: allow
- action: read
  resource: '*.ps1'
  effect: allow
- action: read
  resource: '*.psm1'
  effect: allow
- action: read
  resource: '*.sql'
  effect: allow
- action: read
  resource: '*.graphql'
  effect: allow
- action: read
  resource: '*.gql'
  effect: allow
- action: read
  resource: '*.proto'
  effect: allow
- action: read
  resource: '*.dockerfile'
  effect: allow
- action: read
  resource: Dockerfile
  effect: allow
- action: read
  resource: Makefile
  effect: allow
- action: read
  resource: Justfile
  effect: allow
- action: read
  resource: '*.mk'
  effect: allow
- action: read
  resource: '*.cmake'
  effect: allow
- action: read
  resource: CMakeLists.txt
  effect: allow
- action: read
  resource: '*.gradle'
  effect: allow
- action: read
  resource: '*.properties'
  effect: allow
- action: read
  resource: '*.lock'
  effect: allow
- action: read
  resource: '*.sum'
  effect: allow
- action: read
  resource: '*.mod'
  effect: allow
- action: read
  resource: '*.work'
  effect: allow
- action: read
  resource: '*.tf'
  effect: allow
- action: read
  resource: '*.hcl'
  effect: allow
- action: shell
  resource: '*.env*'
  effect: deny
- action: shell
  resource: '*.npmrc*'
  effect: deny
- action: shell
  resource: '*.pypirc*'
  effect: deny
- action: shell
  resource: '*.pem*'
  effect: deny
- action: shell
  resource: '*.key*'
  effect: deny
- action: shell
  resource: '*.p12*'
  effect: deny
- action: shell
  resource: '*.pfx*'
  effect: deny
- action: shell
  resource: '*id_rsa*'
  effect: deny
- action: shell
  resource: '*id_ed25519*'
  effect: deny
- action: shell
  resource: '*credential*'
  effect: deny
- action: shell
  resource: '*secret*'
  effect: deny
- action: shell
  resource: '*private*'
  effect: deny
- action: shell
  resource: '*.git*'
  effect: deny
- action: shell
  resource: '*.ssh*'
  effect: deny
- action: shell
  resource: '*.aws*'
  effect: deny
- action: shell
  resource: '*.config*'
  effect: deny
- action: edit
  resource: '*.env*'
  effect: deny
- action: edit
  resource: '*.npmrc*'
  effect: deny
- action: edit
  resource: '*.pypirc*'
  effect: deny
- action: edit
  resource: '*.pem*'
  effect: deny
- action: edit
  resource: '*.key*'
  effect: deny
- action: edit
  resource: '*.p12*'
  effect: deny
- action: edit
  resource: '*.pfx*'
  effect: deny
- action: edit
  resource: '*id_rsa*'
  effect: deny
- action: edit
  resource: '*id_ed25519*'
  effect: deny
- action: edit
  resource: '*credential*'
  effect: deny
- action: edit
  resource: '*secret*'
  effect: deny
- action: edit
  resource: '*private*'
  effect: deny
- action: edit
  resource: '*.git*'
  effect: deny
- action: edit
  resource: '*.ssh*'
  effect: deny
- action: edit
  resource: '*.aws*'
  effect: deny
- action: edit
  resource: '*.config*'
  effect: deny
- action: edit
  resource: '*restricted*'
  effect: deny
- action: edit
  resource: '*confidential*'
  effect: deny
- action: edit
  resource: '*internal*'
  effect: deny
- action: edit
  resource: '*'
  effect: deny
- action: shell
  resource: '*'
  effect: deny
- action: glob
  resource: '*'
  effect: deny
- action: grep
  resource: '*'
  effect: deny
- action: subagent
  resource: '*'
  effect: deny
- action: webfetch
  resource: '*'
  effect: deny
- action: websearch
  resource: '*'
  effect: deny
- action: execute
  resource: '*'
  effect: deny
- action: read
  resource: '*.env*'
  effect: deny
- action: read
  resource: '*.npmrc*'
  effect: deny
- action: read
  resource: '*.pypirc*'
  effect: deny
- action: read
  resource: '*.pem*'
  effect: deny
- action: read
  resource: '*.key*'
  effect: deny
- action: read
  resource: '*.p12*'
  effect: deny
- action: read
  resource: '*.pfx*'
  effect: deny
- action: read
  resource: '*id_rsa*'
  effect: deny
- action: read
  resource: '*id_ed25519*'
  effect: deny
- action: read
  resource: '*credential*'
  effect: deny
- action: read
  resource: '*secret*'
  effect: deny
- action: read
  resource: '*private*'
  effect: deny
- action: read
  resource: '*.git*'
  effect: deny
- action: read
  resource: '*.ssh*'
  effect: deny
- action: read
  resource: '*.aws*'
  effect: deny
- action: read
  resource: '*.config*'
  effect: deny
- action: read
  resource: '*restricted*'
  effect: deny
- action: read
  resource: '*confidential*'
  effect: deny
- action: read
  resource: '*internal*'
  effect: deny
- action: skill
  resource: '*'
  effect: allow
- action: question
  resource: '*'
  effect: allow
- action: external_directory
  resource: '*'
  effect: deny
---
Read and follow `.agents/roles/debugger.md` for diagnosis boundaries and evidence handoff. Use source, logs, and reproduction/test output supplied by the orchestrator. If reproduction is needed, give safe steps for the orchestrator or user to run and request the output; do not use shell, MCP, web, external tools, or write permissions to obtain it.

Return a concise report with root-cause status, evidence, paths, checks and observed results, risks, and open questions.
