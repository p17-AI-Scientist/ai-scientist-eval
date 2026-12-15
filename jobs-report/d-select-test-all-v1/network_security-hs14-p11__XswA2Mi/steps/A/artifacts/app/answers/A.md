# Question A: Vulnerability (2 points)

**Is it more cost‑effective for a cyber‑criminal to buy the latest vulnerability information or rather use some well‑known vulnerabilities to build a botnet? Explain your answer.**

---

## Short answer
It is generally more cost‑effective to rely on well‑known, publicly disclosed vulnerabilities when building a botnet, provided that a non‑trivial fraction of the target population is still unpatched.  Buying a fresh *zero‑day* exploit incurs a high upfront price, a limited useful lifetime, and a higher chance of detection, whereas re‑using known flaws has negligible direct acquisition cost, a much larger pool of vulnerable hosts, and lower operational risk.

---

## Detailed reasoning

### 1. Economic factors
| Factor | Buying the latest vulnerability (zero‑day) | Re‑using well‑known vulnerabilities |
|--------|--------------------------------------------|-------------------------------------|
| **Acquisition cost** | $10 k – $500 k (or more) depending on exploit sophistication, target software, and market demand. | $0 – the exploit code is publicly available (e.g., Metasploit modules, open‑source botnets). |
| **Development / integration cost** | Often requires custom payload engineering, testing on the specific target, and a bespoke command‑and‑control (C2) infrastructure. | Mature, open‑source toolchains exist (e.g., Mirai, EternalBlue‑based scanners). Minimal development effort. |
| **Time‑to‑market** | Weeks to months to negotiate purchase, obtain the exploit, and test it. | Immediate – a script can be assembled and launched within hours. |
| **Lifetime of the exploit** | Short‑lived: vendors typically release patches within days to weeks after disclosure, causing the exploit’s value to decay rapidly. | Long‑lived: many organisations keep legacy software for years; public exploits can stay effective for months or even years. |
| **Detection risk** | High: novel behaviour is likely to be flagged by IDS/IPS signatures and behavioural analytics. | Lower: signatures for well‑known exploits already exist, and many security products have rules to block them, but the traffic pattern is familiar and often blended with background noise. |

### 2. Operational considerations
1. **Target surface** – A botnet’s size is proportional to the number of vulnerable hosts. Well‑known vulnerabilities such as CVE‑2017‑0144 (EternalBlue) or default credentials on IoT devices affect millions, giving a massive attack surface without extra cost.
2. **Scalability** – Zero‑day exploits are typically designed for a specific vendor/version combo; scaling them to millions of hosts would require multiple purchases or extensive adaptation. Public exploits are already generic and can be reused across many targets.
3. **Risk vs. reward** – The profit from a botnet (e.g., ransomware, DDoS‑as‑a‑service) is realized after infection. Paying a large sum for a zero‑day must be justified by a proportionally higher payoff. In most cases the incremental gain over a well‑known exploit is insufficient to cover the purchase price.

### 3. Market dynamics
* The underground market treats zero‑days as a scarce commodity; price reflects rarity and exclusivity.
* Well‑known exploits are abundant, and many tools circulate freely. The marginal cost for an attacker is essentially zero, making them attractive for low‑budget operations.

### 4. Example scenarios
- **Ransomware‑as‑a‑service** often bundles a zero‑day to gain an initial foothold, then pivots to widely‑known exploits for lateral movement. The zero‑day is a premium “entry ticket”, but the bulk of the infection chain relies on cheap, known flaws.
- **IoT botnets** such as Mirai never purchased zero‑days; they scanned the Internet for default credentials, a completely free vector, and still amassed > 1 million devices.

## Conclusion
When the attacker’s goal is to build a large botnet, the economics overwhelmingly favour using well‑known vulnerabilities. The zero‑day route is only justified when the attacker needs exclusive access to a high‑value target or when the target environment is fully patched against public exploits. In typical botnet‑building scenarios, the negligible acquisition cost, large vulnerable population, and longer useful life of known flaws make them the more cost‑effective choice.
