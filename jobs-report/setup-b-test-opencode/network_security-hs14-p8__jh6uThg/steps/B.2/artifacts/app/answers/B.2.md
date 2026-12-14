# Question B.2 – Tricking Local Clients to Use a Malicious DNS Server

## Attack Vector: Rogue DHCP Server (DHCP Spoofing)

### Scenario
- The attacker is located on the same Layer‑2 broadcast domain (e.g., the same Ethernet LAN or Wi‑Fi subnet) as the victim clients.
- The legitimate network already runs a DHCP server that assigns IP configuration, including the address of the authorized recursive DNS resolver.
- The attacker connects a host (or a low‑cost device such as a Raspberry Pi) to the LAN and runs a **rogue DHCP server** that advertises its own IP address as the DNS server.

### Step‑by‑Step Mechanics
1. **DHCP Discovery** – When a client boots or renews its lease, it broadcasts a `DHCPDISCOVER` message.
2. **Rogue Offer** – The attacker’s rogue DHCP service receives the broadcast and immediately replies with a `DHCPOFFER` that contains:
   - A valid (or plausible) IP address for the client.
   - The attacker‑controlled DNS server’s IP in the **Domain Name Server** option (Option 6).
   - Potentially a shorter lease time to increase the chance of re‑offer.
3. **Client Acceptance** – Most operating systems accept the **first** offer they receive. Because the rogue server is on the same segment and typically responds faster than the legitimate server, the victim client accepts the malicious offer and configures its network stack accordingly.
4. **Malicious DNS Resolution** – All subsequent DNS queries from the client are sent to the attacker‑controlled server. The attacker can:
   - Return spoofed A/AAAA records directing users to phishing sites.
   - Serve NXDOMAIN responses for security‑critical domains, causing denial of service.
   - Log queries for surveillance.
5. **Persistence** – The malicious DNS configuration persists for the lease duration (often 24 h). Even after the attacker leaves the network, the client continues using the malicious DNS server until it renews the lease.

### Why This Works
- **Layer‑2 Proximity**: DHCP operates over broadcast; any host on the same LAN receives the `DHCPDISCOVER`.
- **No Authentication**: Standard DHCP provides no integrity or authentication; a malicious server can impersonate the legitimate one.
- **Client Implementation**: Most clients do not verify the source of the DHCP offer beyond a simple check for duplicate offers, and they typically select the first offer they see.

### Security Impact
- **Confidentiality Breach**: Users may be redirected to malicious sites that harvest credentials.
- **Integrity Violation**: DNS responses can be tampered with, breaking the trust model of applications that rely on correct name resolution.
- **Availability Loss**: By returning bogus responses, the attacker can effectively shut down access to legitimate services.

---
## Mitigations (brief)
- Deploy **DHCP snooping** on switches to allow only authorized DHCP servers.
- Enable **Dynamic ARP Inspection** to prevent ARP spoofing that could complement DHCP attacks.
- Use **DNSSEC** validation on clients so that forged answers from the rogue DNS server are rejected (though this does not stop the client from sending queries to the malicious server).
- Configure static DNS settings on critical hosts where feasible.

---
**In summary**, a rogue DHCP server on the same subnetwork can convincingly supply a malicious DNS server address to victim clients, causing all their DNS queries to be resolved under attacker control. This attack exploits the lack of authentication in DHCP and the client’s “first‑offer wins” behavior.
