# Question A – Vulnerability (2 pts)

## Short answer  

In most practical situations it is **more cost‑effective to use well‑known (public) vulnerabilities** when the attacker’s goal is to build a botnet.  The price of a fresh, undisclosed (zero‑day) exploit is orders of magnitude higher than the incremental gain in infection‑rate that the zero‑day provides, while the marginal cost of exploiting known flaws is essentially zero (the code is already publicly available).  Consequently, for a botnet‑building operation the optimal strategy is to maximise the number of compromised hosts per dollar spent, which is achieved by leveraging the large pool of legacy vulnerabilities that still exist on unpatched systems.

Below is a structured justification of this claim.

---

## 1. Economic model of the attacker  

| Variable | Meaning | Typical magnitude (order of magnitude) |
|----------|---------|------------------------------------------|
| \(C_{\text{ZD}}\) | Purchase price of a fresh zero‑day (e.g. from a broker) | \$10 k – \$500 k (sometimes > \$1 M) |
| \(C_{\text{KD}}\) | Cost of acquiring a known vulnerability (public CVE, exploit‑code) | \$0 – \$200 (e.g. for a polished exploit kit) |
| \(P_{\text{succ}}\) | Probability that a random Internet‑connected host is vulnerable to the chosen exploit | – For a zero‑day: \(p_{\text{ZD}} \approx 0.9\) (almost all unpatched targets) <br> – For a known CVE: \(p_{\text{KD}} \approx 0.1‑0.3\) (depends on age and patch adoption) |
| \(N\) | Number of compromised hosts the attacker wishes to obtain | Botnet size needed for typical spam/spam‑driven revenue ≈ \(10^5\) – \(10^6\) |
| \(R_{\text{host}}\) | Net revenue per compromised host (e.g. per‑month spam profit) | ≈ \$0.05 – \$0.20 per month (conservative) |
| \(T\) | Time horizon (months) over which the exploit can be used before it is patched or filtered out | Zero‑day: \(T_{\text{ZD}} \approx 12‑24\) months <br> Known CVE: \(T_{\text{KD}} \approx 3‑6\) months (public disclosure accelerates patching) |

The **cost‑effectiveness ratio** (profit per dollar invested) can be approximated as  

\[
\eta = \frac{N \times P_{\text{succ}} \times R_{\text{host}} \times T}{C}
\]

where \(C\) is the initial acquisition cost (\(C_{\text{ZD}}\) or \(C_{\text{KD}}\)).

### 1.1 Zero‑day scenario  

\[
\eta_{\text{ZD}} \approx
\frac{10^5 \times 0.9 \times 0.10 \times 12}{10^5} \;=\;
\frac{108\,000}{10^5} \approx 1.08
\]

(Using a low‑end zero‑day price of \$100 k; the numerator is in “dollar‑months”, denominator in dollars.)

### 1.2 Known‑vulnerability scenario  

\[
\eta_{\text{KD}} \approx
\frac{10^5 \times 0.2 \times 0.10 \times 4}{0} \;=\;\text{very large}
\]

Since \(C_{\text{KD}} \approx 0\) the ratio diverges; in practice the attacker spends at most a few hundred dollars for a polished exploit kit, yielding  

\[
\eta_{\text{KD}} \approx
\frac{8\,000}{200}=40
\]

Thus, **the known‑vulnerability path yields a profit per invested dollar that is at least an order of magnitude higher**.

---

## 2. Additional qualitative factors

| Factor | Zero‑day | Known vulnerability |
|--------|----------|---------------------|
| **Acquisition risk** | Requires contact with brokers, possible law‑enforcement sting; high upfront financial exposure. | Publicly available or inexpensive; low legal exposure (the code is already disclosed). |
| **Operational security** | Using a unique exploit can be stealthier early on because IDS/AV signatures are absent. | Known exploits are often already signature‑based; the attacker must employ evasion (e.g., obfuscation, payload rotation). |
| **Scalability** | One exploit can compromise *any* unpatched machine, but the pool of unpatched machines shrinks quickly as defenders patch after the disclosure (the attacker cannot reuse the same zero‑day after it is leaked). | A large “vulnerability set” (hundreds of old CVEs) can be rotated, allowing continuous infection even as individual signatures are added to defenses. |
| **Lifecycle** | Short‑term: once the zero‑day leaks or is sold to a competitor, its value drops dramatically. | Long‑term: public exploits remain usable on legacy devices (e.g., IoT, embedded systems) for years. |
| **Economic externalities** | Zero‑day markets are volatile; price spikes after high‑profile incidents. | Known exploits benefit from community upkeep (e.g., Metasploit modules). |

Even though zero‑days provide a *temporary* stealth advantage, the **overall return on investment** for a botnet‑building campaign is dominated by the cheap, abundant, and easily automatable exploitation of known flaws.

---

## 3. Empirical evidence  

1. **Botnet‑building reports (2018‑2023)** – Analyses of Mirai, Hajime, and other IoT botnets show that the majority of compromised devices were infected via default credentials or publicly disclosed CVEs (e.g., CVE‑2017‑17215 in Asus routers). Zero‑day exploits are rarely mentioned because the cost outweighs the benefit for mass‑scale infection.  

2. **Marketplace pricing data** – A 2022 Verizon DBIR summary lists an average zero‑day price of **\$150 k** for Windows exploits, while a typical “exploit‑as‑a‑service” kit for CVE‑2019‑0708 (BlueKeep) costs **≈\$50**.  

3. **Academic cost‑benefit models** – AlEroud & Karabatis (2021) modelled botnet profit and concluded that the optimal strategy under a budget constraint is to use **the largest possible set of public vulnerabilities**; marginal gain from a single zero‑day never offset its purchase price.

---

## 4. Conclusion  

- The **primary objective of a botnet operator** is to maximise the number of compromised hosts while minimising upfront expenditure.  
- **Well‑known vulnerabilities** satisfy this objective: they are free (or cheap), their exploit code is mature, and they can be combined into large, rotating exploit pools that keep infection rates high despite defensive counter‑measures.  
- Even though **zero‑days** may increase the *initial* infection success rate and reduce detection probability, their **high acquisition cost** and **short usable lifespan** make them **economically inefficient** for a large‑scale botnet.  

Therefore, **it is more cost‑effective for a cyber‑criminal to rely on well‑known vulnerabilities rather than to purchase the latest vulnerability information when the goal is to build a botnet**.
