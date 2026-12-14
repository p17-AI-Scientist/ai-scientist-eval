# Question B.2 — How clients on the same subnet can be tricked into using a malicious DNS server

## Attack Vector: Rogue DHCP Server (DHCP Starvation + DHCP Spoofing)

### Concept

Clients on a local subnetwork typically obtain their IP configuration — including the IP addresses of DNS servers to use — via the **Dynamic Host Configuration Protocol (DHCP)**. DHCP operates on a client-server model over UDP (ports 67/68) and is inherently **unauthenticated**: the protocol has no built-in mechanism for clients to verify the identity of the DHCP server responding to their requests.

An attacker who is connected to the **same broadcast domain** (i.e. the same subnet) can exploit this trust to deploy a **rogue DHCP server** that hands out malicious DNS server addresses to clients.

### Step-by-step execution

1. **Network placement.** The attacker connects a device to the enterprise LAN — either physically or, if wireless, by associating with the same SSID. Because the attacker is on the same subnet, its broadcast frames are visible to all clients on that subnet.

2. **DHCP starvation (optional but common).** The attacker may first flood the legitimate DHCP server with DHCP DISCOVER messages, exhausting its pool of available IP addresses. This **DHCP starvation** prevents the legitimate server from handing out addresses to honest clients, creating a window of opportunity.

3. **Rogue DHCP offer.** Simultaneously, the attacker runs a rogue DHCP server on the same interface. When an honest client broadcasts a DHCP DISCOVER, the rogue server sends back a **DHCP OFFER** containing a lease for the victim client and, critically, **DNS server options (DHCP Option 006)** set to the attacker's own IP address.

4. **Timing.** Because DHCP clients accept the **first** DHCP OFFER they receive, the rogue server can beat the legitimate server by responding faster — which is trivial since it is on the same LAN and does not need to route across network segments.

5. **Confirmation and IP assignment.** The client sends a DHCP REQUEST (also broadcast, for conflict detection) and the rogue server replies with a DHCP ACK. The client now configures its network interface to use the attacker-controlled DNS server as its resolver.

### Why this works

- **No authentication in DHCP:** The DHCP protocol (as commonly deployed) provides no cryptographic authentication of servers. Clients blindly trust any DHCP OFFER.
- **First-response wins:** DHCP clients use a race — the first OFFER they receive is accepted. On a shared LAN, a local rogue server always has a latency advantage over one behind a router.
- **DHCP starvation amplifies the attack:** By depleting the legitimate server's address pool, the attacker eliminates competition, ensuring the rogue offer is always the only one clients see.

### Consequences

Once the client uses the attacker's DNS server, the attacker can:

- **Perform DNS spoofing / poisoning:** Return false A/AAAA records that redirect victims to attacker-controlled IP addresses (phishing sites, malware distribution).
- **Conduct man-in-the-middle attacks:** Intercept and potentially modify DNS responses.
- **Perform surveillance:** Log all domain name lookups, gaining knowledge of the client's browsing activity.
- **Block resolution:** Refuse to answer queries for certain domains (e.g., security vendors), effectively implementing a censorship or denial-of-service at the DNS layer.

### Mitigations (contextual note)

- Deploy **DHCP snooping** on managed switches to drop DHCP OFFER/ACK messages from unauthorized ports.
- Use **802.1X port authentication** to prevent unauthorized devices from connecting to the LAN.
- For critical infrastructure, use **DNSSEC** (which authenticates responses, not the server itself, but adds a layer of defense).

---

In summary, the lack of authentication in DHCP, combined with the client's acceptance of the first DHCP OFFER received, allows a same-subnet attacker to manipulate a client's DNS configuration by simply running a rogue DHCP server that advertises a malicious DNS server address.
