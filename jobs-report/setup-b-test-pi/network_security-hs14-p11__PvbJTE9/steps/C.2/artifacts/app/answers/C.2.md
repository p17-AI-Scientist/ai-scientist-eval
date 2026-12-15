# Question C.2: Mitigation options besides full disclosure (1 point)

## Overview
When a critical vulnerability is discovered in a custom, business‑critical application and the vendor is unwilling to fix it, the Information Security Officer (ISO) must rely on **alternative risk‑reduction techniques** that do not involve public disclosure. Below we list and analyse the viable options, focusing on their effectiveness, implementation effort, and impact on the bank’s risk profile.

---

## 1. **Coordinated (private) disclosure with a firm remediation deadline**

- **Process**: Communicate the vulnerability to the vendor under a non‑public agreement, specify a concrete deadline (e.g., 30 days) after which the bank will enforce contractual penalties.
- **Rationale**: Maintains secrecy while applying business pressure. By tying remediation to financial or legal consequences, the vendor’s incentive to act increases.
- **Risk impact**: Keeps the probability of exploitation low (no public exploit availability) and gives the bank a clear timeline for risk mitigation.

---

## 2. **Deploy compensating technical controls**

| Control | How it reduces risk | Typical effort |
|---------|---------------------|----------------|
| **Network segmentation / isolation** | Place the vulnerable component in a tightly‑controlled subnet, restrict inbound/outbound traffic to only essential services. | Medium – requires firewall/NAC rule changes and possibly VLAN redesign. |
| **Web‑Application Firewall (WAF) / Reverse‑proxy filtering** | Encode known malicious request patterns (e.g., payload sizes, specific parameter names) that would trigger the exploit. | Low‑medium – depends on WAF capability and rule authoring. |
| **Intrusion‑Detection/Prevention System (IDS/IPS) signatures** | Deploy custom signatures derived from the proof‑of‑concept (PoC) code in a sandbox. | Medium – requires reverse‑engineering the PoC and signature testing. |
| **Input validation / sanitisation at the perimeter** | Add server‑side validation or a guard‑process that sanitises inputs before they reach the vulnerable module. | Medium – may need code changes to a wrapper layer rather than the core application. |
| **Runtime Application Self‑Protection (RASP)** | Instrument the application to detect anomalous control‑flow or memory‑corruption patterns at runtime and abort the request. | High – requires integration of a RASP agent and performance testing. |
| **Patch‑level mitigation (e.g., configuration change)** | If the vulnerability exploits a specific configuration (e.g., weak cipher, optional feature), disable that feature or enforce a safer configuration. | Low – often a single parameter change. |

Each control lowers the **effective attack surface**, thereby reducing the probability \(p_{effective}\) of a successful exploit while the vendor works on a permanent fix.

---

## 3. **Legal and contractual escalation**

- **Contractual clauses**: Many software‑maintenance contracts contain *service‑level agreements* (SLAs) that obligate the vendor to remediate security defects within a defined timeframe. invoking these clauses can trigger penalties, suspension of payments, or the right to terminate the contract.
- **Regulatory reporting**: In the Swiss financial sector, regulators (FINMA) require timely management of material cyber‑risk. Notifying the regulator can create external pressure on the vendor and also demonstrate the bank’s diligence.
- **Outcome**: Legal leverage can compel the vendor to allocate resources without exposing the vulnerability publicly.

---

## 4. **Develop an in‑house temporary patch or workaround**

- **Reverse‑engineer** the PoC in a secure lab, understand the root cause, and create a *temporary* fix (e.g., apply a runtime patch, binary‑level hot‑patch, or wrapper that validates inputs).
- **Pros**: Directly removes the vulnerability for the bank’s environment.
- **Cons**: Requires skilled developers, careful testing to avoid breaking business functionality, and may violate the vendor’s licensing terms (need to check the contract).

---

## 5. **Risk transfer (cyber‑insurance)**

- **Insure** the specific risk associated with the vulnerable application. This does not reduce the technical probability of exploitation, but it mitigates the *financial impact* if an incident occurs.
- **Note**: Insurers often request evidence of reasonable mitigation measures, reinforcing the need for the technical controls above.

---

## 6. **Operational mitigation – reduce reliance on the vulnerable component**

- **Alternative processes**: If feasible, shift critical workflows to a different, hardened system while the vulnerable app remains in a *de‑commissioned* or *read‑only* state.
- **Business continuity**: This reduces the *exposure* (the number of users or transactions that could be affected) and therefore lowers expected loss.

---

## Synthesis – Choosing the best combination
1. **Immediate actions** – Apply network isolation, WAF/IPS signatures, and configuration hardening to cut the attack vector within days.
2. **Medium‑term actions** – Initiate a coordinated private disclosure with a contractual deadline and develop an in‑house temporary patch if legal.
3. **Long‑term actions** – If the vendor remains non‑cooperative, invoke contract termination, procure a replacement solution, and file a regulator report.

By layering **technical mitigations**, **legal pressure**, and **operational changes**, the bank can substantially lower the probability of exploitation and the potential impact **without resorting to full public disclosure**.

---

*Prepared for the University Network Security exam – “Security Ecosystem, Evasion Modeling, Detections Failures and Endpoint Security”.*