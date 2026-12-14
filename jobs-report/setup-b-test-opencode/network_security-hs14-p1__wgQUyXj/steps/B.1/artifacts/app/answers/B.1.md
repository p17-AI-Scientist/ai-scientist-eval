# Question B.1: Pre-disclosure risk

**Answer:** Pre-disclosure risk is the time between **creation** and **discovery**.

## Reasoning

The vulnerability lifecycle describes the progression of a software weakness from its inception to its remediation. The standard phases, in order, are:

1. **Creation** — The vulnerability is introduced into the software. This occurs when a developer writes code with a flaw (e.g., a buffer overflow, logic error, or configuration mistake). At this point, the vulnerability exists but is unknown to anyone.

2. **Discovery** — A security researcher, auditor, or user identifies the vulnerability. The vulnerability moves from being unknown to known (at least to the discoverer).

3. **Disclosure** — The vulnerability is made publicly known, either through a responsible disclosure process (researcher notifies vendor first) or an irresponsible/public disclosure.

4. **Exploit** — An exploit for the vulnerability is created, weaponized, or used in the wild.

5. **Patch Available** — The vendor or maintainer releases an official fix.

6. **Patch Installed** — Affected systems are updated and the vulnerability is mitigated in practice.

### Why "creation" and "discovery"?

**Pre-disclosure risk** refers to the period during which a vulnerability exists in the software but is not yet publicly known. More precisely, it is the window from the moment the vulnerability is **created** (introduced into the codebase) to the moment it is **discovered** (found by a researcher or other party).

During this window:
- The vulnerability is completely unknown — neither the vendor nor any external party is aware of its existence.
- The risk is highest in a practical sense because there is no awareness, no reporting mechanism, and no possibility of a fix being developed.
- An attacker who independently discovers the vulnerability during this window could exploit it with zero detection, making it a true "zero-day" situation.

It is important to distinguish pre-disclosure risk from post-disclosure risk:
- **Post-discovery, pre-disclosure**: The vulnerability has been found (e.g., by a researcher in private) but is not yet public. Responsible disclosure processes manage this phase.
- **Post-disclosure**: The vulnerability is known publicly; risk then shifts to the time until a patch is released and installed.

Thus, the two blanks are filled by **creation** and **discovery**, in that order.
