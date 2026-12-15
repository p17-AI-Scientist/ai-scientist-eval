**Answer – Question B.2**

---

### Attack vector: Rogue DHCP (DHCP spoofing) to force a malicious DNS server on the victims  

Clients on an Ethernet/LAN obtain their IP configuration (address, gateway, DNS server, …) from a DHCP server.  When an attacker is present on the same sub‑network he can act as a *rogue* DHCP server and advertise a DNS resolver under his control.  The steps are:

1. **Attacker prepares a malicious DNS server**  
   The attacker runs a DNS service that either (a) answers all queries with addresses of attacker‑controlled hosts (typical “DNS hijacking”), or (b) performs selective redirection (e.g. for banking domains) while forwarding the remaining queries to a legitimate upstream resolver.

2. **Rogue DHCP server is broadcast on the LAN**  
   * The attacker sends **DHCPDISCOVER** or simply waits for the legitimate server’s **DHCPDISCOVER** from a client.  
   * He replies with a **DHCPOFFER** that contains all the usual options (subnet mask, default gateway, lease time) **plus** the **Option 6 (Domain Name Server)** set to the IP address of his malicious DNS server.

3. **Client accepts the rogue offer**  
   Most operating systems accept the *first* DHCP offer they receive, or they prefer the offer with the *largest* lease time.  
   Because the attacker’s reply arrives faster (being on the same link) or carries a long lease, the client selects it, completes the 4‑message DHCP handshake (REQUEST → ACK) and stores the supplied DNS server address in its resolver configuration.

4. **All subsequent DNS queries are sent to the attacker‑controlled server**  
   The victim now resolves names through the malicious resolver.  
   The attacker can:

   * Return bogus A/AAAA records (e.g., send `192.0.2.123` for `bank.example.com`) → **phishing / credential theft**.  
   * Filter or block particular domains (e.g., corporate internal zones) → **information leakage / denial of service**.  
   * Forward legitimate queries upstream, making the attack stealthy.

5. **Impact on the enterprise**  
   * Clients inside the corporate sub‑network start using an untrusted resolver, breaking the integrity guarantees that the enterprise expects from its own DNS infrastructure.  
   * Because the attacker is on‑path, he can also combine this with other MITM techniques (ARP poisoning, VLAN hopping) to broaden the scope of the attack.

---

### Why this works only for clients **in the same sub‑network**

DHCP is *link‑local*; offers are broadcast (or sent to the client’s MAC address) and are **not routed** beyond the LAN segment.  Consequently, only hosts that share the same Ethernet broadcast domain (i.e., the same IP subnet) can receive and accept the rogue DHCP messages.  An attacker situated elsewhere on the Internet cannot influence the DHCP configuration of those clients, which is why the attack is limited to devices that are physically or virtually (e.g., VLAN‑wise) co‑located with the attacker.

---

### Counter‑measures (brief)

* **DHCP snooping** on switches – restrict which ports may send DHCP server messages.  
* **Static DNS configuration** on critical hosts – ignore the DNS list supplied by DHCP.  
* **RA/ICMPv6 ND guard** (for IPv6) – analogous protection for the IPv6 DNS configuration.  
* **Network segmentation** – isolate guest or BYOD devices from the internal subnet that contains the corporate resolver.

---

**In summary**, by broadcasting a rogue DHCP offer that points to a malicious DNS resolver, an attacker who resides in the same sub‑network can cause victim clients to use that resolver for all DNS look‑ups, thereby hijacking name resolution and compromising the confidentiality and integrity of the enterprise’s network traffic.
