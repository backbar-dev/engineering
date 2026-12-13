# Backbar engineering

Start with the user action you want to change. Pick the row that owns it. Read that checkout’s README and AGENTS.md where present. Its commands, release rules and permissions apply.

## Start here

* **Building a product?** Start with the Gas app or Block site row below. For a shared look, follow the [Label example](lessons.md#label-in-gas-and-block).
* **Changing Backbar?** Find the component that owns the behaviour, then verify the change in a project that uses it.
* **Operating a service?** Start with the installation’s instructions and identify the running version before diagnosing a difference.
* **Coordinating delivery?** Follow the [shared loop](#shared-loop). Use the [comparison example](lessons.md#removing-work) before dropping a check.

This handbook works on its own. Install [Induction](https://github.com/backbar-dev/cli) to run `backbar guide` for local guidance and `backbar guide engineering` for the shared workflow. See `backbar guide --help` for supported topics. Use `app` or `site` for a product and `gas` or `block` for its template. A guide suggests what to read. The target repository supplies its checks and release rules.

## Find the owner

| Work | Where to begin | Smallest useful demonstration |
| --- | --- | --- |
| Build a Gas app | The app’s AGENTS.md and docs/DECISIONS.md. Start with the Gas template README. | Exercise the intended user and a denied user. Run `make generate` after route changes and `make ci`. |
| Build a Block site | The site’s AGENTS.md, site.yaml and docs/CONTENT.md. Start with the Block template README. | Check a real page, navigation and feeds for each affected audience. Run `make access` after changing site.yaml and `make check`. Use docs/DEPLOYING.md for server handoff. |
| Maintain Gas or Block | Work in the relevant template. Keep the app or site that exposed the problem as a reproduction. | Try a fresh project and an existing project. Record the upgrade step for projects already created. |
| Design a brand or maintain Label | [Label](https://github.com/backbar-dev/label). Read CONTRACT.md and VENDOR.md in the applicable version. | Check the pack with `make check`. For shared changes use the [Gas and Block example](lessons.md#label-in-gas-and-block). |
| Develop the platform API | Circuit owns shared application behaviour. Machine owns server integration. Start with Machine’s design-docs/how-it-fits-together.md, docs/charter.md and docs/maintainers/parallel-agents.md. | Exercise an affected consumer against the proposed version. Include the upgrade or rollback boundary when it changes. |
| Maintain Interlock or Induction | Start at the relevant policy check or CLI command and its fixtures. | Demonstrate the intended outcome on affected project types and preserve an explicit result for missing input. |
| Run an installation | Start with the instance repository, its inventory, the Machine version and deployment instructions. | Verify the intended environment and last working version. Observe a real request within existing authority. |
| Monitor a server | Trace the sample from Monitor Collector through Monitor to the operator’s view. | Show the last successful sample, a missed update and recovery. Measure the cost on the target class of server. |
| Build examples, demos and products | Start in the actual consumer, such as South Bay, Bookings, Theatre List, Uptime, the website or build journal. Identify its underlying app, site or service. | Show the visitor’s task with fictional data. Distinguish local, staged and live results. Route reusable fixes to the owner above. |
| Coordinate work or improve the process | Read [the shared loop](#shared-loop) and [how to evaluate a change](lessons.md#removing-work). | Verify first useful work after a handoff and the eventual user outcome. |

## Shared loop

1. Pick the user action, its owner and an observable result. Check the existing issue or PR for another owner. Reproduce the problem before extending the system.
2. Apply the [Backbar charter](https://github.com/uppertoe/vps-base-template/blob/main/docs/charter.md). Start by removing the decision or using an existing feature. Prefer a correct default over a check, and a check over another instruction. Keep the fix in the component that can prevent recurrence.
3. Push an eligible development branch after required checks. Open the PR ready when it can land. Use a draft for unfinished work. For routine changes use the host’s configured automatic merge. Confirm that the repository actually supports it. If the path is missing, identify that gap once. Never merge by hand to make the queue move.
4. Keep one owner through verified use. Pick up other ready work while waiting. Reuse evidence for unchanged inputs and scope. Record the result on the existing item. A merge, publication, installation and a working user action are different observations.
5. Check a shared improvement in one real consumer. Keep [lessons](lessons.md) close to the affected command or default. Remove work that fails to improve the outcome.

### When a decision is needed

Apply the highest applicable [decision tier](https://github.com/uppertoe/vps-base-template/blob/main/docs/charter.md#decision-tiers) and current explicit owner decisions. Ordinary implementation is the agent’s call. Apply independent review to the changes that require it, such as shared APIs, recovery and compatibility. Escalate genuine owner choices such as new trust, new services and irreversible changes. Keep production, authority, privacy, release and wording controls. Cite the rule or observed refusal that blocks progress. Label assumptions as assumptions.

For example, a green change waiting for a merger calls for checking whether the host can merge that revision. A queue or a new approval step will not supply missing permission. Before adding machinery, compare existing capabilities, ongoing cost and a way back. Use the charter’s six questions only for substantial design changes.

## Contributing a lesson

Use a fictional example and identify the owner of the fix. Include the smallest check that would have caught the problem. Link a public change or describe what remains unverified. Keep real installations, private records and personal information out of examples.

For changes to this handbook, check the links and read the affected example from both a maintainer’s and a consumer’s perspective. If the guidance changes what someone should do in a checkout, update the relevant Induction topic alongside it.
