# Contributing

## Issues

Every issue has a **type**, every open issue exactly one **progress** value, optionally a **priority**, and any number of tags. This repo belongs to a personal account, so all four are labels.

| Field | Labels |
|---|---|
| Type (exactly one) | `type: bug`, `type: feature`, `type: task` |
| Progress (one per open issue) | `progress: needs triage`, `progress: accepted`, `progress: needs info`, `progress: in progress`, `progress: needs maintainer`, `progress: blocked` |
| Priority (at most one) | `priority: urgent`, `priority: high`, `priority: medium`, `priority: low` |
| Tags (any) | e.g. `documentation`, `question`, `security`, `regression`, `tech-debt` |

- Bug: behaves differently than intended, regressions included. Feature: changes what the skill can do. Task: everything else (docs, maintenance, research, tests).
- Progress: needs triage (opened from outside, not yet reviewed), accepted, needs info (waits for the reporter), in progress, needs maintainer (waits for a maintainer's decision or approval), blocked (external blocker).
- When you change progress, remove the old `progress:` label so only one stays.
- Setting needs info, needs maintainer or blocked comes with a comment that says what is missing.
- Blocked by another issue: set the GitHub dependency "blocked by" and keep the real progress value.
- Rejecting means closing as "not planned" or "duplicate", with a comment.
- New issues get their first progress value automatically (`.github/workflows/issue-progress.yml`): accepted for the owner and collaborators, needs triage for everyone else and for issues without a type.

Details: engineering-standards, `skills/repo-setup/reference/issues.md`.
