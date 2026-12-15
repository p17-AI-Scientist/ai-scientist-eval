# Vulnerability Lifecycle — Question B.2

**Post-disclosure risk is the time between *disclosure* and *patch available*.**

## Reasoning

The vulnerability lifecycle proceeds through the following well-defined phases:

1. **Creation** — A vulnerability is introduced into the software (e.g., a coding defect).
2. **Discovery** — A researcher, attacker, or other party discovers the vulnerability.
3. **Disclosure** — The vulnerability is publicly announced to the community.
4. **Exploit** — Exploits are published or actively used in attacks.
5. **Patch available** — A vendor releases a fix.
6. **Patch installed** — Users apply the patch.

From the companion question (B.1), **pre-disclosure risk** is the time between *discovery* and *disclosure* — the window when at least one party knows about the vulnerability but it has not yet been made public.

**Post-disclosure risk** is the complementary window: the period *after* the vulnerability has been publicly disclosed but *before* a vendor-published patch is available. During this interval:

- The vulnerability is known to the public, so both attackers and defenders are aware of it.
- Attackers can begin reading about it, analyzing it, and developing or deploying exploits.
- Defenders have no official vendor fix to apply, leaving all unpatched systems vulnerable.
- This is the window of highest active exploitation risk — often called the "vulnerability newness" period in CERT's framework.

This definition is consistent with established vulnerability lifecycle models such as the **CERT Vulnerability Newness** framework and **NIST SP 800-57**, where the post-disclosure window (from public announcement to patch release) represents the phase of peak risk because defenders lack an authoritative remediation while attackers have full public knowledge of the flaw.
