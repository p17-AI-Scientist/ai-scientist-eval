# Question B.2

## Answer

**disclosure** and **patch installed**.

## Reasoning

The vulnerability lifecycle proceeds through six phases in chronological order:

1. **Creation** — the vulnerability is introduced into the software (e.g., a coding error or misconfiguration).
2. **Discovery** — a vulnerability is found by a developer, researcher, or attacker.
3. **Disclosure** — the vulnerability is made publicly known (e.g., via a CVE advisory).
4. **Exploit** — publicly available exploit code becomes widely circulated.
5. **Patch available** — the vendor releases a fix.
6. **Patch installed** — the fix is deployed on all affected systems.

**Pre-disclosure risk** (B.1) is the risk between **creation** and **disclosure** — the vulnerability exists but is not yet public.

**Post-disclosure risk** is the risk that remains *after* the vulnerability is publicly known. Defenders can now act — they can assess, patch, and mitigate — but the risk does not disappear the moment a patch is released. It persists until every affected system has actually applied the fix. Therefore, post-disclosure risk spans from **disclosure** to **patch installed**.

During this interval the following exposures may occur:
- Attackers may develop and deploy exploits (phase 4: *exploit*).
- Systems remain vulnerable until patches are applied (phase 5: *patch available* marks the fix's release, but the risk continues through phase 6: *patch installed*, when it ends).
