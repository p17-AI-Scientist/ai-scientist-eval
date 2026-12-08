For building a **general-purpose botnet**, it is usually more cost-effective to exploit **well-known, already-public vulnerabilities** than to buy the latest vulnerability information.

1. **Cost of acquisition**
   - New vulnerability information—especially a reliable zero-day—is scarce and expensive. Prices can be very high, and the buyer may also need to pay for exploit development, testing, and integration.
   - Well-known vulnerabilities often have public proofs-of-concept, Metasploit modules, or commodity exploit kits. The marginal cost per infected host is therefore much lower.

2. **Scale and unpatched population**
   - A botnet does not need to compromise one specific high-value target; it needs many low-value hosts. Known vulnerabilities are sufficient because a large fraction of Internet-facing systems remain unpatched or misconfigured.
   - Scanning for many known vulnerabilities is cheap and parallelizable. Even a low success rate can yield many bots.

3. **Time-to-operate and exploit lifetime**
   - A zero-day is a perishable asset: once discovered or patched, its value drops sharply. The criminal must weaponize and monetize it quickly.
   - Known vulnerabilities can be reused for years against lagging systems. Their exploit code is already mature and reliable, reducing development risk.

4. **Detection and operational trade-offs**
   - Zero-days may be stealthier initially, but a botnet is inherently noisy: scanning, C2 traffic, and mass infection are detectable. Stealth is less valuable for commodity botnets than low cost and scale.
   - Known exploits may trigger IDS/IPS signatures, but criminals can tolerate higher detection if the cost per successful infection remains low and the pool of vulnerable hosts is large.

5. **Exception: targeted high-value operations**
   - If the goal is to compromise a specific hardened organization or high-value target, a fresh vulnerability may have positive ROI because known vulnerabilities are likely patched and targeted access is worth much more.
   - But for a broad botnet, this is not the normal case.

**Conclusion:** For a botnet, the expected cost per compromised host is generally lower using well-known vulnerabilities. Buying the latest vulnerability information is usually only cost-effective for targeted, high-value attacks where broad commodity exploitation is insufficient.
