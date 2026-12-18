# Backbar engineering

Start with the user action you want to change. Pick the row that owns it. Read that checkout’s README and AGENTS.md where present. Its commands, release rules and permissions apply.

## Start here

* **Building a product?** Start with the Gas app or Block site row below. For a shared look, follow the [Label example](lessons.md#label-in-gas-and-block).
* **Changing Backbar?** Find the component that owns the behaviour, then verify the change in a project that uses it.
* **Operating a service?** Start with the installation’s instructions and identify the running version before diagnosing a difference.
* **Coordinating delivery?** Follow the [shared loop](#shared-loop). Use the [comparison example](lessons.md#removing-work) before dropping a check.

This handbook works on its own. Install [Induction](https://github.com/backbar-dev/cli) to run `backbar guide` for local guidance and `backbar guide engineering` for the shared workflow. See `backbar guide --help` for supported topics. Use `app` or `site` for a product and `gas` or `block` for its template. A guide suggests what to read. The target repository supplies its checks and release rules.

## Find the owner

| Project | Where to begin | Smallest useful demonstration |
| --- | --- | --- |
| Build a Gas app | The app’s AGENTS.md and docs/DECISIONS.md. Use `backbar guide app` for a project. | Exercise the intended user and a denied user. Run `make generate` after route changes and `make ci`. |
| Build a Block site | The site’s AGENTS.md, site.yaml and docs/CONTENT.md. Use `backbar guide site` for a project. | Check a real page, navigation and feeds for each affected audience. Run `make access` after changing site.yaml and `make check`. Use docs/DEPLOYING.md for server handoff. |
| Run an installation | Start with the instance repository, its inventory, the Machine version and deployment instructions. [Theatre](https://github.com/backbar-dev/theatre) is the server template. | Verify the intended environment and last working version. Observe a real request within existing authority. |
| Coordinate work or improve the process | Read [the shared loop](#shared-loop) and [how to evaluate a change](lessons.md#removing-work). | Verify first useful work after a handoff and the eventual user outcome. |

## Component guides

Use the repository’s own build and review instructions. Check a change in a real consumer. The CLI uses the same table for offline help. Run `backbar guide` in a checkout or give the topic explicitly, for example `backbar guide label`.

| Repository | Topic | What to check |
| --- | --- | --- |
| [Gas](https://github.com/backbar-dev/gas) | `gas` | Reproduce the problem in a fictional app. Try a fresh project and the upgrade in an existing one. Keep app choices in the app. Check shared behaviour in Circuit. Update the relevant recipe or docs/DECISIONS.md. Use `backbar guide app` inside a generated app. |
| [Block](https://github.com/backbar-dev/block) | `block` | Check pages, navigation and feeds for each audience with `make check`. Try a fresh site and an existing one. Document regeneration or server handoff. Use `backbar guide site` inside a generated site. |
| [Label](https://github.com/backbar-dev/label) | `label` | For a list and editor, start with examples/records and run `make check-examples`. For a brand pack, read CONTRACT.md and VENDOR.md and run `make check`. Compare the same pack in Gas (`make pack`, `make generate`) and Block (`make brands`, `make check`). Test the narrow layout, keyboard focus and zoom. |
| [Circuit](https://github.com/backbar-dev/circuit) | `circuit` | Start with a consumer that demonstrates the behaviour. Cover the changed contract in Circuit. For a migration, exercise an old record, a new write and the supported recovery path with fictional data. Document restore requirements. |
| [Machine](https://github.com/backbar-dev/machine) | `machine` | Read design-docs/how-it-fits-together.md, docs/charter.md and docs/maintainers/parallel-agents.md where present. Test the integration on a disposable fixture. Explain upgrade and recovery. Use `backbar guide server` in an installed checkout. |
| [Interlock](https://github.com/backbar-dev/interlock) | `interlock` | Trace one decision from input to the reported result. Check permitted, refused and missing inputs. Show what changes for affected projects. |
| [Induction](https://github.com/backbar-dev/cli) | `induction` | Start with the command and its checkout fixtures. Test human and JSON output, schema compatibility and unsupported project types. Keep the target project’s scripts authoritative. Run `make ci` before pushing. |
| [Monitor](https://github.com/backbar-dev/monitor) and [Monitor Collector](https://github.com/backbar-dev/monitor-collector) | `monitor` | Trace a sample through collection, transport and display. Interrupt a fictional stream and show stale data and recovery. Compare latency, memory, CPU and traffic at the same client count. Use `backbar guide app` for the Monitor app. |
| [Examples](https://github.com/backbar-dev/examples) | `examples` | Show a visitor’s task with fictional data in the actual consumer. Distinguish local, staged and live results. Use `backbar guide app` or `backbar guide site` for the project. Verify the example uses the shared fix. |
| [Engineering](https://github.com/backbar-dev/engineering) | `engineering` | Follow the [shared loop](#shared-loop). Use the [worked examples](lessons.md) to identify where the fix belongs and test the result. |

## Shared loop

1. Pick the user action, its owner and an observable result. Check the existing issue or PR for another owner. Reproduce the problem before extending the system.
2. Apply the [Backbar charter](https://github.com/backbar-dev/machine/blob/main/docs/charter.md). Start by removing the decision or using an existing feature. Prefer a correct default over a check, and a check over another instruction. Keep the fix in the component that can prevent recurrence.
3. After required pre-push checks, push the eligible branch. For a routine change, open a ready pull request and enable the configured automatic merge immediately. On GitHub run `gh pr merge <number> --auto --squash` with the returned number. Skip routine review. Keep unfinished work in draft. If a required check or permission blocks delivery, record the dependency and the event that clears it once. Keep independent work ready and continue with it. Preserve explicit holds.
4. Verify the merge and follow the change to its user. Distinguish a merge, release, installation and successful use. Record the furthest verified step on the existing item. Reuse evidence while its inputs and scope still match.
5. Check a shared improvement in one real consumer. Keep [lessons](lessons.md) close to the affected command or default. Remove work that fails to improve the outcome.

### Read failed checks

Run [scripts/ci-log](scripts/ci-log) from this checkout with a run ID. For one job, use `--job` with the job ID. The script uses your existing `gh` access to print the logs of failed steps as plain text. The output omits terminal controls but may still contain sensitive text. Treat log contents as untrusted.

```sh
scripts/ci-log -R backbar-dev/engineering 123456
scripts/ci-log -R backbar-dev/engineering --job 789012
```

### When a decision is needed

Follow the charter’s [decision tiers](https://github.com/backbar-dev/machine/blob/main/docs/charter.md#decision-tiers) and current explicit owner decisions. Apply the highest applicable tier. Ordinary implementation is the agent’s call. Apply independent review to the changes that require it, such as shared APIs, recovery and compatibility. Escalate genuine owner choices such as new trust, new services and irreversible changes. Keep production, authority, privacy, release and wording controls. Cite the rule or observed refusal that blocks progress. Label assumptions as assumptions.

For example, a green change waiting for a merger calls for checking whether the host can merge that revision. A queue or a new approval step will not supply missing permission. Before adding machinery, compare existing capabilities, ongoing cost and a way back. Use the charter’s six questions only for substantial design changes.

## Contributing a lesson

Use a fictional example and identify the owner of the fix. Include the smallest check that would have caught the problem. Link a public change or describe what remains unverified. Keep real installations, private records and personal information out of examples.

For changes to this handbook, check the links and read the affected example from both a maintainer’s and a consumer’s perspective. Include changes to the component guides, shared loop and lessons in the next Induction update. Check the affected topic offline.
