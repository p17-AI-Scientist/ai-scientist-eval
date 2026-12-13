**Answer – Question B.2**  

### Attack vector – DHCP (or RA) spoofing to deliver a malicious DNS server address  

| Step | Description | Why it works for clients on the same subnet |
|------|-------------|--------------------------------------------|
| **1. Attacker positions himself on the same LAN** | The attacker connects a machine (or a compromised host) to the victim sub‑network, e.g. by plugging into an Ethernet switch or joining the Wi‑Fi. | Clients obtain their network configuration (IP address, gateway, DNS servers) via the local *Dynamic Host Configuration Protocol* (DHCP) server (or via IPv6 Router Advertisements). |
| **2. Attacker runs a rogue DHCP server** | The attacker launches a DHCP server that answers DHCPDISCOVER (IPv4) or Router Solicitation (IPv6) before the legitimate server does. The rogue server offers a lease that contains the attacker‑controlled DNS server IP in the **Domain Name Server** option (option 6 in DHCP). | DHCP uses a *first‑come‑first‑served* rule: the first DHCP reply that a client receives is accepted and the lease is installed. By being on the same broadcast domain the attacker can outrun the legitimate server (e.g., by having a shorter response time). |
| **3. Client installs the malicious DNS address** | The client records the attacker‑supplied DNS server as its primary resolver and starts sending all subsequent DNS queries to it. | No authentication is performed in standard DHCP – the client trusts any DHCP reply that complies with the protocol. |
| **4. Attacker controls the resolution** | The malicious DNS server can: <br>• Return **NXDOMAIN** for legitimate domains (causing denial of service). <br>• Return forged A/AAAA records that point to phishing sites or malware. <br>• Forward queries to the legitimate resolver but inject “poisoned” answers for selected names (a classic *DNS hijack*). | All hosts in the subnet now resolve names according to the attacker’s policy, even though the attacker never needed to compromise any individual client. |

#### Rigorous reasoning  

1. **Broadcast nature of DHCP** – DHCPDISCOVER messages are sent to the IPv4 broadcast address (255.255.255.255) or IPv6 link‑local multicast (FF02::1:2). Any host on the LAN receives them, including the rogue server. Because DHCP is *stateless* until the client receives a DHCPOFFER, the client cannot distinguish which server is legitimate.  

2. **No cryptographic binding** – The DHCP protocol does not include a mechanism for authenticating the server (unless DHCPSEC is deployed, which is rare). Consequently, the client will blindly accept the first valid offer.  

3. **Impact on the entire subnet** – All hosts that obtain a lease from the rogue server (including machines that already have a lease but renew it) will be forced to use the attacker’s DNS IP. This attack therefore reaches *all* devices that rely on DHCP for resolver configuration, not just the victim machine.  

4. **Mitigations and why they may be absent** – Common mitigations (e.g., DHCP snooping on switches, static DNS configuration, IPv6 Secure Neighbor Discovery) are often not enabled in small‑to‑medium enterprises. Without them the attack succeeds with only a single compromised or rogue host.  

#### Example outcome  

A user on the same subnet attempts to visit `https://bank.example.com`. The client sends the query to the malicious DNS server, which replies with an A record pointing to `203.0.113.45`, an attacker‑controlled web server that hosts a convincing phishing page. The user sees the legitimate URL (because the attacker can also perform TLS certificate spoofing or use a valid certificate via a compromised CA), and may unwittingly disclose credentials.  

---

**In summary:** By running a rogue DHCP (or IPv6 RA) server on the same broadcast domain, an attacker can supply a malicious DNS server address to all clients that obtain or renew a lease. The lack of authentication in DHCP makes the attack trivial, and the resulting control over DNS resolution enables denial‑of‑service, phishing, malware distribution, or any other malicious activity the attacker wishes to perform.
