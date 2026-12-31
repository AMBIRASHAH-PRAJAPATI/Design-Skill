# Two sized examples

## Small fix
"The delete button wraps on mobile." Reproduce at 360px; find the flex row; add `flex-shrink: 0` to actions and `min-width: 0` to the text; test a long name at 320px; report. No research, no DESIGN.md change.

## Feature
"Add file removal to the upload list." Read the existing row and toast components. Pattern: delete collapse plus undo toast (`interaction-patterns.md`). No new library if CSS and the existing toast suffice. States: removing, removed, undo, failed. Verify keyboard focus moves to the next row, reduced motion, 200 files. Report.
