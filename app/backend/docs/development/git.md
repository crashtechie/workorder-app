# Git Guide

This project uses git for source control, branch-based work, and code review.

## Core Workflow

1. Start from a clean working tree.
2. Create a feature branch for the change.
3. Make focused commits with clear messages.
4. Push the branch and open a pull request.
5. Rebase or update the branch if review feedback requires it.

## Common Commands

```bash
git status
git branch
git checkout -b feature/my-change
git add .
git commit -m "Describe the change"
git push -u origin feature/my-change
git pull --rebase
git log --oneline --decorate -n 10
```

## Practical Rules

- Keep commits small and related to a single concern.
- Do not commit generated files unless the change explicitly requires them.
- Review `git status` before every commit.
- Prefer `git pull --rebase` when syncing a local feature branch with the remote branch.
- If a commit needs to be amended before review, do it locally and force-push only when appropriate for the branch policy.

## Before Opening A PR

- Confirm the branch contains only the intended changes.
- Run the relevant tests and checks from the workflow guide.
- Verify the diff does not include accidental local edits or debug output.