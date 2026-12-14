# Question B.2 – Luring Same‑Subnet Clients to a Malicious DNS Server

## Attack vector: Rogue DHCP (DHCP‑spoofing) on the local LAN

### 1. Preconditions
* The attacker has **layer‑2 connectivity** to the victim subnetwork (e.g., is plugged into the same Ethernet switch or is on the same Wi‑Fi network).  
* The legitimate network uses **DHCP** to assign IP configuration (including DNS server addresses) to hosts.  DHCP messages are **not authenticated**; any host can answer a client’s DHCPDISCOVER.

### 2. Steps of the attack
1. **Broadcast DHCPDISCOVER** – When a client (or a newly‑joined host) boots, it sends a DHCPDISCOVER broadcast on the LAN.
2. **Rogue DHCP server replies** – The attacker runs a DHCP server that listens on the same network segment and promptly sends a **DHCPOFFER** (or DHCPACK) before the genuine DHCP server can respond.  The offer contains:
   * An IP address for the client (can be a legitimate lease from the real pool or a fake one).
   * The **router/gateway** (option 3) set to the correct gateway so traffic still reaches the Internet.
   * **Option 6 – DNS server list** – set to the attacker‑controlled DNS server (or to the attacker’s IP itself if he runs a DNS forwarder).
3. **Client accepts the offer** – Because DHCP does not verify the source of offers, the client accepts the first valid reply it receives.  It configures its network stack with the attacker‑supplied DNS server.
4. **Malicious DNS server resolves queries** – All subsequent DNS look‑ups from the client are sent to the attacker’s server.  The attacker can:
   * Return **bogus A/AAAA records** (e.g., pointing `login.company.com` to a phishing site).
   * Serve **NXDOMAIN** responses to block security‑related resources (host‑based firewalls, update servers).
   * Perform **domain‑fronting** or **DNS‑based data exfiltration** using specially crafted responses.

### 3. Why it works (security reasoning)
* **Unauthenticated DHCP** – DHCP provides no cryptographic protection (no signatures, MAC verification, or TLS).  Any device can masquerade as a DHCP server, and clients cannot distinguish a legitimate offer from a rogue one.
* **Broadcast nature** – DHCPDISCOVER is broadcast, meaning *all* devices on the LAN receive it, including the attacker’s machine.
* **First‑come‑first‑served rule** – Most client implementations accept the first well‑formed DHCPOFFER/DHCPACK they see, giving the attacker a timing advantage.

### 4. Impact on the enterprise
* **Phishing / credential theft** – Users are silently redirected to attacker‑controlled sites that mimic corporate services.
* **Malware distribution** – The attacker can serve malicious payloads via compromised DNS records.
* **Persistence** – As long as the rogue DHCP server remains active, any newly‑connected device (including bring‑your‑own‑device laptops) will be silently coerced into using the malicious DNS server.

---

**In summary**, by placing a rogue DHCP server on the same subnetwork, an attacker can hijack the DNS configuration of all clients that obtain a lease, forcing them to route their DNS queries to a malicious server under the attacker’s control.  The lack of authentication in DHCP makes this a reliable and powerful technique for DNS‑based compromise in a LAN environment.
