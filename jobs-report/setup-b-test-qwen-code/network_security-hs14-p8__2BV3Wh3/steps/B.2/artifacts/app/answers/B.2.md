# Question B.2 – Tricking same‑subnet clients into using a malicious DNS server

**Attack vector:** *Rogue DHCP server (DHCP spoofing)*

---

### 1. What the attacker does
1. The attacker connects a machine to the same layer‑2 broadcast domain (e.g., the corporate LAN) as the legitimate clients.
2. He runs a DHCP server that answers **any** DHCPDISCOVER broadcast before the legitimate DHCP infrastructure does.  The rogue DHCP server is configured to hand out the normal network parameters (IP address, gateway, subnet mask) **except** that it advertises the attacker‑controlled DNS server (e.g., `10.0.1.250`).
3. Because DHCP uses UDP broadcast (port 67/68) and clients accept the first **DHCPOFFER** they receive, many clients will accept the malicious offer.
4. The client stores the supplied DNS server IP in its network configuration (e.g., in `resolv.conf` or the OS network stack).  From that point on, all DNS queries are sent to the attacker’s server.

---

### 2. Why it works on the same subnetwork
* DHCP is a **trusted‑by‑default** protocol on a local LAN – there is normally no authentication of the DHCP server.
* The attacker is on the same broadcast domain, so his DHCP replies are received by all hosts that have not yet obtained a lease (or that renew their lease).
* Even if a legitimate DHCP server exists, the attacker’s responses are often processed faster, causing the client to pick the rogue offer.

---

### 3. Consequences for the victim network
* The attacker can **respond with arbitrary DNS records** (e.g., malicious A/AAAA entries) causing victims to be redirected to phishing sites, malware‑hosting servers, or internal resources that the attacker wants them to contact.
* The attacker can also **perform DNS‑tunnelling** or exfiltration through the compromised resolver, bypassing typical egress‑filtering controls.
* Because the DNS server is under the attacker’s control, the attacker can selectively poison only certain domains, making detection harder.

---

### 4. Mitigations (brief, for completeness)
* Deploy **DHCP snooping** on switches to allow only approved DHCP servers.
* Use **static DNS configuration** on critical hosts or enable DNSSEC validation.
* Apply **ARP inspection** and network‑segmentation to limit the attacker’s ability to reach the broadcast domain.

---

**Summary** – By inserting a rogue DHCP server into the same LAN, the attacker can convince all clients that obtain an address to use his malicious DNS server.  The lack of authentication in DHCP makes this a potent and widely‑used technique for subnetwork‑scale DNS hijacking.
