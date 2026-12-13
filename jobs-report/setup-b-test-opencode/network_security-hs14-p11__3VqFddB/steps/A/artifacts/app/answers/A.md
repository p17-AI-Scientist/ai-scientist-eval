# Question A — Vulnerability: Cost-Effectiveness for Botnet Construction

## Short Answer

It is **more cost-effective** for a cyber criminal to use **well-known vulnerabilities** rather than to purchase the latest (zero-day or near-zero-day) vulnerability information when the objective is to build a botnet.

## Rigorous Reasoning

### 1. Economic Cost Comparison

The total cost of acquiring an attack vector comprises *direct cost* and *indirect cost*:

- **Known vulnerabilities:** Exploit code is freely available (e.g., from Exploit-DB, Metasploit, GitHub) or can be obtained from underground forums at negligible cost ($0–$500). Patch availability is public, so the criminal can identify vulnerable targets through mass scanning without purchasing vulnerability intelligence.
- **Zero-day vulnerabilities:** On the underground market, zero-day exploits typically cost from a few thousand dollars (for lower-impact bugs) to **hundreds of thousands or millions** (for high-value chain exploits, e.g., browser or kernel primitives). Additionally, the criminal incurs the cost of understanding and maintaining the exploit, which requires specialized reverse-engineering expertise (opportunity cost).

**Cost ratio:** Well-known vulnerabilities are effectively free or orders of magnitude cheaper than zero-day purchases. For a botnet—which targets *volume* of infected nodes—low per-attack cost is essential.

### 2. Targetable Population and Attack Surface

- **Known vulnerabilities:** By the time a CVE receives CVSS ≥ 7.0 and becomes public (or is added to NVD), the patched version is rarely deployed uniformly. Empirical studies (e.g., by the University of Washington and Cisco Talos) show that **majority of vulnerable installations remain unpatched for months to years**. A vulnerability like EternalBlue (MS17-010) or Log4Shell (CVE-2021-44228) has *millions* of exploitable targets.
- **Zero-day vulnerabilities:** Zero-days tend to have a **smaller target population** because (a) the targeted software is often more niche, (b) attackers use targeted campaigns rather than broad propagation, and (c) once a zero-day is leveraged, it is typically reported and patched rapidly, shrinking the window of opportunity.

For a botnet, the **addressable target population** directly translates to potential bot recruitment. Known vulnerabilities offer a vastly larger attack surface.

### 3. Detection Risk and Defensive Awareness

- **Known vulnerabilities:** While defensive signatures exist for *some* well-known exploits (e.g., Snort rules for EternalBlue), many botnets succeed precisely because the rate of infection outpaces patch deployment. Automated scanners (Shodan, Censys) allow the criminal to **efficiently discover vulnerable hosts at scale**.
- **Zero-day vulnerabilities:** Zero-days do evade signature-based detection, which is an advantage. However, **botnets rely on mass automation and reliability**. Zero-day exploits are often fragile, context-dependent, and difficult to weaponize at scale. A single unexpected system configuration can break a zero-day exploit chain, causing high failure rates in mass infection campaigns.

The trade-off is between *stealth* (zero-day) and *scale* (known). Botnets are not stealthy operations—they are noisy, and their success hinges on infection rate, not evasion.

### 4. Operational Complexity and Skill Threshold

Building a botnet requires:

1. **Exploit development or acquisition.**
2. **Payload delivery infrastructure** (C2 servers, domain generation algorithms, etc.).
3. **Persistence mechanisms.**
4. **Anti-analysis measures** (obfuscation, packing).

Known vulnerabilities come with **mature, battle-tested exploit code** (e.g., Metasploit modules) and extensive documentation, drastically reducing the skill required. A low-skill operator can launch a large-scale botnet using publicly available tools like EternalBlue scanners or the WannaCry derivative tools.

Zero-day exploitation demands **advanced reverse-engineering skills** to write stable exploit code—a scarce and expensive resource. The barrier to entry is significantly higher.

### 5. Return on Investment (ROI) for the Botnet Operator

The primary economic motive for botnets is:

- **DDoS-for-hire services** (low-value, high-volume).
- **Spam/phishing distribution** (moderate value).
- **Cryptomining** (low value per node).
- **Data exfiltration / ransomware propagation** (high value per node).

For DDoS, spam, and cryptomining—which constitute the **majority of botnet economic activity**—the revenue per node is low (cents to a few dollars per month). This means the botnet must consist of **hundreds of thousands to millions of nodes** to be profitable. Only well-known vulnerabilities can achieve such scale economically.

Even for high-value targets like ransomware, the **worm-like propagation** model (WannaCry, NotPetya) historically relied on *known* vulnerabilities (EternalBlue), not zero-days, precisely because of the infection velocity and scale advantage.

### 6. Risk-Reward Analysis for the Criminal

| Factor | Known Vulnerability | Zero-Day |
|---|---|---|
| Direct cost | $0–$500 | $1,000–$1,000,000+ |
| Skill required | Low–Medium | High |
| Scale potential | Millions of targets | Hundreds–thousands |
| Detection evasion | Moderate | High |
| Time to exploit | Immediate | Development time |
| Profit potential (botnet) | High (volume-driven) | Medium (targeted, low volume) |

The **expected value** $EV$ of an attack is roughly:

$$EV = P_{\text{success}} \times R_{\text{per\_node}} \times N_{\text{targets}} - C_{\text{acquisition}} - C_{\text{operation}}$$

For botnets, $N_{\text{targets}}$ is the dominant term. Known vulnerabilities maximize $N_{\text{targets}}$ while keeping $C_{\text{acquisition}}$ minimal, yielding a significantly higher $EV$ for volume-based botnet operations.

### 7. Caveats and Edge Cases

Zero-day vulnerabilities *can* be more cost-effective in specific scenarios:

- **Targeted botnet recruitment** against a high-value entity (e.g., compromising a specific government or corporate network).
- **Lateral movement** inside a network where known-vulnerability exploits have been patched.
- **Supply-chain attacks** where one compromised system yields access to many downstream targets (e.g., compromising a software update server).

However, these scenarios do not constitute the typical "build a botnet" objective, which is inherently about **mass, indiscriminate infection**.

## Conclusion

For the specific objective of **building a botnet**, well-known vulnerabilities are demonstrably more cost-effective because they offer **near-zero acquisition cost, massive target populations, low operational skill requirements, and proven scalability**. The fundamental economics of botnet operations are volume-driven, and zero-day exploits—while valuable for targeted espionage, high-value APT campaigns, or precise lateral movement—are economically unjustifiable for mass botnet construction.
