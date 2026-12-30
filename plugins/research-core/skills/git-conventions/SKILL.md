---
name: git-conventions
description: Git commit practices and conventions. Use when committing changes, writing commit messages, creating branches, or making PRs.
---

# Git Practices

For questions about what this skill does or how to use it, consult
[references/help.md](references/help.md) and answer the relevant question. Explaining the skill does
not start its workflow. For a request to perform the task, follow the procedure below.

Use the intended existing project folder and branch for routine work. Check for overlapping
edits before sharing a folder with another chat. Coordinate edits to the same file and
preserve project and collaborator requirements.

Before each new branch, linked worktree or additional working clone, compare staying in place
with the proposed alternative. Explain the reason, risks, starting revision, name, path,
integration and cleanup. Always ask the researcher and wait for their choice before creation.
If a session would create a worktree, get that choice before launching it. One decision can
cover a named branch and folder together. In handoff prompts, name the
existing folder and require the receiving agent to explain and wait on any open choice.
Verify the approved location and branch before editing. Preserve active work and useful
untracked and ignored results.

## Before Starting Work

```bash
# Check current branch and status
git status
git branch

# Pull only after checking that the branch, upstream, worktree and incoming history are compatible
git fetch
git status
```

When the current branch has an upstream, compare incoming and outgoing history:

```bash
git log --oneline --decorate --left-right HEAD...@{upstream}
```

Without an upstream, inspect the intended base and destination. Do not create or change
tracking merely to make this comparison run.

## Committing Changes

1. **Commit frequently** — after completing each logical unit of work
2. **Write descriptive commit messages** — explain the "what" and "why"
3. **Use truthful co-author attribution.** Follow the repository's or active client's policy.
   Add a trailer only for an actual contributor using its approved identity; omit one when
   none is defined rather than inventing a name, email or client identity.
4. **Check what will be committed** before committing:
   ```bash
   git status
   git diff --staged
   ```

## Commit Message Format

Prefer multiple `-m` flags for short, reviewable commit messages. If a longer body needs a file, use
a literal body file or another non-interpolating method supported by the current client and project.
Do not assume one client's shell-approval rules apply everywhere.

Title only:
```bash
git commit -m "Title line here"
```

Title and body:
```bash
git commit -m "Title line here" -m "Body paragraph explaining the why."
```

Each `-m` flag adds a separate paragraph. Add any truthful, approved attribution trailer as
another paragraph.

## Don't Commit

- Large output files (check `.gitignore`)
- Credentials or secrets (`.env`, `credentials.json`, etc.)
- IDE-specific files unless project convention says otherwise
- Client-managed worktrees, caches, or session state inside the client's configuration directories
- Rendered HTML from Quarto/Rmarkdown scripts — these are large, regenerable artifacts

## Commit authority and boundaries

When the current task and native user or project instructions authorize Git writes, make coherent
task-owned commits and working-branch pushes without asking again merely because a logical unit is
ready. This public skill grants no Git write authority by itself. Inspect status and the complete staged
diff, stage only owned paths, preserve
unrelated dirty or staged work, and report what was committed and pushed.

When the user or project authorizes integration of accepted work, complete it without another
permission question. Use the repository's normal route, preparing or updating a PR where used;
review the exact head and full diff, confirm the target and permissions, resolve routine mechanical
conflicts, check every required check, integrate, and verify the default-branch ref. Follow the
repository's reviewer and exception policy; this skill grants no owner/admin exception. Never
edit branch protection to make a merge possible.

If the reviewed commit changes or a check fails, pause integration. Investigate and repair within agreed
scope, then review the updated diff and rerun affected checks before proceeding. A changed target
requires confirmation that it is still the authorized destination. Bring substantive holds,
semantic conflicts, changes to others' work, public/deployment boundaries and history rewriting
to the user. Do not squash, rebase away, or otherwise orphan a producing commit whose hash is recorded
in retained scientific provenance.

Before retained scientific execution, make or reuse a commit containing the producer, wrapper,
relevant local helpers and configuration, then verify those files match it. Record that full hash
with the run; unrelated dirty files do not prevent a focused checkpoint. Commit and push are agent
workflow actions, not operations embedded in scientific scripts. No new commit is needed when the
relevant source is unchanged. Report local checkpoint and verified remote push separately;
diagnose and report a failed push without claiming a remote backup. Git history is not scientific
acceptance and does not itself preserve external inputs or recreate the software environment.

Bring the user a concrete conflict at the boundaries above. End-of-session work still uses the
`done` skill.

## Troubleshooting

**"Command not found" for git tools**
→ Git should be available system-wide; check PATH if issues arise

**Merge conflicts**
→ Resolve routine task-owned conflicts when the intended result is clear; bring consequential or
  ambiguous semantic conflicts to the user with the affected paths and evidence

**Git push fails with SSH permission denied**
→ Inspect the current remote, intended destination and available authentication route; do not
  assume keys are unavailable or rewrite the remote automatically. Preserve the configured
  destination and obtain separate scope before making a real authentication or remote change.
