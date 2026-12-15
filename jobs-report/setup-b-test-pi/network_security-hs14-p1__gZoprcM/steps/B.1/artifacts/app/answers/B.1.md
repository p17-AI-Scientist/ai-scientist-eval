## Question B.1: Pre-disclosure risk is the time between **creation** and **disclosure**.

### Reasoning

The vulnerability lifecycle describes the stages a security flaw goes through from its inception to its mitigation. The standard phases, in order, are:

1. **Creation** – The vulnerability is introduced into the software (e.g., through a coding error, design flaw, or misconfiguration). At this point, the flaw exists in the deployed system.
2. **Discovery** – An individual or group (attacker, researcher, or even the vendor) identifies the vulnerability.
3. **Disclosure** – The vulnerability is publicly revealed or reported to a CERT/advisory body, making it known to the broader community.
4. **Exploit available** – Working exploits become widely available, allowing even unskilled attackers to target the flaw.
5. **Patch available** – The vendor releases an official fix.
6. **Patch installed** – Organizations apply the fix to their systems.

**Pre-disclosure risk** is defined as the risk exposure window *before* the vulnerability is disclosed. This period spans from **creation** (when the vulnerability first comes into existence in the codebase) to **disclosure** (when it is publicly revealed).

During this interval, the vulnerability is already present in deployed systems. Attackers who have independently discovered the flaw may already be exploiting it, while defenders remain unaware and unable to detect or mitigate the threat. No patch has been developed or released, and no public warning exists. Thus, organizations are completely exposed, making this a period of maximum risk per unit of time.

In summary, pre-disclosure risk = **creation → disclosure**.
