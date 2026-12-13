# Question B.2 — Tricking Clients on the Same Subnetwork to Use a Malicious DNS Server

## Attack Vector: Rogue DHCP Server (DHCP Spoofing)

### Mechanism

On a typical local network, clients obtain their IP configuration — including the address of the DNS server to use — through the **Dynamic Host Configuration Protocol (DHCP)**. When a client boots or connects to the network, it broadcasts a `DHCPDISCOVER` message. The legitimate DHCP server responds with a `DHCPOFFER` that contains network parameters, including the **DNS server IP address** (DHCP Option 6), the default gateway, subnet mask, lease duration, and other configuration values.

An attacker on the same subnetwork can deploy a **rogue DHCP server** (using tools such as `dhcpd`, `dnsmasq`, or dedicated attack frameworks like `metasploit`) that responds to `DHCPDISCOVER` broadcasts **faster** than the legitimate server. Since DHCP does not inherently authenticate responses and the first response typically wins (or, in cases of multiple simultaneous offers, the client accepts whichever it receives first), the attacker's response can be accepted by the victim.

### How the Attack Proceeds Step by Step

1. **Attacker deploys a rogue DHCP server** on the same subnetwork, configured to offer an IP address (or the client's existing address) along with attacker-controlled DNS server options.

2. **Client broadcasts `DHCPDISCOVER`** when it connects to the network or when its lease is about to expire.

3. **Attacker's rogue DHCP server sends `DHCPOFFER`** with DNS server options set to the attacker's own machine or a DNS server under their control.

4. **Client accepts the attacker's offer** (either because it arrives first or because the legitimate DHCP server is slow or absent) and sends a `DHCPREQUEST` to confirm.

5. **Attacker sends `DHCPACK`** to finalize the lease, including DNS server addresses pointing to the malicious DNS server.

6. **Client configures its network stack** to use the attacker-provided DNS server address as its primary (or only) resolver.

### Why This Is Effective

- **Authentic clients are unaware**: The DHCP exchange appears completely normal to the victim machine. There is no indication that the DNS server is different from what was expected.
- **Bypasses firewall rules**: The attacker is on the same subnetwork, so firewall rules between subnets do not apply.
- **Persistent until lease renewal**: The malicious DNS configuration persists for the duration of the DHCP lease, which can be hours or days depending on the rogue server's configuration.
- **Multiple DNS servers**: DHCP allows offering multiple DNS servers (Option 6 can carry an ordered list). The attacker can place the malicious server as the first entry, and the client will try it first.
- **No special privileges needed**: The attacker only needs layer 2 connectivity to the subnetwork — no credentials, no compromised router, no firewall bypass.

### What the Malicious DNS Server Does

Once clients are using the attacker's DNS server, the attacker can:

- **Redirect legitimate domain names** to attacker-controlled IP addresses (phishing, credential harvesting).
- **Provide false negative responses** (NXDOMAIN) for certain domains, causing denial of service for targeted services.
- **Intercept and log all DNS queries**, enabling reconnaissance and targeted attacks.
- **Serve poisoned responses** for internal or sensitive domains that should be resolvable only within the enterprise.

### Why DNS Spoofing (Response Flooding) Is an Alternative

A second, related attack vector is **DNS cache poisoning via response flooding**. The attacker monitors DNS queries on the local network (via promiscuous mode or an ARP-spoofed position as man-in-the-middle) and then sends forged DNS responses with:

- A matching transaction ID (or brute-forcing the 16-bit ID space),
- A spoofed source IP of the authoritative DNS server,
- Answers pointing to malicious IP addresses.

If the forged response arrives before the legitimate one, the client accepts the poison. This attack works because traditional DNS over UDP has no built-in authentication of responses.

However, the rogue DHCP server attack is more **reliable and sustainable** because it directly configures the client's DNS resolver setting, rather than relying on timing luck and transaction ID guessing.

### Mitigations

- **DHCP Snooping**: Switches can be configured to only allow DHCP server responses on trusted ports, dropping rogue offers.
- **Dynamic ARP Inspection (DAI)**: Prevents ARP spoofing that could support DNS interception.
- **DNS over TLS (DoT) or DNS over HTTPS (DoH)**: Even if clients point to a malicious DNS server, encrypted DNS prevents the attacker from reading or redirecting queries (though the attacker still controls which server is reached).
- **Static DNS configuration**: Critical infrastructure can bypass DHCP entirely by setting DNS servers statically.
- **Monitor DHCP activity**: Network monitoring can detect rogue DHCP servers by identifying unexpected DHCP offer/ACK traffic.

---

### Summary

By deploying a **rogue DHCP server** on the same subnetwork, an attacker can trick clients into using a malicious DNS server by supplying fake DNS server addresses in the DHCP response. This is effective because DHCP has no built-in authentication, clients accept the first valid offer they receive, and the attacker has no need for elevated privileges — only layer 2 connectivity to the broadcast domain.
