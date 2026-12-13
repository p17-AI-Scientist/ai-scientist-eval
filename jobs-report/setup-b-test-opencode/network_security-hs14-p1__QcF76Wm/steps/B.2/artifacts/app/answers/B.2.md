## Question B.2: Post-disclosure risk is the time between _____ and _____.

**Answer:** Post-disclosure risk is the time between **disclosure** and **patch available**.

### Reasoning

Building on the vulnerability lifecycle framework established in B.1, the five phases in order are:

1. **Creation** — The vulnerability is introduced into the software.
2. **Discovery** — Someone identifies the vulnerability's existence.
3. **Disclosure** — The vulnerability is made publicly known.
4. **Patch available** — A vendor or maintainer releases a fix.
5. **Patch installed** — Users or administrators apply the fix to their systems.

**Post-disclosure risk** refers to the window of time that begins once the vulnerability has been **publicly disclosed** but ends when a **fix (patch) becomes available**. During this period:

- The vulnerability is **widely known** to both defenders and attackers.
- **Attackers can actively exploit** it, since the details are public and no fix exists yet.
- **Defenders are in a reactive posture**, working to understand the impact, develop temporary mitigations, or prepare for the patch.
- This is often the most dangerous phase for organizations that have not yet developed incident response plans for newly disclosed vulnerabilities.

This window spans:
- **Disclosure** — the vulnerability is revealed to the public
- **Patch available** — the vendor releases an official fix

It is important to distinguish post-disclosure risk from the subsequent risk window:
- **Post-patch-available risk** (or patch-installation risk): the time between *patch available* and *patch installed*. Even after a fix is released, systems remain vulnerable until the patch is deployed.

Thus, the two terms that fill the blanks are **disclosure** and **patch available**.
