# Reviewed updates

## Portable collection

Keep skill selection stable as workloads change. The [inventory](../skills/inventory.json) locks the reviewed files and revisions. Build the catalog, owner paths and archive from it. Keep the installed collection offline between updates. For a reviewed candidate use a local upstream Git checkout containing both commits and the recorded HTTPS origin.

```sh
python scripts/refresh_skill.py /path/to/upstream tdd FULL_COMMIT_SHA candidate.patch
git apply --check candidate.patch
```

Inspect the proposed source, notices and dependency changes. This command only writes a patch. It regenerates inventory hashes and provenance for compatible file updates. Layout changes, incomplete exports, license changes and overlapping local adaptations require review. Never rehash a modified file merely to pass validation. After adopting a reviewed patch, run the library validator and portable tests, build a fresh archive and check it on a clean host. Use the [installation procedure](installation.md) to update devices.

## Historical Windows adapter and pstack source

1. Create a review branch from the shared repository. Find a candidate commit in the original `cursor/plugins` repository and inspect its `pstack` diff, version, license, and dependency changes. Do not use a community port or execute upstream bootstrap scripts.
2. Fetch selected original files into ignored local storage. Compare the candidate with the locked originals and each mapped adapted artifact. Expand the file set only when needed to close a real dependency. Preserve MIT attribution and review any license change before updating the pin/hash manifest.
3. Keep the shared core independent of agent/OS details. Put invocation/registration/model/tool configuration in the relevant agent adapter; put platform mechanics in the OS adapter. Retain existing user models/providers/auth/security settings.
4. For new model releases, review official model availability and supported effort values. A release is not authorization to change a user's configured model/provider or increase effort. Update compatibility guidance/tests; any concrete model change remains an explicit user choice. Do not run paid comparison matrices.
5. Assemble the package, run static closure and safe Windows fixtures, inspect the complete diff, and record what was not exercised. Use a reviewed PR when authorized. Do not auto-merge or install a candidate merely because upstream changed.
6. On each device, retain an external local transaction backup. Roll back the previous adapter transaction, install the reviewed package, and verify preserved skill hashes. Resolve later edits explicitly; never overwrite them. Local machine bindings and evidence do not get committed.

Repository publication alone does not synchronize installation across devices. Clone the reviewed source and apply the supported adapter locally. Mac remains deferred until a real adapter and proportionate tests exist.

## Check upstream without adopting it

A weekly read-only upstream check is a proposed maintenance cadence, not an installed scheduler. No automation, new credentials or update daemon is configured here. A check would compare the current official upstream head with the last checked head and report relevant changes; it would not install them or advance the adopted source pin.

Keep three records distinct:

- **Adopted adaptation pin:** `upstream.lock.json` identifies the original pstack files actually used for the maintained core/adapters. Advance it only after reviewing and integrating the relevant changes, with updated mappings, hashes and checks.
- **Catalog reference pin:** `skills/pstack-catalog.json` identifies the definitions the descriptions/status table refers to. Updating the catalog alone does not mean its workflows were adapted or installed. The current validator requires the catalog and adaptation to share their baseline; an intentional future divergence needs explicit separate labels and validation changes.
- **Last checked upstream head:** a dated check record would say what upstream revision was inspected, relevant differences, and what remains unadopted. No such ongoing check record is maintained yet. A later check date or head must never replace adopted provenance merely to look current.

Library `PROVENANCE.json` files identify reference revisions for installed local snapshots and explicitly do not assert byte identity with upstream. Published hashes in the inventory identify the actual bundled files.

Before committing, run `python scripts/publication_scan.py --private-markers <local-marker-file>` to inspect the exact index blobs. The scan reports an index fingerprint and fails on prohibited content, symlinks, gitlinks and unmerged entries; staged deletions are absent and renames are checked at their new paths. Working-tree edits do not change those scanned bytes. After committing and before pushing, run the same command with `--revision HEAD` to inspect the resolved committed tree. Keep marker files local and out of Git. A scan is a bounded pattern/marker check, not proof that every possible secret format is detected.

Use the [reference-only catalog](../skills/PSTACK-CATALOG.md) to match a concrete missing capability after checking current owners. Propose a focused review PR only for useful uncovered changes; do not import every upstream addition. Cheap checks precede promotion. Publishing the reviewed revision and applying it on an authorized Windows device are separate steps, each retaining rollback evidence. The catalog is not automatically loaded as a skill.
