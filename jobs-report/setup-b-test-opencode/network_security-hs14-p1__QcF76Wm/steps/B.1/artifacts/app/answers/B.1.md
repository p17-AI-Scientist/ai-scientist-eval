## Question B.1: Pre-disclosure risk is the time between _____ and _____.

**Answer:** Pre-disclosure risk is the time between **creation** and **disclosure**.

### Reasoning

The vulnerability lifecycle consists of the following sequential phases:

1. **Creation** — The vulnerability is introduced into the software (e.g., a developer writes a bug, misconfigures a system, or a design flaw exists). This is the moment the vulnerability first comes into existence.

2. **Discovery** — An individual or group (developer, security researcher, attacker) identifies the existence of the vulnerability.

3. **Disclosure** — The vulnerability is made publicly known (e.g., via a CVE advisory, a security bulletin, or a blog post).

4. **Patch available** — A vendor or maintainer releases a fix for the vulnerability.

5. **Patch installed** — Users or administrators apply the fix to their systems.

**Pre-disclosure risk** refers to the entire window of time during which the vulnerability exists but has **not yet been made public**. During this period, the vulnerability may be known to a small number of people (e.g., the discoverer, the vendor after a report), but the broader public — including attackers at large — does not yet know about it.

This window spans from:
- **Creation** (the vulnerability is born into the system)
- **Disclosure** (the vulnerability is revealed to the world)

The period between creation and disclosure is inherently risky because:
- The vulnerability is exploitable from the moment it is created.
- If it is discovered and exploited by malicious actors before disclosure, those attackers have an advantage over defenders who remain unaware.
- This is the "zero-day" window, where no public fix or mitigation exists because the vulnerability is not yet widely known.

It is important to distinguish pre-disclosure risk from other windows in the lifecycle:
- **Post-disclosure risk** (or exploit window): the time between disclosure and patch availability.
- **Post-patch-available risk**: the time between patch availability and widespread patch installation.

Thus, the two terms that fill the blanks are **creation** and **disclosure**.
