## Question B.2: Post-disclosure risk is the time between **disclosure** and **patch installed**.

### Reasoning

Building on the vulnerability lifecycle, once a vulnerability is publicly **disclosed**, the community enters the **post-disclosure risk** window. During this period:

- The vulnerability is now known to defenders, allowing them to understand the threat, assess exposure, and begin remediation efforts.
- However, systems remain vulnerable: a patch may not yet be developed (**patch available**), and even after a patch is released, organizations need time to test and deploy it (**patch installed**).

This period encompasses the following sub-phases:
- **Disclosure → Exploit available**: Attackers may develop and distribute working exploits even as defenders scramble to respond.
- **Exploit available → Patch available**: Exploits circulate widely while the vendor works on a fix.
- **Patch available → Patch installed**: The vendor releases a fix, but individual organizations must test, prioritize, and deploy it.

Post-disclosure risk ends when the vulnerability is fully mitigated — that is, when the **patch is installed** on the affected systems. Until then, the vulnerability continues to pose a threat.

In summary, post-disclosure risk = **disclosure → patch installed**. This is the window during which defenders know about the vulnerability but it has not yet been remediated across their systems.
