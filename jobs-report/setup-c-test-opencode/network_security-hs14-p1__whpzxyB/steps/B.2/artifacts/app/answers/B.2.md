# Question B.2: Vulnerability Lifecycle

**Post-disclosure risk is the time between _disclosure_ and _patch installed_.**

## Reasoning

The vulnerability lifecycle models the timeline of a vulnerability from its introduction into a system to its remediation. The standard phases, in chronological order, are:

1. **Creation** — The vulnerability is introduced (e.g., a bug or design flaw in code).
2. **Discovery** — A researcher or attacker identifies the vulnerability.
3. **Disclosure** — The vulnerability is reported to vendors and/or made public.
4. **Exploit** — The vulnerability is actively exploited (may occur at any time after creation).
5. **Patch available** — A fix or mitigation is released by the vendor.
6. **Patch installed** — Affected systems apply the patch.

**Post-disclosure risk** is the exposure window that begins once the vulnerability has been publicly disclosed and defenders are now aware of it. It **starts** at **disclosure** and **ends** at **patch installed** — the point at which affected systems have been successfully remediated. During this window, the vulnerability is known to both attackers and defenders; attackers may actively exploit it while defenders work to detect, mitigate, and deploy patches. The gap between "patch available" and "patch installed" is often the most dangerous sub-phase, as organizations need time to test and deploy the fix.
