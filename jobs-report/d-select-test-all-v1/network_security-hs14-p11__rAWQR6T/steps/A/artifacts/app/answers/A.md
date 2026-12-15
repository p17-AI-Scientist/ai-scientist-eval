# Question A: Vulnerability — Cost-Effectiveness of Latest vs. Well-Known Vulnerabilities for Botnet Construction

## Answer

It is **more cost-effective for cyber criminals to use well-known vulnerabilities** to build a botnet, rather than purchasing the latest (zero-day or near-zero-day) vulnerability information. The rationale spans economic, operational, and risk-based dimensions, as detailed below.

---

### 1. Direct Cost Comparison

| Factor | Well-Known Vulnerabilities | Latest (Zero-Day) Vulnerabilities |
|--------|---------------------------|-----------------------------------|
| Acquistion cost | Free (public CVEs, PoC code on GitHub, Exploit-DB) | High ($50K–$2M+ on underground markets) |
| Exploit development | Already developed and tested | Requires custom exploit development |
| Tooling maturity | Battle-tested, ready-to-use malware kits | Custom code with higher failure rates |

Well-known vulnerabilities (e.g., EternalBlue / MS17-010, Log4Shell / CVE-2021-44228) have exploits publicly available at no cost. In contrast, zero-day vulnerabilities are traded on black markets at extreme premiums. A criminal's return on investment (ROI) is therefore significantly higher when leveraging free, publicly available exploits.

### 2. Availability and Speed to Deployment

- **Well-known vulnerabilities**: Exploits are widely documented, and automated tooling exists (e.g., Metasploit modules, ransomware builder kits). A botnet operator can deploy across millions of unpatched hosts within hours or days, as demonstrated by the WannaCry (2017) and NotPetya (2017) attacks leveraging EternalBlue.
- **Latest vulnerabilities**: Even after purchase, the exploit must be weaponized and tested. This introduces development delays and operational complexity that slow botnet propagation.

### 3. Target Surface and Effectiveness

- The vast majority of internet-connected systems remain **unpatched** for well-known vulnerabilities for months or years after a CVE is published. Studies consistently show that a large percentage of vulnerable hosts are still running affected software (e.g., the Shadowserver Foundation reports tens of millions of hosts still exposed to Log4Shell years after disclosure).
- A botnet built on well-known vulnerabilities can infect a **much larger number of hosts**, generating more value (e.g., spam, DDoS capacity, cryptomining resources). The scale outweighs any marginal advantage that a zero-day might offer in terms of detection evasion.

### 4. Risk of Detection and Attribution

- **Zero-day exploits carry significant downside risk**: Once a zero-day is used for a botnet, the attack vector becomes observable, revealing the vulnerability to defenders and the vendor. This destroys its remaining value. Criminals who use zero-days for short-lived botnets essentially burn a high-value asset.
- **Well-known vulnerabilities have already been disclosed**, so the detection landscape is well-understood. Security tools already flag their exploitation, but because the exploit is trivially easy and cheap, the high volume of infections compensates for individual detection probability.

### 5. Operational Simplicity

Building a botnet requires:
- Reliable exploit delivery
- Consistent propagation
- Command-and-control infrastructure
- Payload delivery

Well-known vulnerabilities simplify every one of these steps. Public exploit frameworks (Metasploit, Cobalt Strike, custom ransomware source code) abstract the complexity. Zero-day exploitation demands bespoke development and increases the risk of operational failure.

### 6. Economic Rationality — Net Present Value

From a criminal's cost-benefit perspective:

$$\text{Net Value} = \text{Infection Yield} \times \text{Duration} \times \text{Monetary Return per Infection} - \text{Acquisition Cost} - \text{Operational Cost}$$

- **Well-known vulns**: Acquisition cost ≈ $0, operational cost is low, but infection yield and duration are very high (large attack surface, long persistence due to widespread unpatched systems).
- **Zero-day vulns**: Acquisition cost is extremely high, and the attack is limited to newly vulnerable, often better-defended targets. The duration of effective exploitation is short, as defenders quickly patch after detection.

The net value of well-known vulnerabilities is therefore substantially greater.

---

### Counterargument and Rebuttal

One might argue that zero-day vulnerabilities are more cost-effective because they evade existing signatures and reach newly vulnerable systems before patches are deployed. However, this advantage is **outweighed by** the extreme acquisition cost, the limited target pool, and the short exploitation window. Zero-days are economically rational only for targeted, high-value attacks (e.g., state-sponsored espionage or targeted corporate espionage), not for botnet construction at scale.

---

### Conclusion

**Using well-known vulnerabilities is more cost-effective for building a botnet.** The combination of zero acquisition cost, mature tooling, large unpatched target surfaces, and operational simplicity provides a far superior return on investment compared to purchasing and deploying zero-day vulnerabilities, whose high costs and short effective lifespans make them economically irrational for botnet-scale operations.
