# Question A: Vulnerability (2 points)

## Answer

When a cyber‑criminal decides how to obtain a foothold for building a botnet, the choice between **purchasing the latest vulnerability information** (often referred to as a “zero‑day” or “n‑day” exploit) and **re‑using well‑known, publicly disclosed vulnerabilities** can be analysed from a cost‑effectiveness perspective by examining three dimensions:

1. **Acquisition cost**
2. **Operational success probability**
3. **Long‑term maintenance and detection risk**

---

### 1. Acquisition cost
| Source | Typical price range* | Reason for price | Impact on cost‑effectiveness |
|--------|---------------------|------------------|------------------------------|
| **Zero‑day exploit** (undisclosed) | $10 k – $500 k (sometimes > $1 M) | Rarity, high market demand, developer effort, exclusive use | Very high upfront cost; the cost must be amortised over many successful infections. |
| **n‑day exploit (recently disclosed)** | $1 k – $10 k | Still valuable for a short window before patches are widely applied. | Moderate cost; useful only for a limited time window. |
| **Well‑known vulnerability** (e.g., CVE‑2017‑0144 – “EternalBlue”, CVE‑2014‑0160 – “Heartbleed”) | $0 – negligible (publicly documented) | Free information; exploit code is widely available in open‑source repos, forums, or as part of existing malware kits. | Minimal acquisition cost; the only expense is time spent integrating the exploit. |

> *Prices are derived from public market reports and underground vendor listings; exact numbers vary.

### 2. Operational success probability
- **Zero‑day**: By definition, the target environment has **no patch** and typically **no detection signatures**. The probability of a successful compromise, \(p_{zd}\), can be close to 1 (e.g., 0.8‑0.95) for the targeted software stack.
- **Recent n‑day**: After public disclosure, many organisations apply patches quickly. The success probability, \(p_{nd}\), decays over time: \(p_{nd}(t) = p_0 e^{-\lambda t}\), where \(\lambda\) reflects patch adoption speed. Within a few weeks \(p_{nd}\) may drop below 0.2.
- **Well‑known vulnerability**: Most modern systems have already been patched, especially for high‑profile bugs. The success probability, \(p_{wk}\), is typically low (0.01‑0.05) **unless** the attacker deliberately selects **unpatched or legacy devices** (e.g., IoT, SCADA, or outdated Windows XP machines). In that niche, \(p_{wk}\) can be comparable to \(p_{nd}\) for the same time window.

### 3. Maintenance and detection risk
| Factor | Zero‑day | Recent n‑day | Well‑known |
|--------|----------|--------------|-----------|
| **Signature‑based detection** | None initially; signatures appear **after** the exploit leaks. | Signatures appear **quickly** (days to weeks). | Signatures are **already present** in most AV/EDR products. |
| **Behaviour‑based detection** (e.g., sandbox, anomaly) | May be unknown; higher evasion. | Often known patterns exist after public analysis. | Well‑studied payloads; many behavioural rules trigger. |
| **Patch management pressure** | No pressure – the target never had a patch. | Rapid patch cycle reduces viable victim pool. | Only unpatched/legacy systems remain; attacker must maintain a “hunt‑for‑old‑hosts” capability. |

---

## Reasoned conclusion

### Cost‑effectiveness formula
A simple way to compare the options is to calculate the **expected net gain** per dollar spent:

\[ \text{EC} = \frac{\text{Expected profit per infection} \times \text{Success probability}}{\text{Acquisition cost}} \]

Assuming the profit per compromised bot (e.g., rental fee, DDoS bandwidth, credential theft) is roughly constant across exploit types, the dominant factors become **success probability** and **acquisition cost**.

- **Zero‑day**: High \(p_{zd}\) but huge cost → \(EC_{zd}\) is modest unless the attacker can compromise *thousands* of high‑value targets quickly.
- **Recent n‑day**: Moderate \(p_{nd}\) and modest cost → \(EC_{nd}\) can be higher than zero‑day for a short campaign, but degrades fast as patches spread.
- **Well‑known**: Low \(p_{wk}\) but almost zero cost → \(EC_{wk}\) can **exceed** the others **if the attacker focuses on a niche of unpatched/legacy devices** (e.g., a botnet of IoT routers that never receive updates). The overhead is limited to scanning for such devices, which is cheap.

### Practical observations from the literature
- Large‑scale IoT botnets (e.g., Mirai, Gafgyt) relied exclusively on **default credentials** and **old, unpatched services**; they achieved millions of bots with essentially *no* exploit‑purchase cost.
- State‑sponsored or financially‑driven groups invest in zero‑days only when the *target* is high‑value (e.g., espionage, ransomware against large enterprises). The ROI is justified by the *value per compromised host*, not by sheer bot count.
- Commercial exploit‑as‑a‑service platforms often offer cheap **bundle** of older exploits precisely because the market for cheap botnets values *quantity* over *quality*.

---

## Final answer

> **It is generally more cost‑effective for a cyber‑criminal who wants to build a botnet to use well‑known, publicly disclosed vulnerabilities (or even no‑vulnerability methods such as default credential attacks) rather than buying the latest vulnerability information.**
>
> The reasoning is:
> 1. **Acquisition cost** for well‑known exploits is essentially zero, while zero‑days cost tens to hundreds of thousands of dollars.
> 2. **Success probability** for well‑known exploits is low on patched systems, but a botnet can be built by targeting unpatched/legacy devices where the probability is acceptable. The large pool of such devices makes the low per‑host success rate acceptable.
> 3. **Detection risk** is higher for known exploits, yet botnet operators mitigate this by using fast‑propagating malware that evades signatures through polymorphism, or by focusing on devices that lack any modern endpoint security.
> 4. The **expected net gain per dollar** (EC) is highest when the upfront cost is negligible and the attacker can scale to millions of cheap targets.
>
> Buying the latest vulnerability information is only justified when the attacker needs *high‑value, low‑volume* compromises (e.g., targeting specific enterprises, espionage, or ransomware against large corporations) where the premium price can be amortised over the high profit per host.
>
> Consequently, for the typical goal of building a large botnet, well‑known vulnerabilities and low‑cost attack vectors dominate the cost‑effectiveness calculus.

---

*Prepared for the University Network Security exam – “Security Ecosystem, Evasion Modeling, Detections Failures and Endpoint Security”.*
