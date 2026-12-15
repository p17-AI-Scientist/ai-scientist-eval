# Question B.2 – DNS Hijack on a Local Subnetwork

**Attack vector:** *Rogue DHCP server (DHCP spoofing)*

---

### How the attack works
1. **Network context** – All victims are on the same Layer‑2 broadcast domain (the same sub‑network) as the attacker.  DHCP requests are broadcast, so any host on that LAN can answer.
2. **DHCP discovery** – When a client boots or renews its lease it sends a **DHCPDISCOVER** message (broadcast).  The legitimate DHCP server will eventually respond with a **DHCPOFFER** that contains, among other options, the address of the DNS resolver the client should use (Option 6).
3. **Rogue host behaviour** – The attacker configures a machine (or a lightweight tool such as `dhcpd`, `dnsmasq` or `isc-dhcp-server`) to act as a DHCP server on the same network.  As soon as it sees a DHCPDISCOVER it immediately replies with a DHCPOFFER that:
   - Offers a valid IP address for the client (often from the same address pool to avoid suspicion).
   - Sets **Option 6 (Domain Name Server)** to an IP address under the attacker’s control (e.g., `10.0.0.99`).
4. **Client selection** – Most client implementations accept the *first* legitimate‑looking offer they receive.  Because the rogue server is on the same LAN, its reply typically reaches the client before the genuine server’s reply due to lower latency.
5. **Result** – The client installs the attacker‑provided DNS server in its resolver configuration (e.g., `/etc/resolv.conf` on Linux).  All subsequent DNS queries are sent to the malicious server, which can:
   - Return spoofed A/AAAA records for targeted domains (phishing, malware delivery).
   - Perform DNS‑based redirection to internal services.
   - Log queries for reconnaissance.

---

### Why the attack succeeds
| Factor | Reason |
|--------|--------|
| **Broadcast nature of DHCP** | DHCPDISCOVER is a broadcast; any host can listen and reply.
| **First‑offer wins** | Most OSes configure the network with the first DHCPOFFER they accept, giving the attacker a timing advantage.
| **No authentication** | Standard DHCP does not provide cryptographic authentication, so clients cannot verify the legitimacy of the server.
| **Same subnetwork** | No routing is required; the attacker’s reply reaches the client directly at Layer 2.

---

### Counter‑measures (brief)
- Enable **DHCP snooping** on switches to allow only trusted ports to send DHCP offers.
- Use **static DNS configuration** or DHCP with **Option 82 (Relay Agent Information)** to verify the source.
- Deploy **DNSSEC** to prevent tampered responses, though the attack still forces clients to query the attacker's resolver.
- Implement **802.1X** port‑based authentication to limit rogue devices.

---

**In summary**, by placing a rogue DHCP server on the same LAN, an attacker can supply a malicious DNS server address to clients during the normal DHCP lease acquisition process.  The clients, trusting the DHCP information, will forward all DNS queries to the attacker‑controlled resolver, enabling DNS hijacking and downstream attacks.
