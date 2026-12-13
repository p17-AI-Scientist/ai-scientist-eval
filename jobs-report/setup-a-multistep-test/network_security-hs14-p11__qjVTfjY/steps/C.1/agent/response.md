

# Question C.1: Full Disclosure of a Customized Software Vulnerability

**Will full disclosure help?**
Full disclosure can potentially help in the specific context of forcing a hesitant vendor to act, but it introduces severe operational and security risks that often outweigh the benefits, especially for a customized business-critical application. Therefore, while it acts as a pressure tactic, it is generally not a recommended primary strategy for an Information Security Officer at a bank.

**Reasoning:**

1. **Pressure on the Vendor (The Potential Benefit):**
   Full disclosure involves making the vulnerability details public, including technical descriptions and often Proof-of-Concept (PoC) code. For a vendor, public disclosure carries significant reputational damage and potential legal liability. If the vendor is hesitant to fix a known critical flaw, the threat of public exposure can force their internal security and development teams to prioritize the patch to avoid losing future contracts or facing regulatory scrutiny. In this narrow sense, it "helps" by breaking vendor inertia and forcing accountability.

2. **Increased Exposure to Malicious Actors (The Primary Risk):**
   The most significant drawback is that full disclosure arms *all* threat actors, including criminal botnets, script kiddies, and state-sponsored hackers, with the exact knowledge needed to exploit the system. Since the vulnerability is critical and currently unpatched, the bank becomes highly susceptible to a breach. In the banking sector, where data confidentiality, integrity, and availability are paramount, the risk of financial loss, regulatory fines, and loss of customer trust from a proactive exploit often far exceeds the benefit of pressuring the vendor.

3. **Limitations of Customized Software:**
   The application is described as "customized." This implies a limited user base and potentially niche architecture. Unlike mainstream commercial software, a vulnerability in a custom app may not attract immediate attention from the broader security community. Consequently, there will likely be no third-party workarounds, mitigation scripts, or community-developed fixes available to protect the bank in the interim period before the vendor releases a patch.

4. **Vendor Relationship and Support:**
   Full disclosure can irreparably damage the relationship with the contractor. The vendor may respond defensively, blaming the bank for exposing the flaw prematurely, or they may threaten to terminate support agreements. For a bank relying on this customized business-critical application, losing vendor support during a crisis is an unacceptable operational risk. Furthermore, exposing the vendor publicly may lead them to remove any temporary mitigations or hotfixes they had internally developed but not yet released.

**Conclusion:**
While full disclosure can theoretically compel a vendor to fix a vulnerability by leveraging reputational pressure, it is a high-risk strategy. For a Swiss bank, the immediate threat of exploitation and the lack of community mitigations for custom software make full disclosure a dangerous last resort. A more appropriate course of action would be to leverage contractual obligations, engage legal counsel, or temporarily isolate the application from the network until a patch is provided, rather than risking public exposure.