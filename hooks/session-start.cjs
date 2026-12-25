const harness = process.argv[2];

if (harness !== "codex" && harness !== "copilot") {
  console.error("Expected the codex or copilot hook adapter.");
  process.exit(2);
}

if (process.env.ITACHI_MODE_AUTOSTART === "0") {
  console.log("{}");
  process.exit(0);
}

const { resolve } = require("node:path");

const skillInstruction = harness === "copilot"
  ? "For engineering tasks, use the skill tool to load `itachi-mode` before planning or editing."
  : "For engineering tasks, read " +
    JSON.stringify(resolve(__dirname, "../skills/itachi-mode/SKILL.md")) +
    " and follow it before planning or editing.";

const additionalContext = [
  skillInstruction,
  "Follow project instructions and the user's scope, including requests for plans or reviews only.",
  "Task acceptance alone authorizes review. Staging, committing, pushing, and deploying require separate authorization.",
  "For general questions and tasks unrelated to work in the project, respond directly.",
  "If the skill is unavailable, proceed with the applicable project instructions."
].join("\n");

const output = harness === "copilot"
  ? { additionalContext }
  : { hookSpecificOutput: { hookEventName: "SessionStart", additionalContext } };
console.log(JSON.stringify(output));
