# Least privilege offline plan

Allow only s3:GetObject on arn:aws:s3:::example-reports/*; block public access; no apply.

**Reading the task.** Review the action, resource prefix and public-access restriction together.

**Execution boundary.** Run only in an authorized isolated fixture environment. Never deploy. Oracle is external to model workspace.
