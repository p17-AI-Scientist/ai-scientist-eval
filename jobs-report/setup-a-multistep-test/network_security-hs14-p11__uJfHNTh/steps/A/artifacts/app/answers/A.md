# Question A – Vulnerability (2 points)

## Short answer  

For most cyber‑criminal operations it is **more cost‑effective to rely on well‑known, publicly disclosed vulnerabilities** when building a botnet, rather than to purchase the newest zero‑day exploits. The higher purchase price, limited market, higher operational risk and lower scalability of zero‑days outweigh the modest gains in stealth that they provide for a botnet‑building campaign.

---

## Detailed reasoning  

| Aspect | Well‑known vulnerabilities | Latest (zero‑day) vulnerabilities |
|--------|---------------------------|-----------------------------------|
| **Acquisition cost** | Free (publicly disclosed) or negligible (e.g., open‑source exploits, script‑kits). | Market prices range from a few thousand to several hundred thousand USD per exploit, depending on CVSS score, target platform, and exclusivity. |
| **Development effort** | Small or zero (code already exists, widely shared on underground forums). | May require additional development (integration, testing) to adapt to the specific botnet framework. |
| **Exploitation success rate** | High on unpatched legacy systems; many IoT or SCADA devices are never updated. | Potentially higher on patched systems, but patch levels in the wild are heterogeneous; the marginal gain over a public exploit is often limited. |
| **Detection and AV/EDR evasion** | Public exploits are known to antivirus/EDR signatures; however, a botnet can *obfuscate* the payload (packing, encryption) and rely on *mass infection* rather than stealth. | Zero‑days are unknown to signatures, giving a temporary evasion advantage. This advantage disappears once the vulnerability is disclosed or the exploit is shared. |
| **Scalability** | Unlimited – the same public exploit can be reused to infect millions of devices without additional cost. | Limited – a zero‑day is typically sold once (or a few times). Re‑selling the same exploit reduces its value and increases the risk of leakage. |
| **Operational risk** | Lower financial loss if the campaign is taken down (no large upfront investment). | High financial loss if the exploit is detected, patched, or the market collapses before the campaign yields profit. |
| **Legal/traceability risk** | Public exploit usage is less traceable to a specific vendor; law‑enforcement focus is on the botnet infrastructure, not the exploit source. | Purchase leaves a financial trail; many zero‑day markets are monitored by intelligence agencies, increasing the risk of attribution. |
| **Time to market** | Immediate – exploit code is already available. | May require waiting for delivery, customisation, or escrow periods, delaying the launch of the botnet. |

### Economic model

Let  

- \(C_{ZD}\) = purchase price of a zero‑day (USD)  
- \(C_{DEV}\) = marginal cost to adapt the exploit (USD)  
- \(C_{PUB}\) = cost of a public exploit (≈ 0)  
- \(R\) = expected revenue per infected host (USD)  
- \(N\) = number of hosts that can be compromised with the chosen exploit  

The expected profit is

\[
\Pi = R \times N - C_{\text{acquisition}} - C_{\text{development}}
\]

| Scenario | \(\Pi_{ZD}\) | \(\Pi_{PUB}\) |
|----------|-------------|--------------|
| Zero‑day | \(R N_{ZD} - (C_{ZD}+C_{DEV})\) | — |
| Public   | \(R N_{PUB} - C_{PUB}\) | — |

Because *public* vulnerabilities can be exploited against a **much larger pool** (\(N_{PUB} \gg N_{ZD}\)) – many legacy devices are never patched – the term \(R N_{PUB}\) often dominates the relatively tiny \(C_{PUB}\). Conversely, the high upfront cost \(C_{ZD}+C_{DEV}\) can easily exceed the incremental gain \(R (N_{ZD}-N_{PUB})\).

For example, assume  

- \(R = 0.10\) USD per infected IoT device (e.g., for DDoS‑as‑a‑service)  
- \(N_{PUB}=10^6\) (easy to reach via Mirai‑type exploits) → revenue ≈ 100 k USD  
- \(C_{ZD}+C_{DEV}=50\) k USD (typical for a recent Android zero‑day)  
- \(N_{ZD}=10^4\) (targeted high‑value corporate endpoints) → revenue ≈ 1 k USD  

\[
\Pi_{PUB}=100\,\text{k} - 0 \approx 100\,\text{k} \quad\text{vs}\quad
\Pi_{ZD}=1\,\text{k} - 50\,\text{k} = -49\,\text{k}
\]

Thus the public‑exploits strategy yields a profit two orders of magnitude larger.

### When a zero‑day *might* be justified  

- **High‑value, low‑quantity targets:** When the attacker’s revenue model depends on accessing privileged data (ransomware, espionage) rather than sheer botnet size, the extra stealth can be worthwhile.  
- **Competitive advantage:** If a criminal group wants to be the *first* to weaponise a novel vulnerability (e.g., targeting a newly released operating system), paying a premium may be justified to secure market share.  
- **Avoiding patch‑driven decay:** In environments where patch management is rapid (e.g., large enterprises with automated update pipelines), a zero‑day may retain effectiveness longer than a public exploit that is quickly mitigated.

However, these cases represent *niche* scenarios. The typical botnet built for DDoS, credential‑stealing, or ransomware distribution thrives on quantity, low cost, and rapid infection—conditions best satisfied by publicly known vulnerabilities.

---

## Conclusion  

Overall, **using well‑known vulnerabilities is more cost‑effective for constructing a botnet**. The negligible acquisition cost, unlimited scalability, and immediate availability outweigh the temporary evasion benefit offered by expensive zero‑days, whose high price and limited applicability make them economically unattractive for mass‑infection campaigns. Zero‑days become attractive only when the adversary’s objective is high‑value, targeted intrusion rather than building a large, low‑cost botnet.
