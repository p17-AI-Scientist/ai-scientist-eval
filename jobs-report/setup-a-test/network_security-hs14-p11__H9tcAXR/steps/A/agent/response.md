

**Direct Answer:** It is significantly more cost-effective for a cybercriminal to use well-known vulnerabilities to build a botnet rather than purchasing the latest (zero-day) vulnerability information.

**Rigorous Reasoning:**

1. **Economic Cost of Acquisition & Development**
   - *Latest/Zero-Day Vulnerabilities:* Acquiring or developing a functional zero-day exploit requires substantial financial and technical investment. Commercial exploit marketplaces and broker networks routinely price undisclosed vulnerabilities in the range of \$50,000 to over \$1,000,000 depending on the target OS, architecture, and patch status. Additionally, the development cycle for reliable exploit code requires advanced reverse engineering, which further inflates operational costs.
   - *Well-Known Vulnerabilities:* The acquisition cost is effectively zero. Public exploit repositories, open-source toolkits (e.g., Metasploit), and automated scanning frameworks provide mature, tested exploit code. The primary expense shifts from R&D to deployment, which scales linearly with minimal marginal cost.

2. **Target Population & Exploitation Success Rate**
   - Botnet construction is fundamentally a volume-driven operation. Well-known vulnerabilities persist across massive populations of legacy systems, misconfigured servers, and IoT/embedded devices where patch management is slow, fragmented, or nonexistent. This ensures a high exploitation success rate per scanning pass.
   - Zero-day information is most effective against well-maintained, high-value enterprise environments. However, these same environments typically employ robust perimeter defenses, endpoint detection and response (EDR), network segmentation, and rapid vulnerability management, severely limiting the exploitable surface for mass recruitment.

3. **Detection Probability vs. Economic Scale**
   - While well-known vulnerabilities trigger higher detection rates (static signatures, known CVE-based mitigations, behavioral heuristics), botnet economics rely on brute-scale automation. Attackers offset lower individual success rates with high-volume scanning and rapid payload iteration. The marginal cost of an additional infection attempt is near zero, preserving a positive return on investment (ROI) even when a significant portion of probes are detected or blocked.
   - Zero-days offer superior initial evasion, but this advantage degrades rapidly once vendor patches are deployed or threat intelligence updates propagate. The high upfront capital cannot be amortized across enough successful infections to justify its use for botnet construction. Zero-days remain economically rational only for targeted campaigns (e.g., APTs, high-value ransomware, espionage) where precision and access value outweigh scale.

4. **Operational Friction & Maintenance Overhead**
   - A functional botnet requires stable Command & Control (C2) channels and persistent compromise. Well-known vulnerabilities are typically tied to widely deployed protocols, operating systems, and services, ensuring long-term compatibility and predictable C2 behavior.
   - Relying on zero-days introduces structural fragility: once disclosed, rapid patching eliminates the attack vector, and exploit code often requires constant reengineering to bypass updated kernel mitigations (ASLR, DEP, control-flow enforcement). This maintenance burden severely reduces cost-effectiveness for a botnet, which depends on low-overhead, long-lived node management.

**Conclusion:**
From a cybersecurity economics and operational perspective, building a botnet prioritizes scale, automation, and low marginal costs over evasion sophistication. Well-known vulnerabilities minimize upfront capital expenditure, maximize targetable device density, and align with highly scalable exploitation frameworks. While they face higher detection probabilities, the economic gains from mass compromise far outweigh the costs, making them strictly more cost-effective than purchasing high-priced zero-day vulnerability information, which remains reserved for targeted, high-value breaches rather than broad botnet proliferation.