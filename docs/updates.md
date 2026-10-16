# Reviewed updates

Updates are deliberate source changes, not unattended installation or a scheduled automation.

1. Create a review branch from the shared repository. Find a candidate commit in the original `cursor/plugins` repository and inspect its `pstack` diff, version, license, and dependency changes. Do not use a community port or execute upstream bootstrap scripts.
2. Fetch selected original files into ignored local storage. Compare the candidate with the locked originals and each mapped adapted artifact. Expand the file set only when needed to close a real dependency. Preserve MIT attribution and review any license change before updating the pin/hash manifest.
3. Keep the shared core independent of agent/OS details. Put invocation/registration/model/tool configuration in the relevant agent adapter; put platform mechanics in the OS adapter. Retain existing user models/providers/auth/security settings.
4. For new model releases, review official model availability and supported effort values. A release is not authorization to change a user's configured model/provider or increase effort. Update compatibility guidance/tests; any concrete model change remains an explicit user choice. Do not run paid comparison matrices.
5. Assemble the package, run static closure and safe Windows fixtures, inspect the complete diff, and record what was not exercised. Use a reviewed PR when authorized. Do not auto-merge or install a candidate merely because upstream changed.
6. On each device, retain an external local transaction backup. Roll back the previous adapter transaction, install the reviewed package, and verify preserved skill hashes. Resolve later edits explicitly; never overwrite them. Local machine bindings and evidence do not get committed.

Repository publication alone does not synchronize installation across devices. Clone the reviewed source and apply the supported adapter locally. Mac remains deferred until a real adapter and proportionate tests exist.
