---
name: finder
description: "Use when tracing a behavior, route, caller or ownership boundary inside the current repository. Map local code paths and tests without edits."
---

# Trace behavior through a codebase

Start with a concrete anchor such as an error string, route, event name, test fixture or configuration key. Search exact matches, then follow references and registrations. Trace both directions until the trigger and observable effect connect. Check aliases, generated bindings, feature flags and platform branches before declaring an edge missing.

Read the surrounding code to distinguish definitions from active callers. Prefer source locations over generated duplicates. Find a test that exercises the path and note which behavior it asserts. If static inspection cannot resolve a runtime binding, identify the smallest observation that would settle it.

Return an ordered chain of file, line, symbol and responsibility. Mark inferred edges, name the likely edit point and link its nearest regression test. Keep the investigation read-only.
