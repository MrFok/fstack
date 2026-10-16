"""Read effective synthetic config through the installed CLI; no threads or model requests."""
import json
import os
import queue
import shutil
import subprocess
import tempfile
import threading
import uuid
from pathlib import Path

base = Path(__file__).resolve().parents[1] / "local" / ("config-fixture-" + uuid.uuid4().hex)
base.mkdir(parents=True)
cli_js = Path(shutil.which("codex")).parent / "node_modules/@openai/codex/bin/codex.js"
node = shutil.which("node")
assert cli_js.is_file() and node, "Installed Node Codex CLI entrypoint required"
project = base / "project with spaces"
project.mkdir()
(project / ".git").mkdir()
(project / ".codex").mkdir()
(project / ".codex/config.toml").write_text('model_reasoning_effort = "low"\n')


def read_config(home, profile, override=None):
    env = os.environ.copy()
    env["CODEX_HOME"] = str(home)
    for key in list(env):
        if any(word in key.upper() for word in ("TOKEN", "API_KEY", "SECRET", "PASSWORD")):
            env.pop(key)
    command = [node, str(cli_js)]
    if override:
        command += ["-c", f'model_reasoning_effort="{override}"']
    command += ["app-server", "--stdio", "--strict-config"]
    diagnostics = (home / "probe-stderr.log").open("w", encoding="utf-8")
    process = subprocess.Popen(command, stdin=subprocess.PIPE, stdout=subprocess.PIPE, stderr=diagnostics, text=True, env=env, cwd=project)
    messages = queue.Queue()
    def collect():
        for line in process.stdout:
            try:
                messages.put(json.loads(line))
            except json.JSONDecodeError:
                pass
    threading.Thread(target=collect, daemon=True).start()
    def request(identifier, method, params):
        process.stdin.write(json.dumps({"id": identifier, "method": method, "params": params}) + "\n")
        process.stdin.flush()
        while True:
            try:
                response = messages.get(timeout=20)
            except queue.Empty:
                raise RuntimeError(f"Local app-server timed out, exit={process.poll()}, diagnostics={home / 'probe-stderr.log'}") from None
            if response.get("id") == identifier:
                assert "error" not in response, response
                return response["result"]
    try:
        request(1, "initialize", {"clientInfo": {"name": "fok-harness-local-fixture", "version": "1"}, "capabilities": {"experimentalApi": True}})
        process.stdin.write('{"method":"initialized"}\n')
        process.stdin.flush()
        result = request(2, "config/read", {"includeLayers": False, "cwd": str(project)})
        return result["config"]
    finally:
        process.terminate()
        process.wait(timeout=10)
        diagnostics.close()


results = []
for tier, effort in (("small", "medium"), ("medium", "high"), ("large", "xhigh")):
    home = base / tier
    home.mkdir()
    base_config = 'model = "fixture-existing-model"\nmodel_reasoning_effort = "low"\napproval_policy = "on-request"\nsandbox_mode = "workspace-write"\n'
    base_config += '[projects.' + json.dumps(str(project).lower()) + ']\ntrust_level = "trusted"\n'
    (home / "config.toml").write_text(base_config)
    (home / f"pstack-{tier}.config.toml").write_text(f'model_reasoning_effort = "{effort}"\n')
    config = read_config(home, f"pstack-{tier}", effort)
    assert config["model_reasoning_effort"] == effort, config
    assert config["model"] == "fixture-existing-model", config
    assert config["approval_policy"] == "on-request", config
    assert config["sandbox_mode"] == "workspace-write", config
    env = os.environ.copy()
    env["CODEX_HOME"] = str(home)
    for key in list(env):
        if any(word in key.upper() for word in ("TOKEN", "API_KEY", "SECRET", "PASSWORD")):
            env.pop(key)
    runtime_command = [node, str(cli_js), "--profile", f"pstack-{tier}", "debug", "prompt-input", "fixture-only; do not run tools"]
    parsed = subprocess.run(runtime_command, capture_output=True, text=True, env=env, cwd=project, timeout=25)
    assert parsed.returncode == 0, f"Named profile runtime parser failed: {parsed.stderr[:300]}"
    profile_path = home / f"pstack-{tier}.config.toml"
    profile_path.write_text('model_reasoning_effort = [\n')
    invalid = subprocess.run(runtime_command, capture_output=True, text=True, env=env, cwd=project, timeout=25)
    assert invalid.returncode != 0 and "pstack-" in invalid.stderr and "toml" in invalid.stderr.lower(), "Runtime command must actually parse the named profile"
    profile_path.write_text(f'model_reasoning_effort = "{effort}"\n')
    results.append({"tier": tier, "effective_cli_override_effort": config["model_reasoning_effort"], "model_and_security_preserved": True, "named_profile_read_by_runtime_parser": True})
print(json.dumps({"config_read_results": results, "child_model_runs": 0, "model_turns": 0, "child_inheritance": "documented; live spawning intentionally not performed"}, indent=2))
