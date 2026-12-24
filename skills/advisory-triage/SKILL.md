---
name: advisory-triage
description: "Use when a published security advisory needs to be checked against resolved or deployed dependencies. Prepare a private remediation assessment."
---

# Triage an existing dependency advisory

Start with the supplied advisory identifier or vendor notice. Check the original publisher and any linked corrections. Record affected version ranges, fixed versions, documented preconditions, severity and known mitigations. Identify an existing CVE or alias before discussing further coordination.

Compare against resolved packages, transitive dependencies and actual deployment configuration using available records. Separate a declared dependency from a deployed version. Distinguish vendor severity from local remediation priority. Flag gaps in inventory or exposure evidence explicitly.

Prepare a private decision memo with source links, affected components, confidence, recommended upgrade or documented mitigation, regression checks and a rollback plan. If no identifier exists, list what the maintainer would need to clarify with the publisher. Keep filing, public disclosure and deployment outside the triage step.
