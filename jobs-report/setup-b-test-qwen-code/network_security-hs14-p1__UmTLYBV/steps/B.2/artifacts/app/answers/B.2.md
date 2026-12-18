# Answer B.2

**Post‑disclosure risk** is the interval that follows the public (or vendor) disclosure of a vulnerability and persists **until the vulnerability is fully mitigated by the end‑user**.  In the standard vulnerability‑lifecycle terminology this means the period **from disclosure to the moment a patch is installed** on the affected systems.

```
Post‑disclosure risk is the time between **disclosure** and **patch installed**.
```

**Reasoning**
1. **Disclosure** marks the point at which the existence of the flaw is communicated to the vendor (and often the public).  From this moment the vendor can begin remediation work, and the broader community becomes aware of the threat.
2. After disclosure, the vendor typically develops a fix, which is released as a **patch available**.  However, the risk does not end at this stage because users must still apply the patch.
3. The **patch installed** point signals that the vulnerable product has been updated on the affected machines, effectively eliminating the vulnerability for those systems.
4. The interval **between disclosure and patch installed** therefore captures the time during which:
   - attackers who have learned of the vulnerability can attempt to create or use an **exploit**;
   - defenders may be limited to temporary mitigations (e.g., configuration changes, intrusion‑detection rules);
   - the vendor circulates a patch that must be deployed.
5. Subsequent stages (e.g., exploit usage, patch availability) are sub‑phases within this window, but the overall post‑disclosure risk is bounded by the start (disclosure) and the end (patch installed) of the lifecycle.

Consequently, the correct completion of the statement is **disclosure → patch installed**.
