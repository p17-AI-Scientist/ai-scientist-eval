# Question B.2: Tricking Subnet Clients into Using a Malicious DNS Server

## Attack Vector: Rogue DHCP Server (DHCP Starvation / DHCP Impersonation)

### How It Works

Clients on a local subnet typically obtain their IP configuration—including the addresses of authoritative DNS servers—via **DHCP (Dynamic Host Configuration Protocol)**. The DHCP protocol operates in a **four-step exchange** (DORA):

1. **Discover** — the client broadcasts a DHCPDISCOVER message requesting configuration.
2. **Offer** — DHCP servers on the subnet respond with a DHCPOFFER containing an IP address lease and configuration parameters (option 006 = DNS servers).
3. **Request** — the client broadcasts a DHCPREQUEST, selecting one of the offers.
4. **Acknowledge** — the chosen server confirms with a DHCPACK.

An attacker on the same subnetwork can deploy a **rogue DHCP server** (e.g., using tools like `dhcpd` in unauthorized mode, `fake-dhcp-server`, or commercial "rogue AP/DHCP" devices). The rogue server responds to the client's DHCPDISCOVER with a DHCPOFFER that contains:

- An IP address for the client's lease, and crucially,
- **Option 006 (DNS Server List)** set to the attacker-controlled DNS server address instead of the enterprise's legitimate DNS resolvers.

The client, unaware that a legitimate DHCP server may also respond, typically accepts the **first offer** it receives and proceeds to complete the DORA exchange with the rogue server. From that point on, all DNS queries from the client are directed to the attacker's server.

### Why This Is Effective

1. **DHCP is a "best-effort" protocol.** There is no authentication mechanism in the standard DHCP protocol (DHCPv4 in particular). The client cannot distinguish between a legitimate DHCP server and a rogue one. (Note: DHCPv4 does have some optional vendor-specific authentication (RFC 3118), but it is **rarely deployed** in practice.)

2. **Speed advantage.** A rogue DHCP server already deployed on the subnetwork can respond to a DHCPDISCOVER **instantly**, often before the legitimate DHCP server has even processed the broadcast. Many DHCP clients implement a **race condition** by default—they select the first DHCPOFFER received and stop listening for further offers.

3. **Stealth.** The rogue DHCP server can be configured to hand out otherwise valid IP addresses (correct gateway, correct subnet mask, correct NTP servers, etc.), making it difficult for users to detect any anomaly beyond the DNS server mismatch.

### The Consequence

Once the client resolves DNS queries through the attacker's server, the attacker can:
- **Intercept and modify DNS responses** (DNS cache poisoning at the application level).
- **Redirect legitimate traffic** to phishing sites or command-and-control infrastructure.
- **Block or selectively drop DNS queries** to perform denial of service.
- **Perform man-in-the-middle attacks** on the resolved services, since the attacker controls the authoritative source for the queries.

### Mitigations

- **802.1X port-based network access control** — authenticates devices before granting network access, preventing unauthorized rogue DHCP servers from connecting.
- **DHCP snooping** (on managed switches) — marks only trusted switch ports as authorized to send DHCP responses; drops DHCP responses from untrusted ports.
- **Static DNS configuration** — for high-security environments, bypass DHCP and configure DNS server addresses manually on endpoints.
- **DNSSEC and DNS-over-HTTPS (DoH)** — even if DNS queries are redirected, DNSSEC signatures protect data integrity, and DoH encrypts queries to a trusted resolver bypassing local DNS manipulation entirely.
