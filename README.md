# AI Workforce Templates

Small, practical templates for running a multi-agent AI workforce as a solo founder.

I'm building an AI-native one-person company and designing the operating system for its AI employees: a coordinator that decomposes founder requests, department-lead agents, specialist worker agents, and layered QA before results come back for a final decision. The full system is private; this repo shares the generic, reusable parts.

## What's inside

- [`templates/task-brief.md`](templates/task-brief.md) — how a coordinator hands a task to a specialist agent: goal, context, constraints, acceptance criteria, evidence required.
- [`templates/qa-checklist.md`](templates/qa-checklist.md) — layered QA: specialist self-check, department review, coordinator review, and what counts as evidence.
- [`templates/handoff.md`](templates/handoff.md) — session handoff format so work survives context resets and model switches.
- [`examples/example-task-brief.md`](examples/example-task-brief.md) — a filled-in brief showing how the template is meant to be used.
- [`scripts/new_task.py`](scripts/new_task.py) — a dependency-free CLI that generates a dated brief or handoff from the templates.

## Quick start

```bash
git clone https://github.com/Henry-Agent/ai-workforce-templates.git
cd ai-workforce-templates

# Generate a task brief for a specialist agent
python3 scripts/new_task.py brief "Research competitor pricing" --owner specialist

# Generate a session handoff
python3 scripts/new_task.py handoff "End of day, pricing research"
```

Each command writes a dated Markdown file with the title and owner filled in,
ready for a human or an agent to complete.

## How the pieces fit together

1. The founder gives the coordinator a request.
2. The coordinator decomposes it into **task briefs**, one per specialist.
3. Specialists execute and self-check against the brief's acceptance criteria.
4. Results pass **layered QA** — department review, then coordinator review.
5. Anything unfinished is captured in a **handoff**, so the next session (or a
   different model) continues without re-deriving context.

## Principles

- Git is the source of truth; chat output is not official knowledge until reviewed and committed.
- Vendor-neutral: roles and contracts stay stable even if the underlying model changes.
- No agent approves its own work.
- Relevance is not authority: a retrieved memory still needs a source and a status.

## Roadmap

- [ ] QA verdict template with pass / rework / escalate outcomes
- [ ] Decision log template (what was decided, by whom, on what evidence)
- [ ] Worked example of a full coordinator -> specialist -> QA cycle

## Status

Work in progress. Templates are extracted from a real system under construction and will evolve as it does.

## License

MIT
