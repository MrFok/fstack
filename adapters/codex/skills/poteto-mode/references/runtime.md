# Effort and runtime

Setup asks the user for exactly one tier: small = `medium`, medium = `high`, large = `xhigh`. It creates an effort-only named Codex profile and a local selection file. Model/provider/security defaults stay in the existing configuration. There is no unlimited tier, automatic escalation, or tier-based fan-out.

For CLI work, use the installed `setup-pstack/scripts/Start-Pstack.ps1` with the chosen tier and project directory. It supplies both the named profile and an explicit effort override, so a project layer cannot silently replace the tier. It starts a new interactive CLI only when the user requests a run. Setup never launches a model.

Profile files are configuration layers, not activation evidence. They do not retroactively change a running conversation or prove desktop settings. In the desktop app select the matching supported effort explicitly and verify the effective setting. If the host cannot expose it, label effort unverified and avoid new child/model runs that depend on enforcement.

Prefer in-process work. A native child inherits parent model and effort only when neither spawn parameters nor agent defaults/custom role files override them. A custom model can also reset effort to that model's default. Do not use existing custom roles assuming the tier governs them. Delegate only when authorized and the host supports a verified explicit effort while preserving the current model; otherwise perform the lenses sequentially. Report actual model/effort evidence, not a budget label. No new model/provider or fallback is selected by this subset.

Help is a read-only explanation. Setup changes only adapter-owned profiles/selection files after a tier is chosen. Correction reads only the current scoped conversation and authorized repository evidence, never private session/history storage.
