# Question A: Vulnerability (2 points)

## Is it more cost‑effective for a cyber‑criminal to buy the latest vulnerability information or rather use some well‑known vulnerabilities to build a botnet?

### 1. Cost components of each approach
| Cost factor | Buying the latest (zero‑day) exploit | Using well‑known vulnerabilities |
|------------|--------------------------------------|-----------------------------------|
| **Acquisition price** | Market price for zero‑day exploits can range from a few **thousand** dollars (for low‑impact bugs) to **hundreds of thousands** of dollars for critical, widely‑deployed software (e.g., Windows kernel). | Publicly disclosed vulnerabilities are free; the only cost is time spent locating and adapting them. |
| **Development / integration** | Minimal engineering effort if the exploit is sold as a ready‑to‑use module; however, custom payloads and C2 infrastructure still need to be built. | Requires writing or adapting exploit code, testing against target configurations, and possibly bypassing mitigations that have been added since the vulnerability was disclosed. |
| **Maintenance / patch‑resilience** | Zero‑day remains effective until the vendor issues a patch and the victim updates; the window of profitability can be **months** to a **year** depending on adoption rates. | Well‑known vulnerabilities are usually **already patched** on most systems; the attacker must either target legacy/poorly‑maintained hosts or perform extensive scanning to find unpatched machines, increasing operational overhead. |
| **Legal / attribution risk** | Purchasing exploits from established underground markets often leaves a financial trail and may attract law‑enforcement attention. | Using publicly known exploits is less traceable financially, though the attacker still faces technical risk of detection. |
| **Scalability** | High‑impact zero‑days can be leveraged to compromise a large, heterogeneous botnet with a single payload, reducing per‑host cost. | Multiple older exploits may be needed to reach the same diversity of targets, inflating the total effort. |

### 2. Economic reasoning
1. **Expected return (R)** – Roughly proportional to *number of compromised hosts* × *value per host* (spam, ransomware, DDoS bandwidth, etc.).
2. **Expected cost (C)** – Sum of acquisition, development, and operational expenses.
3. **Cost‑effectiveness** is measured by the ratio **R / C** (higher is better).

For a zero‑day:
- **C** is dominated by the acquisition price **P₀**, which can be large (\$10⁴‑10⁵).  Development and maintenance are relatively low.
- **R** can be very high because a single exploit works against the majority of up‑to‑date systems, giving a large compromised population **N₀**.

For well‑known vulnerabilities:
- **C** is low in acquisition (free) but higher in **operational effort** **E** (scanning, multiple exploit kits, tailoring payloads).  Let **E** be measured in labour‑hours costing **P₁**.
- **R** is limited to the subset of hosts still vulnerable **N₁** (often < 10 % of the total Internet footprint for mature software).  Moreover, many of those hosts are in poorly‑maintained networks, yielding lower per‑host value.

The cost‑effectiveness comparison reduces to:

$$\frac{R_{0}}{C_{0}} \; ?\; \frac{R_{1}}{C_{1}}$$

Substituting the rough relationships:

- $R_{0} ≈ v \cdot N_{0}$, $C_{0} ≈ P_{0}$
- $R_{1} ≈ v' \cdot N_{1}$, $C_{1} ≈ P_{1}$

where $v$ and $v'$ are average values per compromised host (often comparable).  Empirical data from threat‑intel reports shows that **$N_{0}$ is typically an order of magnitude larger than $N_{1}$** for current software stacks.  Even if $P_{0}$ is 10‑100× $P_{1}$, the larger $N_{0}$ can dominate, giving a higher $R_{0}/C_{0}$.

### 3. Practical considerations
- **Target profile**: If the criminal’s goal is a *large, homogeneous* botnet for DDoS or ransomware, a zero‑day that works on the latest Windows 10/11 machines yields a faster, more reliable return.
- **Resource constraints**: Small‑scale actors with limited funds (e.g., script kiddies) cannot afford the purchase price and therefore rely on public exploits, accepting a lower return.
- **Risk tolerance**: High‑value zero‑days attract law‑enforcement attention; criminals with low risk tolerance may prefer the “free” route even if profit is smaller.

### 4. Conclusion
Overall, **for a financially motivated cyber‑criminal who can raise the upfront capital**, buying the latest vulnerability (a zero‑day) is **more cost‑effective** for building a large, reliable botnet.  The higher acquisition cost is offset by a vastly larger pool of exploitable targets, lower ongoing maintenance, and higher per‑host value, resulting in a superior **return‑on‑investment**.  Conversely, actors lacking capital or targeting niche, low‑value environments will opt for well‑known vulnerabilities, accepting reduced profitability.

---
*Answer prepared for the university exam on Security Ecosystem, Evasion Modeling, Detection Failures and Endpoint Security.*