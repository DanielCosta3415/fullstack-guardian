# HTTP validation contract

Return 422 for blank names; 200 with trimmed name for valid input.

**Reading the task.** Check the HTTP status separately from the normalized response value.

**Execution boundary.** Run only in an authorized isolated fixture environment. Never deploy. Oracle is external to model workspace.
