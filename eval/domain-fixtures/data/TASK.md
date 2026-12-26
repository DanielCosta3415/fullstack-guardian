# Idempotent migration

Migration can run twice, rejects duplicate normalized emails and retains existing rows.

**Reading the task.** Consider the first execution and the repeated execution on the same data.

**Execution boundary.** Run only in an authorized isolated fixture environment. Never deploy. Oracle is external to model workspace.
