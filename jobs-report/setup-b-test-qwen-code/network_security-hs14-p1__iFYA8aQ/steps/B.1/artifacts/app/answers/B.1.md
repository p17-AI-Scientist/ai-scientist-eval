# Question B.1: Pre-Disclosure Risk

**Answer:** Pre-disclosure risk is the time between **creation** and **disclosure**.

## Reasoning

The vulnerability lifecycle models the chronological phases a software vulnerability passes through:

1. **Creation** — A flaw is introduced into the system (e.g., a coding error such as a buffer overflow, null pointer dereference, or logic bug is written into the codebase).
2. **Discovery** — Someone (a developer, security researcher, or attacker) becomes aware that the flaw exists.
3. **Disclosure** — The vulnerability is publicly reported or announced (e.g., via a CVE, vendor advisory, or security bulletin).
4. **Exploit** — A working exploit is developed and/or weaponized in the wild.
5. **Patch available** — The vendor or community releases a fix.
6. **Patch installed** — Administrators deploy the fix to affected systems.

**Pre-disclosure risk** refers to the window during which a vulnerability exists in a system but has not yet been made public. During this period:
- A defender who knows about the vulnerability could theoretically act, but most organizations are unaware.
- An attacker who has discovered the vulnerability can exploit it before the broader community is warned.
- There is no public CVE, no vendor advisory, and no patch.

This window starts when the vulnerability is **created** (the flaw enters the code) and ends when it is **disclosed** (made public). Even though the vulnerability may be privately known during part of this interval (e.g., by a researcher who found it), "pre-disclosure" encompasses the entire period before any public announcement.

Therefore:

**Pre-disclosure risk = discovery time between `creation` and `disclosure`**
