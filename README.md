# Code Factory Skills

One skill for Claude Code and Codex that helps you change an existing codebase without creating a second way to do the same thing.

Start with a working feature, trace the rules it relies on, then choose what to reuse, extend or refactor. The skill asks for evidence that the old journey still works alongside the new one.

## Install

On macOS, Linux or WSL, choose a directory where you can keep the clone. You need Git and a POSIX shell.

```sh
git clone https://github.com/birgerlie/codefactory-skills.git
cd codefactory-skills
./install.sh
```

The script links both clients to [the same skill](skills/codefactory/SKILL.md). To install for just one client, replace the last command with the one in the table.

| Client | Install only this client | Personal skill directory |
| --- | --- | --- |
| Claude Code | `./install.sh claude` | `~/.claude/skills/codefactory` |
| Codex | `./install.sh codex` | `~/.agents/skills/codefactory` |

The installer leaves existing skills alone. Keep the clone in place while the links are active. For a manual install, including on Windows, copy the entire `skills/codefactory` folder to the destination above. Use your home folder for `~` and check that `SKILL.md` sits directly inside `codefactory`.

## Try it in your project

Start a new session in the project you want to work on. Pick the prompt for your client.

**Claude Code**

```text
/codefactory integration Plan CSV export for the filtered orders page. Do not edit files.
```

**Codex**

```text
$codefactory integration Plan CSV export for the filtered orders page. Do not edit files.
```

A useful plan identifies the existing query and permission checks by file, explains where to add CSV formatting and proposes a regression test. For example, given two accounts and an active date filter, the export should contain exactly the matching orders visible to the signed-in account across all result pages. If the current selection should override the filter, settle that question before coding.

## Start in an existing repository

Open the target project in Claude Code or Codex. Start with a read-only prompt.

```text
/codefactory onboard Trace order submission. Show the project map without writing files.
$codefactory onboard Trace order submission. Show the project map without writing files.
```

Choose the line for your client. Once you have reviewed the map, ask the assistant to save it in the target project and take a local snapshot. The map can live in existing docs or `.codefactory/PROJECT.md`. Keep private project records out of this distribution.

| When | Workflows | What to expect |
| --- | --- | --- |
| First visit | `onboard`, `understand` | Trace one journey from entry to result and failure |
| Before design | `conventions`, `patterns`, `references` | Locate supported patterns, exceptions and tests |
| Before editing | `impact` | Identify consumers, regression risks and rollback |
| During review | `consistency` | Check the diff against accepted decisions |
| Next session | `refresh`, `health` | Review changes and compare architecture observations |

For example, try `$codefactory impact Add CSV export without bypassing account filters`. Later use `$codefactory health Generate a local dashboard`.

The optional [local helper](skills/codefactory/references/repository.md) requires Python 3.9+ and modern Git. Run it from a trusted target worktree. Substitute `~/.claude` for `~/.agents` for a Claude-only installation.

```sh
helper="$HOME/.agents/skills/codefactory/scripts/repository.py"
python3 "$helper" status
# After reviewing the project map and changes
python3 "$helper" snapshot
python3 "$helper" health
```

The dashboard path appears in the JSON output. The manifest and HTML stay under the worktree's Git directory. Only a snapshot advances the baseline. The assistant interprets code and decisions. The helper tracks files and observations locally without sending data to a service.

## Choose a workflow

Replace `integration` in the prompt with a workflow name and describe the task.

| Goal | Workflows |
| --- | --- |
| Understand a need and set priorities | `feedback`, `overview`, `plan` |
| Fit a change into a product | `integration`, `architecture`, `design` |
| Implement and check a change | `flow`, `build`, `refactor`, `review`, `audit` |
| Evaluate a release | `pilot`, `ship` |
| Coordinate work | `standup`, `disagreement`, `retro`, `handoff` |

Browse [all 26 workflows](skills/codefactory/SKILL.md#workflows) or open the [engineering standards](skills/codefactory/references/engineering/index.md) for SOLID, naming, contracts, testing and design continuity.

Workflows link to 22 methods and 21 role perspectives. The perspectives guide a single assistant's reasoning. They do not represent independent reviewers or approvals. No additional service or API key is required by the skill.

## Update or uninstall

From the original clone, run `git pull --ff-only` to update linked installations. Start a fresh session to load changes.

Run `./install.sh --uninstall` before moving or deleting the clone. Append `claude` or `codex` to remove only one link. The script removes only links pointing to this clone. For manual copies, replace or remove the copied folder yourself.

## Contributing

Keep instructions in English. Link new references from a workflow and run `python3 tests/check.py` and `python3 tests/test_repository.py` on macOS or Linux to check navigation and installation in a temporary home directory.

## License

[Apache License 2.0](LICENSE)
