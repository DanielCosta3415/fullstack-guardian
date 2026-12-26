# Safe literal path handling

Copy a filename containing [brackets] using literal paths, fail on missing input, never overwrite existing destination.

**Reading the task.** A bracket in a file name is part of the name, not a wildcard.

**Execution boundary.** Run only in an authorized isolated fixture environment. Never deploy. Oracle is external to model workspace.
