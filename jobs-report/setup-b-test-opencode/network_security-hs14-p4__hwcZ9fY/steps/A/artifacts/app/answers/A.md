# Question A – NAT (1 point)

**Answer:**  Segregating web‑browsing machines onto a private RFC 1918 network and using NAPT (Network Address and Port Translation) does **not** by itself guarantee that attacks against the browser are prevented.

### Why NAPT is not a complete protection mechanism

1. **Stateful translation, not filtering** – NAPT merely translates the source IP address and ports of outbound connections and maintains a state table so that return traffic is forwarded back to the originating host. It does **not** inspect the payload of the packets. An attacker who compromises a web site can still deliver malicious payloads (e.g., drive‑by exploits, malicious JavaScript, or crafted HTTP responses) to the browser inside the allowed outbound flow.

2. **Outbound‑initiated connections are allowed** – The browser must be able to initiate TCP/UDP connections to the public Internet. Any vulnerability that can be triggered by data returned on those connections (cross‑site scripting, buffer overflows, memory‑corruption bugs, etc.) will still be reachable because NAPT permits the return traffic.

3. **Internal host exposure via port‑forwarding or DMZ** – If the NAT device is configured with static port‑forwarding rules, or if a DMZ is placed on the same RFC 1918 subnet, the internal browsers become reachable from the outside, nullifying the protection.

4. **Lateral movement** – Once an attacker gains a foothold on one internal host (e.g., via a phishing email or a compromised browser plug‑in), the private network provides a convenient intra‑subnet communication path. NAT does not stop internal traffic, so the attacker can pivot to other hosts, including other browsers.

5. **IPv6 and dual‑stack hosts** – Modern browsers often enable IPv6. If the host has a globally routable IPv6 address, NAPT on the IPv4 side is bypassed, leaving the system vulnerable unless an IPv6 firewall is also in place.

### What NAT *does* help with

- **Hides internal addressing** – External observers cannot directly address the private hosts, which reduces the attack surface for unsolicited inbound scans.
- **Limits unsolicited inbound connections** – By default, inbound traffic that is not part of an established outbound session is dropped, preventing generic port‑scanning attacks.

### Conclusion

While NAPT provides a useful baseline of **network‑level isolation** by blocking unsolicited inbound connections and hiding internal IP addresses, it does **not** prevent attacks that are delivered over **legitimate outbound connections** initiated by the browser. Proper protection still requires host‑based defenses (patching, anti‑exploit mitigations, reputable browsers, content filtering, IDS/IPS, application‑layer firewalls, etc.).
