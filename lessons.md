# Sharing what works

A lesson travels best when a second project can use it without reading the original conversation. Keep the smallest fictional reproduction with the owner. Put the user-facing instruction beside the command or default that changes. Link to that source from other guides. Keep local policy and installation data with the installation.

Use one line in an existing work item when a lesson crosses a boundary.

> Symptom and affected versions → owning fix and regression → released version → consumer version and observed outcome → remaining uncertainty.

Leave unverified steps open. A new template default reaches fresh checkouts first. For older consumers identify the dependency bump, regeneration or migration they actually need.

## Label in Gas and Block

For an app that lists and edits records, start with [the working example](https://github.com/backbar-dev/label/tree/main/examples/records). Select a layout for the evidence a person needs. For example, compare a print with its caption or a reading with its reference value. If the host supplies the page and data, start with fields.html. With the app’s pinned HTMX and Alpine CSP files available, run `make check-examples` in Label. Check that opening a record and returning leaves the list in place.

Suppose a shared pack makes a button label wrap at 320 pixels. Reproduce with the same fictional pack version, text and viewport. Test zoom, keyboard focus and readable contrast. If the pack breaks both consumers, fix the shared asset in Label. If only one layout clips the text, follow that consumer’s rendering path before changing the contract.

* In Gas check the pack pin, run `make pack` and `make generate` where supported, then inspect the rendered control and run the app checks.
* In Block check the module version, run `make brands` and `make check`, then inspect the built page. Avoid edits to vendored assets.
* Record which versions each consumer actually loaded. An organisation-specific colour choice belongs in its pack. A reusable validation rule belongs in the contract.

## Audience changes in apps and sites

For a member-only feature, start with one allowed and one excluded visitor. Gas should check the route and its data. Block should check the page, menus, feeds and generated access settings. If local behaviour differs from the installed server, compare the generated rules with the applied Machine configuration. Share the audience example while preserving each product’s own enforcement tests.

## API changes and recovery

For a data migration, exercise a fictional record through the previous build, the candidate and the supported recovery path. Check what the old reader sees after a new write. Capture the incompatible record shape at the layer that owns it. Document any restore requirement before calling a rollback viable. Never experiment on production data.

## Monitor and demos

Show the sample time and the age of the last good observation. Interrupt a fictional stream, check that unknown data cannot look healthy and observe recovery. Compare latency, CPU, memory and traffic at the same client count. Reuse the freshness behaviour in demos while keeping simulated data identifiable.

## Removing work

For a suspected redundant check, use its last comparable run as a baseline. Write down what failure it catches, the remaining protection, the expected saving and the reversal condition. Preserve mandatory checks and rare high-impact protections. Try one reversible change within authority. On the next comparable delivery record time, retries, human rescues, missed defects and effort shifted elsewhere. Keep, restore or mark inconclusive in the original item. A faster review alone says little about delivery.
