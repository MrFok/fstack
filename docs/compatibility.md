# Compatibility and proof limits

The [portable installer](installation.md) targets shared skill directories. Windows Codex CLI discovery was exercised. Cursor, macOS, Linux, remote workers and external drivers still need live checks.

## Legacy Windows adapter

The original source is pstack v0.15.25. The historical adapter uses PowerShell 7.

Official [configuration documentation](https://learn.chatgpt.com/docs/config-file/config-advanced) specifies named profile files since Codex 0.134.0. The installed 0.162.1 CLI help confirms that `--profile` overlays `CODEX_HOME/<name>.config.toml`. The local config probe checks named-file parsing with the runtime prompt-input command, then checks each explicit effort override through app-server `config/read` using a synthetic home, existing fake model, and unchanged approval/sandbox settings. App-server does not accept the profile flag itself. The probe never starts a thread or model turn. The launcher supplies an explicit effort override because project/CLI layers can outrank profile values.

Official [subagent documentation](https://learn.chatgpt.com/docs/agent-configuration/subagents) says children inherit model and effort when nothing overrides them; explicit agent defaults/custom files can change that, and selecting a different model can use its default effort. Live child spawning is not part of cheap fixture validation. The adapter defaults to in-process work; it does not advertise a child-effort guarantee from a profile label or change existing custom roles.

Desktop activation is unverified. Installed skills become discoverable according to the host's refresh behavior; the five `agents/openai.yaml` policy files disable implicit invocation. Invoke explicitly after refreshing/restarting as appropriate. An installed profile does not change a running chat. Do not infer model support for a reasoning value from TOML parsing alone.

Retained owner references are checked locally, including direct Markdown reference closure. Existence does not establish runtime driver compatibility. Browser/app journeys, real-project regressions, paid model quality evaluation, and native child behavior must be reported as unperformed until actually exercised within scope.

The preserved gstack browser/design files contain old shared-preamble recommendations for retired engineering commands and optional upgrade/sync behavior. During this adaptation use its scoped binding redirects; do not execute unrelated setup, telemetry, sync, credential-reading, or upgrade preambles. Browser proof requires a confirmed supported driver. Outside the explicit adaptation, unchanged gstack can still suggest a retired command; report the missing command rather than silently recreating it. A future gstack upgrade can reinstall retired entries and needs review.
