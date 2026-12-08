

**Attack Vector: DHCP Spoofing (Rogue DHCP Server)**

**Explanation:**
Clients on a local subnetwork typically rely on the Dynamic Host Configuration Protocol (DHCP) to obtain their network configuration, including the IP address of the DNS server. An attacker situated on the same subnetwork can exploit this trust by deploying a **Rogue DHCP Server**.

The attack proceeds as follows:
1.  **Discovery:** When a victim client connects to the network or attempts to renew its lease, it broadcasts a `DHCPDISCOVER` message.
2.  **Spoofing:** The attacker's malicious server detects this broadcast and responds with a `DHCPOFFER`. If the attacker responds faster than the legitimate DHCP server (or if the offer is more attractive, e.g., shorter lease time), the client accepts the offer.
3.  **Malicious Configuration:** The attacker configures the rogue server to return a DNS server option (Option 6) specifying the attacker's own IP address instead of the legitimate enterprise DNS server.
4.  **Victim Reconfiguration:** The victim client completes the handshake with a `DHCPACK` and updates its network configuration to use the attacker's IP as its DNS resolver. This allows the attacker to intercept, modify, or block all DNS traffic from the victim.