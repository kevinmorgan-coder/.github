# Default issue and pull request templates

GitHub uses the templates in this repository for every repository owned by `kevinmorgan-coder` that doesn't have templates of its own. That includes new repositories, from the day they're created. This repository has to stay **public** for that to work, so it holds only templates and label definitions, never code or private information.

## The standard

- Every change starts from an issue with one type label (`task`, `feature` or `bug`) and one MoSCoW priority (`must`, `should`, `could` or `wont`).
- Work happens on a branch named `<issue number>-<slug>`, and every commit references the issue (`#12`).
- Every pull request starts with `Closes #n` and lists its checks.

## What's here

- `.github/ISSUE_TEMPLATE/`: Feature, Task and Bug forms. Each one sets its type label and asks for a priority. Blank issues are turned off.
- `.github/pull_request_template.md`: `Closes #`, What, Checks and After merging.
- `labels.json` and `scripts/sync_labels.py`: the standard labels. GitHub doesn't copy labels into new repositories for personal accounts, so run the script after you create a repository:
  - `python3 scripts/sync_labels.py kevinmorgan-coder/NEW-REPO`
  - `python3 scripts/sync_labels.py --mine` syncs every repository you own
  - The script only creates and updates labels; it never deletes one.

A repository that has its own `.github/ISSUE_TEMPLATE` folder doesn't use these issue forms. Its CLAUDE.md can still add rules on top of the standard.

Claude follows the same standard through the `change-standards` plugin in `kevinmorgan-coder/techhive-plugins`.
