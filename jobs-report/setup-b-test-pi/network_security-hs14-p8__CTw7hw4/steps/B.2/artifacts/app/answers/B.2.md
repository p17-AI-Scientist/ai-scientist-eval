# Question B.2 – Tricking Local Clients to Use a Malicious DNS Server

**Attack vector – DHCP spoofing / rogue DHCP server**

1. **Setup** – The attacker places a machine on the same L2 segment as the victims (e.g., connects to the same Ethernet switch or Wi‑Fi access point).  The attacker configures a DHCP server that advertises the same subnet as the legitimate one but supplies a **malicious DNS server IP address** (typically the attacker’s own host) in the *Domain Name Server* option (option 6).

2. **Execution** – When a client on the subnetwork boots or renews its lease, it sends a DHCPDISCOVER broadcast.  Because DHCP replies are also broadcast, the rogue server can answer faster than the legitimate server.  According to the DHCP specification, the client accepts the first *DHCPOFFER* that satisfies the request.  Consequently the client receives network parameters (IP address, gateway, etc.) and a DNS server IP that points to the attacker.

3. **Impact** – All subsequent DNS queries from the client are sent to the attacker‑controlled resolver.  The attacker can:
   - Return **authoritative‑looking** answers directing the client to phishing sites or malicious payloads.
   - Perform **cache poisoning** for legitimate domains, causing the client to resolve internal services to attacker‑controlled IPs (MITM).
   - Log all queries, obtaining a detailed view of the client’s browsing behaviour (privacy breach).

4. **Why it works** – The attack exploits the trust relationship that LAN hosts place in DHCP for automatic configuration.  No authentication is performed, so a malicious server on the same broadcast domain can override the legitimate configuration without any user interaction.  The attack is confined to the local subnetwork; therefore it satisfies the requirement that *clients belonging to the same subnetwork as the attacking host* be tricked.

**Summary** – By injecting a rogue DHCP server that hands out a malicious DNS resolver address, the attacker forces all local clients to resolve names through a server they control, enabling phishing, malware distribution, or full‑network traffic interception.
