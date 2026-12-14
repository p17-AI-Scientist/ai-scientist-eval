# Question B.1: Vulnerability Lifecycle

**Pre-disclosure risk is the time between _creation_ and _disclosure_.**

## Reasoning

The vulnerability lifecycle models the timeline of a vulnerability from its introduction into a system to its remediation. The standard phases, in chronological order, are:

1. **Creation** — The vulnerability is introduced (e.g., a bug or design flaw in code).
2. **Discovery** — A researcher or attacker identifies the vulnerability.
3. **Disclosure** — The vulnerability is reported to vendors and/or made public.
4. **Exploit** — The vulnerability is actively exploited (may occur at any time after creation).
5. **Patch available** — A fix or mitigation is released by the vendor.
6. **Patch installed** — Affected systems apply the patch.

**Pre-disclosure risk** specifically refers to the exposure window during which the vulnerability exists but has not yet been communicated to defenders. The window **starts** at **creation** (when the flaw first exists in the code) and **ends** at **disclosure** (when the vulnerability is made known to the relevant parties). During this gap, attackers who discover or already know about the vulnerability may exploit it before defenses are aware, making this period especially dangerous.
