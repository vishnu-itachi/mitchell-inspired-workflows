const assert = require("node:assert/strict");
const { execFileSync } = require("node:child_process");
const { readFileSync } = require("node:fs");
const { join, resolve } = require("node:path");
const { test } = require("node:test");

const root = resolve(__dirname, "..");
const readJson = (path) => JSON.parse(readFileSync(join(root, path), "utf8"));

for (const [harness, manifest, marketplace, rootVar] of [
  ["copilot", ".github/plugin/plugin.json", ".github/plugin/marketplace.json", "COPILOT_PLUGIN_ROOT"],
  ["codex", ".codex-plugin/plugin.json", ".agents/plugins/marketplace.json", "PLUGIN_ROOT"]
]) {
  test(`${harness} plugin points at the session-start adapter`, () => {
    const plugin = readJson(manifest);
    const entry = readJson(marketplace).plugins.find(({ name }) => name === plugin.name);
    const source = typeof entry.source === "string" ? entry.source : entry.source.path;
    assert.equal(resolve(root, source), root);
    const { hooks } = readJson(plugin.hooks);
    assert.deepEqual(Object.keys(hooks), ["SessionStart"]);
    const [hook] = hooks.SessionStart[0].hooks;
    assert.ok(hook.command.includes(`${rootVar}}/hooks/session-start.cjs`));
    assert.ok(hook.command.endsWith(` ${harness}`));
  });

  test(`${harness} hook emits routing context in the host's format`, () => {
    const run = (value) => JSON.parse(execFileSync(process.execPath,
      [join(__dirname, "session-start.cjs"), harness],
      { encoding: "utf8", env: { ...process.env, ITACHI_MODE_AUTOSTART: value } }));
    const output = run("1");
    const context = harness === "copilot"
      ? output.additionalContext
      : output.hookSpecificOutput.additionalContext;
    if (harness === "codex") {
      assert.equal(output.hookSpecificOutput.hookEventName, "SessionStart");
    }
    if (harness === "codex") {
      assert.ok(context.includes(JSON.stringify(join(root, "skills/itachi-mode/SKILL.md"))));
    } else {
      assert.match(context, /skill tool to load `itachi-mode`/);
    }
    assert.match(context, /general questions/);
    assert.match(context, /require separate authorization/);
    assert.deepEqual(run("0"), {});
  });
}
