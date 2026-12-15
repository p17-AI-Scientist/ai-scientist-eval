# Vulnerability Lifecycle — Question B.1

**Pre-disclosure risk is the time between *discovery* and *disclosure*.**

## Reasoning

In standard vulnerability lifecycle models (e.g., CERT Vulnerability Newness, NIST frameworks), the vulnerability lifecycle proceeds through the following phases:

1. **Creation** — A vulnerability is introduced into the software (e.g., a coding defect).
2. **Discovery** — A researcher, attacker, or other party discovers the vulnerability.
3. **Disclosure** — The vulnerability is publicly announced to the community.
4. **Exploit** — Exploits are published or actively used in attacks.
5. **Patch available** — A vendor releases a fix.
6. **Patch installed** — Users apply the patch.

The term *pre-disclosure* means "before disclosure." Specifically, **pre-disclosure risk** refers to the period after a vulnerability has been **discovered** (so at least one party is aware of it and could exploit it) but before it has been publicly **disclosed**. During this window, defenders lack broad awareness of the vulnerability while attackers who know about it could exploit it — hence this is a period of elevated risk.

This is distinct from the earlier period (creation to discovery), during which the vulnerability is completely unknown and no one is actively aware of the risk. The pre-disclosure window is the responsible-disclosure period and represents a focused, known-but-not-yet-public risk phase.
