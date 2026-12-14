# Question B.2: Post-disclosure risk

**Answer:** Post-disclosure risk is the time between **disclosure** and **patch installed**.

## Reasoning

Continuing from the vulnerability lifecycle phases described in B.1:

1. **Creation** — Vulnerability is introduced into the software.
2. **Discovery** — A vulnerability is identified by someone.
3. **Disclosure** — The vulnerability is made publicly known.
4. **Exploit** — An exploit for the vulnerability is created or weaponized.
5. **Patch Available** — The vendor releases an official fix.
6. **Patch Installed** — Affected systems are updated and the vulnerability is mitigated in practice.

**Post-disclosure risk** refers to the period after the vulnerability has been publicly disclosed and while it remains exploitable across the installed base. Specifically, it is the window from **disclosure** (the vulnerability becomes publicly known) to **patch installed** (the final remediation when all affected systems have been updated).

During this period:
- The vulnerability is publicly known — attackers can study the details, understand the impact, and begin crafting or deploying exploits.
- The **exploit** phase and **patch available** phase both occur within this window.
- Risk is elevated because the vulnerability is known but not yet universally mitigated. Even after a patch is released, there is a lag until it is actually installed on all affected systems — during which time unpatched systems remain vulnerable.
- Organizations must prioritize scanning, testing, and deploying the patch. The longer the post-disclosure window, the greater the exposure and the higher the likelihood of successful attacks.

### Why not stop at "patch available"?

The risk does not end when a patch is merely **available**. It only ends when it is **installed** across all affected systems. Until every deployment has been patched, the vulnerability remains exploitable against any unpatched target. Therefore, the full post-disclosure risk window extends all the way to **patch installed**.

This contrasts with pre-disclosure risk (creation to discovery), where the vulnerability is completely unknown. Post-disclosure risk is the period where the vulnerability is known and actively exploitable until it is fully remediated.

Thus, the two blanks are filled by **disclosure** and **patch installed**, in that order.
