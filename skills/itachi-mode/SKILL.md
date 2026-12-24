---
name: itachi-mode
description: "Starts the Software Factory workflow when the user explicitly requests Itachi Mode or invokes itachi-mode."
---

# Itachi Mode

Load [software-factory](../software-factory/SKILL.md) through the harness's skill loader or read its installed `SKILL.md` in full. Apply those instructions to the user's task, including its workflow transitions and approval boundaries. If the relative path differs in your harness, use the discovered path for `software-factory`.

If `software-factory` is unavailable, tell the user that Itachi Mode requires the `software-factory` skill from the same collection. If the user invoked the shortcut without a task, ask what they want to work on.
