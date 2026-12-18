# Question B.2: Post-Disclosure Risk

**Answer:** Post-disclosure risk is the time between **disclosure** and **patch installed**.

## Reasoning

The vulnerability lifecycle models the chronological phases a software vulnerability passes through:

1. **Creation** — A flaw is introduced into the system (e.g., a coding error such as a buffer overflow, null pointer dereference, or logic bug is written into the codebase).
2. **Discovery** — Someone (a developer, security researcher, or attacker) becomes aware that the flaw exists.
3. **Disclosure** — The vulnerability is publicly reported or announced (e.g., via a CVE, vendor advisory, or security bulletin).
4. **Exploit** — A working exploit is developed and/or weaponized in the wild.
5. **Patch available** — The vendor or community releases a fix.
6. **Patch installed** — Administrators deploy the fix to affected systems.

**Post-disclosure risk** refers to the window during which a vulnerability has been made public but is still unmitigated in the field. During this period:
- Everyone knows about the vulnerability — it has a CVE and public documentation.
- Attackers have full knowledge of what to target and can develop or obtain exploits.
- Defense is possible once a patch is available, but systems remain vulnerable until administrators actually apply it.

This window starts when the vulnerability is **disclosed** (made public) and ends when the fix is **patch installed** on affected systems. The interval between disclosure and patch installation is typically subdivided into: the period before an exploit exists, the period while exploits circulate but no patch is available, and the period after a patch is available but before it is deployed.

Therefore:

**Post-disclosure risk = vulnerability lifecycle between `disclosure` and `patch installed`**
