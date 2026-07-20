# Crescendo Academy Practice Plan Builder - Submission Notes

## Summary

I understood the central problem to be that the Practice Plan Builder treated every small edit as a separate save. This made editing risky: a network failure could persist only some of the changes, instructors received no useful error, and a normal edit could unintentionally affect other students.

I prioritised the following work:

1. Make editing safe by keeping changes in a local draft until the instructor deliberately saves.
2. Ensure the entire plan is saved as one unit, with a clear failure state and a safe retry path.
3. Keep a student's plan private and stop ordinary edits from propagating to other students.
4. Fix the row identity and weekly-total issues that made the builder feel unreliable.

## Decisions I made

The modal now keeps two copies of the plan: the last successfully saved plan and the working draft. Editing fields, adding rows, and deleting rows affect only the draft. `Cancel` closes the modal without saving the draft. The UI shows whether changes are saved or unsaved.

The original API only provided one-item save, add, and delete calls. That contract cannot guarantee all-or-nothing persistence: a request can fail after an earlier change has already been stored. I added a `savePlan(studentId, plan)` operation to the mock API. It either replaces the complete stored plan after the request succeeds or changes nothing if the simulated network failure occurs. In production, this should be implemented as a backend transaction and should use a revision/version to prevent concurrent edits overwriting one another.

On a failed save, the instructor sees an error and keeps the complete draft on screen. They can retry without reconstructing their work. Loading failures also have a visible retry action.

I treated a student's plan and a master template as different concepts. Editing one student's plan must never update another student. Template propagation is a separate, explicit action and is not triggered by personal-plan editing.

For the row bugs, I replaced index-based identity with the stable item ID, used immutable state updates, and derived the weekly total directly from the current draft. The previous implementation mutated React state in place, used array indexes as keys, and maintained a separate total that could become stale. The old debounced autosave also captured stale state; removing autosave and disabling edits during an in-progress save avoids saving an older value than the instructor sees.

## Gaps and assumptions

The supplied app does not contain a first-class master-template model, template items, or a template-management screen. I therefore did not present a student's private plan as though it were a template. That would make the privacy problem worse. I tightened the mock template apply operation so it requires an explicit student selection and filters by `templateId`, but a complete template-management experience needs additional product and backend support.

The client and product notes initially sound contradictory: one says changes must never affect other students, while the other describes applying a template to assigned students. I resolved this by distinguishing personal-plan edits from deliberate template publication. Only the latter can affect multiple students.

## Day 2 change

The personal-plan Save/Cancel design still works because it is separate from template publication. I would add a separate template flow with these steps:

1. Save a master-template revision.
2. Select a subset of assigned students using checkboxes.
3. Request a preview that identifies selected students whose plans have diverged from the template.
4. Warn before overwriting those personalised plans, allowing the instructor to exclude them or explicitly continue.
5. Confirm the selected update in one server-side operation and surface the outcome clearly.

The data model needs a first-class template with a `templateVersion`, plus per-student `templateId` and `lastAppliedTemplateVersion`. Divergence should be stored or calculated on the server by comparing the student's plan with the last applied template revision. I would add an apply-preview endpoint and a confirmed apply endpoint that accepts selected student IDs, the expected template version, and acknowledgement for divergent students.

## Validation

I ran the production build successfully with `npm run build`. I also verified the mock API's atomic save behaviour: a successful complete-plan save persisted all changes, while a simulated failed save left the existing stored plan unchanged.

## Time spent

2hrs

## Optional AI disclosure

CodeX/ChatGPT
