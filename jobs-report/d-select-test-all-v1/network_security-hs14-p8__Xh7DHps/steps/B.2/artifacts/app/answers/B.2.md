# B.2 — Trick Clients into Using a Malicious DNS Server (Same Subnetwork)

## Attack Vector: DNS Cache Poisoning via Forged DNS Responses (often combined with ARP Spoofing)

### Explanation

Clients on the same subnetwork as the attacking host can be tricked into using a malicious DNS server through **DNS cache poisoning** (also called DNS spoofing). This attack exploits the fact that DNS over UDP is connectionless, stateless, and — without DNSSEC — provides no built-in cryptographic authentication of responses. The attack proceeds as follows:

1. **Positioning / ARP Spoofing**: The attacker, on the same Layer 2 subnetwork, may first perform an **ARP spoofing** (ARP poisoning) attack to associate their own MAC address with the IP address of the legitimate default gateway or local DNS resolver. This allows the attacker to intercept DNS queries from victim clients.

2. **Observation**: The attacker monitors local traffic for DNS queries. When a victim client sends a DNS `A` (or `AAAA`, `MX`, etc.) query for a domain (e.g., `www.example.com`), the attacker notes the query's **transaction ID**, **source IP**, **source port**, and the **queried domain name**.

3. **Forgery and Injection**: Before the legitimate DNS server can reply, the attacker sends a **crafted, forged DNS response** back to the victim client. This forged response must include:
   - The correct **transaction ID** matching the query.
   - The correct **source and destination IP addresses and ports**.
   - An **answer record** that maps the queried domain name to a malicious IP address controlled by the attacker.
   - If the attacker is spoofing the legitimate DNS server, they may also need to match the expected **Recursion Desired (RD)** and **Authoritative Answer (AA)** flags.

4. **Cache Poisoning**: If the forged response arrives at the victim client (or their local DNS resolver) before the legitimate response, it is accepted as valid. The victim's DNS cache is then poisoned: all future queries for that domain — or for any other domains the attacker also cached — will resolve to the attacker's malicious IP addresses.

5. **Exploitation**: Once the victim resolves a trusted domain to a malicious IP, the attacker can:
   - Serve a **phishing website** that impersonates the legitimate service.
   - Perform **man-in-the-middle** attacks, intercepting and modifying traffic.
   - Deliver **malware** or exploit kit content.

### Why This Works on the Same Subnetwork

The same-subnetwork proximity is critical because:

- **Low latency for forged responses**: The attacker's forged packet has minimal propagation delay compared to the legitimate DNS response traversing the wider internet, increasing the odds that the forged response arrives first.
- **Packet visibility**: Being on the same Layer 2 network enables the attacker to passively monitor all traffic (especially on unsecured Wi-Fi) or actively intercept it via ARP spoofing.
- **UDP is connectionless and stateless**: DNS does not use a handshake protocol; there is no way for the receiver to verify that the sender is genuinely authorized, aside from checking the source IP (which can be spoofed) and the transaction ID.
- **Predictable or brute-forceable transaction IDs**: Traditional DNS uses a 16-bit transaction ID space, which provides only 65,536 possible values. An attacker can attempt to guess the correct ID by flooding the victim with forged responses containing many different IDs (a **brute-force DNS cache poisoning attack**). While modern resolvers use randomized query IDs and ports (making this harder), the attack remains feasible in local networks with high packet delivery rates.

### Mitigations (context)

- **DNSSEC**: Cryptographically signs DNS responses, making forged responses detectable and rejectable.
- **DNS over TLS (DoT) / DNS over HTTPS (DoH)**: Encrypt DNS traffic, preventing eavesdropping and injection on the local network path.
- **Port randomization and ID randomization**: Increases the difficulty of guessing the correct transaction parameters.
- **Network segmentation and monitoring**: Prevents an untrusted host from freely injecting packets into the subnet.

### Conclusion

By exploiting the unauthenticated, connectionless nature of DNS, an attacker on the same subnetwork can inject forged DNS responses that poison the victim's DNS cache, redirecting them to malicious servers under the attacker's control. DNS cache poisoning via forged responses — often augmented with ARP spoofing for traffic interception — is the canonical attack vector for this scenario.
