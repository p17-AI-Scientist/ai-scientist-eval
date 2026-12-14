# DNS Security — Question B.2

## Attack Vector: DHCP Spoofing with a Rogue DHCP Server

### Explanation

A client belonging to the same subnet as the attacking host can be tricked into using a malicious DNS server through **DHCP spoofing** (also called a rogue DHCP server attack).

**Mechanism:**

An attacker on the same local subnetwork sets up a rogue DHCP server on their machine. When a client on that subnet boots up or requests a network lease (e.g., after reconnecting to Wi-Fi), it broadcasts a **DHCP Discover** message on the LAN to locate DHCP servers. A legitimate DHCP server on the network responds with a **DHCP Offer** containing an IP address lease along with configuration parameters — including **Option 6 (DNS Server)**, which specifies the IP address of the DNS resolver the client should use.

The attacker's rogue DHCP server also responds to the same DHCP Discover broadcast, sending a **DHCP Offer** that includes the attacker's own IP address as the DNS server in Option 6. Depending on the client's DHCP implementation, one of several scenarios occurs:

- The client accepts the **first offer received** (often the rogue server's, since it is physically on the same LAN and introduces less latency than the legitimate DHCP server).
- The attacker's offer is perceived as more favourable (e.g., shorter lease time, additional options, or simply arriving first in the race condition), leading the client to proceed with the **DHCP Request** and **DHCP ACK** handshake with the rogue server.

Once the DHCP handshake is complete, the client configures its network stack to use the malicious DNS server IP provided by the rogue DHCP server. All subsequent DNS queries are sent directly to the attacker's machine instead of the enterprise's legitimate resolver.

**Why this attack succeeds:**

- The DHCP protocol is entirely **stateless and unauthenticated** — there is no cryptographic mechanism to verify that a DHCP offer comes from a legitimate server. Clients must blindly trust whatever offer they receive.
- The rogue DHCP server and the victim client share the **same broadcast domain**, so the attacker can intercept DHCP Discover broadcasts and respond with arbitrary DNS server addresses.

**Impact:**

The attacker's malicious DNS server can perform DNS cache poisoning, redirect traffic to phishing sites, block access to security-related domains (e.g., malware blacklists, certificate revocation servers), or intercept and log all DNS queries. Because the client believes it is using a legitimately-provided DNS configuration, the user is unaware of the compromise.

**Mitigation:**

- Deploy **DHCP snooping** on managed switches to only allow DHCP responses (Offer, ACK, NAK) from ports connected to trusted DHCP servers, silently discarding rogue offers from untrusted ports.
- Use **802.1X port-based network access control (NAC)** so that only authenticated and authorized devices can connect to the network.
- Where possible, use **static DNS configurations** for critical hosts.
- Use **DNSSEC** and **DoH/DoT** to provide some resilience even if the DNS server itself is compromised, though this does not fully prevent the redirection.
