

**B.2** Post-disclosure risk is the time between **disclosure** and **patch available**.

### Rigorous Reasoning
The vulnerability lifecycle is a standard model used in network security to track the temporal exposure and risk associated with software defects. The lifecycle is typically demarcated by six discrete events: `creation`, `discovery`, `disclosure`, `exploit`, `patch available`, and `patch installed`. Risk is classified based on the visibility of the vulnerability and the availability of remediation.

1. **Post-disclosure phase definition**: The "post-disclosure" period begins precisely when the vulnerability details are made public or widely shared (the **disclosure** event). At this point, attackers can analyze the vulnerability, reverse-engineer attack vectors, and develop weaponized code.
2. **End of post-disclosure risk**: The period of unmitigated, high-severity risk concludes when a vendor or community officially releases a fix (**patch available**). Although organizations may still need time to test and deploy it, the existence of a known patch shifts the security posture from "unknown/uncategorized exposure" to "patchable vulnerability," thereby ending the core post-disclosure risk window. 
3. **Subsequent phase**: The time between *patch available* and *patch installed* relates to deployment lag and organizational readiness, which falls under patch management and compliance risk rather than the intrinsic post-disclosure vulnerability risk.

Therefore, post-disclosure risk spans from **disclosure** to **patch available**.