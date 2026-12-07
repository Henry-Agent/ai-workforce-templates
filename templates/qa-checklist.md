# Layered QA Checklist

No agent approves its own work. Each layer checks something different;
repeating the same check three times is not layered QA.

## 1. Specialist self-check

- [ ] Every acceptance criterion in the brief is addressed
- [ ] Evidence is attached for each claim (source, file, test output)
- [ ] Assumptions are stated, not hidden
- [ ] Nothing outside the stated scope was changed

## 2. Department review

- [ ] The work fits department standards and prior decisions
- [ ] Conflicts with existing documents are flagged, not silently overwritten
- [ ] Terminology matches the shared glossary

## 3. Coordinator review

- [ ] The result answers the founder's original request, not a nearby question
- [ ] Cross-department effects are accounted for
- [ ] Remaining uncertainty is named, with what would resolve it

## Verdict

- **Pass** — evidence supports every acceptance criterion.
- **Pass with notes** — usable, with listed caveats the decision-maker accepts.
- **Fail — rework** — specific criteria unmet; return to the owning layer with reasons.
- **Escalate** — a decision is needed that no agent layer is authorized to make.

## Evidence rules

- A summary is not evidence; link the underlying source.
- "The model said so" is not a source.
- Dates matter: state when data was observed, not only when it was retrieved.
