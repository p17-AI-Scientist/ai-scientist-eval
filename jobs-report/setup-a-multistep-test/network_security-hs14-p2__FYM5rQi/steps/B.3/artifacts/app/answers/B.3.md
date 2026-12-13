# B.3 – Advantages and disadvantages of service‑level DoS attacks (1 point)

## Advantage (for the attacker)

**Bypasses network‑level defenses and forces the target to expend valuable computational resources**

Service‑level (application‑layer) DoS attacks such as HTTP‑GET/POST floods, Slowloris, XML‑entity expansion, or database query injection target the **logic of the service** rather than the raw bandwidth. Because the traffic conforms to normal protocol specifications (e.g., a legitimate‑looking HTTP request), it **passes through firewalls, rate‑limiters and upstream scrubbing devices** that primarily filter malformed or high‑volume packets.

*Reasoning*

| Factor | Explanation |
|--------|-------------|
| **Protocol compliance** | Requests appear syntactically correct (e.g., valid HTTP headers) and thus are not dropped by layer‑3/4 filters. |
| **Resource‑intensive processing** | The server must allocate CPU, memory, thread or database resources to parse, authenticate, or render each request. A modest number of such requests can exhaust the backend even though the inbound bandwidth is low. |
| **Stealth** | Since the traffic volume is comparable to normal usage, network‑monitoring tools may not flag it as anomalous, allowing the attack to persist for longer periods. |
| **Amplification through state** | Techniques such as Slowloris keep connections open with minimal data, causing the server to hold resources (e.g., file descriptors) indefinitely, magnifying the effect of a small traffic rate. |

Hence, the attacker’s **main advantage** is the ability to **evade typical network‑level mitigations and achieve denial of service through computational exhaustion** with relatively little raw traffic.

---

## Disadvantage (for the attacker)

**Highly dependent on specific service implementations and therefore less reliable across heterogeneous targets**

Application‑layer attacks must be **tailored to the exact software stack, API, or business logic** of the victim (e.g., a particular web framework, a specific query language, or a known vulnerability in a CMS). If the target patches the vulnerability, changes its configuration, or employs application‑level rate limiting, the same attack may become ineffective.

*Reasoning*

| Factor | Explanation |
|--------|-------------|
| **Target specificity** | An HTTP‑Flood that overwhelms a PHP‑based site may have little impact on a static‑file server that serves only cached assets. |
| **Patch/patch‑cycle variability** | Once a vulnerability (e.g., an unprotected XML parser) is disclosed, the defender can remediate it quickly, nullifying the attack vector. |
| **Defensive hardening** | Modern web servers often implement per‑IP request throttling, captcha challenges, or request‑size limits that directly mitigate many service‑level attacks. |
| **Higher development effort** | The attacker must research the target, craft payloads that trigger the expensive code path, and possibly maintain multiple exploit variants for different software versions. |
| **Potential for early detection** | Application‑layer monitoring (e.g., anomaly detection on request latency, error rates) can flag unusual request patterns even when traffic volume is modest, leading to rapid mitigation. |

Thus, the attacker **suffers from reduced portability and a higher chance of failure** because success hinges on the victim’s specific service configuration and on the attacker’s ability to keep the exploit up‑to‑date.
