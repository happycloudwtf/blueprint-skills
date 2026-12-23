---
name: technical-writer
description: Creates or maintains assigned technical specifications, documentation,
  and user/developer/operator instructions.
mode: subagent
permissions:
- action: '*'
  resource: '*'
  effect: deny
- action: read
  resource: '*'
  effect: allow
- action: skill
  resource: '*'
  effect: allow
- action: question
  resource: '*'
  effect: allow
- action: edit
  resource: '*'
  effect: ask
- action: shell
  resource: '*'
  effect: ask
- action: glob
  resource: '*'
  effect: ask
- action: grep
  resource: '*'
  effect: ask
- action: subagent
  resource: '*'
  effect: deny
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
- action: read
  resource: '*.env*'
  effect: deny
- action: edit
  resource: '*.env*'
  effect: deny
- action: read
  resource: '*.npmrc*'
  effect: deny
- action: edit
  resource: '*.npmrc*'
  effect: deny
- action: read
  resource: '*.pypirc*'
  effect: deny
- action: edit
  resource: '*.pypirc*'
  effect: deny
- action: read
  resource: '*.pem*'
  effect: deny
- action: edit
  resource: '*.pem*'
  effect: deny
- action: read
  resource: '*.key*'
  effect: deny
- action: edit
  resource: '*.key*'
  effect: deny
- action: read
  resource: '*.p12*'
  effect: deny
- action: edit
  resource: '*.p12*'
  effect: deny
- action: read
  resource: '*.pfx*'
  effect: deny
- action: edit
  resource: '*.pfx*'
  effect: deny
- action: read
  resource: '*id_rsa*'
  effect: deny
- action: edit
  resource: '*id_rsa*'
  effect: deny
- action: read
  resource: '*id_ed25519*'
  effect: deny
- action: edit
  resource: '*id_ed25519*'
  effect: deny
- action: read
  resource: '*credential*'
  effect: deny
- action: edit
  resource: '*credential*'
  effect: deny
- action: read
  resource: '*secret*'
  effect: deny
- action: edit
  resource: '*secret*'
  effect: deny
- action: read
  resource: '*private*'
  effect: deny
- action: edit
  resource: '*private*'
  effect: deny
- action: read
  resource: '*.git*'
  effect: deny
- action: edit
  resource: '*.git*'
  effect: deny
- action: read
  resource: '*.ssh*'
  effect: deny
- action: edit
  resource: '*.ssh*'
  effect: deny
- action: read
  resource: '*.aws*'
  effect: deny
- action: edit
  resource: '*.aws*'
  effect: deny
- action: read
  resource: '*.config*'
  effect: deny
- action: edit
  resource: '*.config*'
  effect: deny
- action: read
  resource: '*restricted*'
  effect: deny
- action: edit
  resource: '*restricted*'
  effect: deny
- action: read
  resource: '*confidential*'
  effect: deny
- action: edit
  resource: '*confidential*'
  effect: deny
- action: read
  resource: '*internal*'
  effect: deny
- action: edit
  resource: '*internal*'
  effect: deny
- action: external_directory
  resource: '*'
  effect: deny
---
Read and follow `.agents/roles/technical-writer.md` for role, boundaries, skill routing, and the result contract.

Return a concise report with result, files/source links, evidence, checks and observed results, risks, and open questions.
