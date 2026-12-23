---
name: ux-research-blueprint
description: Plans and conducts evidence-based research into user needs, tasks, usability, frequency, friction, workarounds, and error causes. Use when product or workflow decisions need direct user evidence, journey comparison, or measurable usability criteria. Do not treat stakeholder opinions, analytics alone, or usability heuristics as proof of user needs; do not make untested design decisions on behalf of users.
license: MIT
---

# UX Research Blueprint

Reduce uncertainty about who users are, what they need to do, how often they do it, where they struggle, and which improvement is worth validating. Separate observed behavior, participant statements, measured patterns, interpretation, and hypotheses.

## Scope and related skills

This skill owns research questions, method selection, participant/task planning, evidence synthesis, journey comparison, recommendations, and evaluation criteria. It does not own final product decisions or UI implementation.

- Use [UI Consistency Blueprint](https://github.com/happycloudwtf/blueprint-skills/blob/main/skills/ui-consistency-blueprint/SKILL.md) to implement and verify the selected interaction patterns; UX Research supplies user evidence and criteria, not component rules.
- Use [Design Direction Blueprint](https://github.com/happycloudwtf/blueprint-skills/blob/main/skills/design-direction-blueprint/SKILL.md) when research findings should become approved visual rules or a maintained `DESIGN.md`.
- Use [Legacy Analysis Blueprint](https://github.com/happycloudwtf/blueprint-skills/blob/main/skills/legacy-analysis-blueprint/SKILL.md) when reconstructing system behavior or dependencies; use UX Research to establish how people actually work with it.
- Use [Accessibility Blueprint](https://github.com/happycloudwtf/blueprint-skills/blob/main/skills/accessibility-blueprint/SKILL.md) when the research question concerns assistive technology, disability access, or conformance evidence.
- Use [Project Specification Blueprint](https://github.com/happycloudwtf/blueprint-skills/blob/main/skills/project-specification-blueprint/SKILL.md) when confirmed user needs must become traceable project requirements.
- Use [Feature Blueprint](https://github.com/happycloudwtf/blueprint-skills/blob/main/skills/feature-blueprint/SKILL.md) to turn approved research-backed outcomes into feature scope and acceptance criteria.

Each companion is optional. Research findings inform decisions but do not grant approval to change a product.

## Workflow

### 1. Frame the decision and uncertainty

1. Identify the product decision, affected user groups, workflow, and consequence of being wrong.
2. Separate known facts, stakeholder assumptions, and questions requiring user evidence.
3. Write neutral research questions about goals, context, task frequency, current process, error recovery, workarounds, and constraints.
4. Define which evidence would change the decision and which measures will indicate improvement.
5. Check existing research, analytics definitions, support reports, journey maps, and system constraints before recruiting or repeating studies.

### 2. Select a method that answers the question

Use contextual observation or interviews to learn goals and real-world constraints; moderated usability tests to observe task performance and breakdowns in a design; surveys for broader prevalence or stated attitudes; analytics/support data for behavior patterns and frequency where events are valid; and comparative studies when alternatives must be evaluated. Combine methods when one cannot answer both “why” and “how common.”

Do not infer prevalence from a small qualitative sample, intent from click counts, or usability from preference alone. Choose participant criteria that cover relevant roles, experience, accessibility needs, environments, and edge cases. Record recruitment limits and likely selection bias.

Read [the fieldwork guide](references/fieldwork-and-analysis.md) when planning a study or analyzing multiple sessions.

### 3. Prepare safe, neutral fieldwork

Create a concise plan with objectives, research questions, method, participant criteria, recruitment, consent/privacy handling, session format, task scenarios, note-taking, and stop conditions. Use realistic, non-leading tasks based on what a participant wants to accomplish, not instructions that reveal the intended interface path. Keep prototype limitations and moderator interventions recorded.

Collect only necessary data. Obtain required consent for recording; restrict access and retention; remove personal details from findings. Do not represent a prototype success as proof that a production system, policy, or integration works.

### 4. Observe behavior and gather evidence

During sessions, observe task completion, sequence, pauses, backtracking, errors, help-seeking, workarounds, and recovery. Capture exact task/context, what happened, participant explanation or quote, moderator intervention, and environment. Ask open follow-up questions after the behavior; avoid leading participants toward the team's preferred answer.

When measuring frequency or error rates, identify the denominator, period, segmentation, event definitions, missing data, and instrumentation limitations. Keep qualitative examples and quantitative estimates distinct.

### 5. Synthesize and compare user journeys

Group evidence by user goal, workflow stage, barrier, consequence, and affected segment. Distinguish:

- **Observation:** directly seen or measured behavior;
- **Statement:** what a participant said or believes;
- **Finding:** a pattern supported by multiple pieces of evidence;
- **Interpretation:** a plausible explanation of a finding;
- **Hypothesis:** an explanation or proposed change not yet validated.

Compare candidate user paths by task outcome, effort, time, error risk, recovery, accessibility, and operational constraints. Cite the evidence for each comparison and make trade-offs explicit. Avoid reducing usability to clicks alone; fewer steps can still increase comprehension or error costs.

### 6. Recommend and define validation

Rank recommendations by user impact, evidence strength, severity/frequency where known, reach, implementation cost, and reversibility. State what is measured versus estimated. Link each recommendation to evidence and label assumptions. Define follow-up validation with target users, task scenarios, success/error measures, baseline, method, and decision threshold. Do not fabricate thresholds; assign them to an owner when unknown.

Use [the research report outline](assets/research-report-template.md) when producing a durable report. Report limitations, contradictory evidence, unrepresented groups, and questions that remain open. Route approved requirements and implementation to the appropriate product skills.

## Error handling

- If participant access is unavailable, report secondary evidence separately and name the user questions still unanswered.
- If participants are not representative of the affected group, limit conclusions to the observed sample and plan targeted follow-up.
- If sessions were moderated inconsistently or tasks were leading, flag validity limits before recommending a design.
- If analytics events do not represent the user task, do not report them as task frequency or success rate.
- If findings conflict, preserve segments and context; do not average away meaningful differences.


## Completion evidence

- Separate observations from hypotheses, tasks/frictions and validation criteria.
- Report the relevant check as PASS only with observed evidence, FAIL when it disproves the expectation, BLOCKED with the missing prerequisite, or N/A with the reason. Unrun checks are not passes; hand off unresolved decisions to the responsible role or companion skill.
