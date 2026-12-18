# DNS Security — Question B.2: Tricking Local Clients into Using a Malicious DNS Server

---

## Attack Vector: DHCP Spoofing (MANB Attack)

A client on a local subnetwork typically obtains its DNS server address **dynamically via DHCP**. If an attacker operates a host on the same Layer-2 subnetwork, they can exploit this mechanism to **force victims to resolve names through a DNS server under the attacker's control**.

### How it works

1. **The attacker deploys a rogue DHCP server** on the same subnetwork (e.g., by running `dnsmasq`, `dhcpd`, or a tool like `dhcpig`/`dhcp-starv` in server mode and binding to the local interface).

2. **The client boots or needs to renew its lease** and broadcasts a DHCP Discover message (or sends a DHCP Request for renewal). DHCP operates at L2/L3, so all hosts on the same broadcast domain see it — there is no authentication.

3. **The rogue DHCP server responds with a DHCP Offer** faster than the legitimate DHCP server. This race condition is the core of the attack, historically known as the **MANB (Misconfigured access point / Neighbor / Bob)** attack. On a typical LAN the attacker has no latency disadvantage and can win decisively.

4. **The client accepts the attacker's offer** and sends a DHCP Request specifying the attacker's IP. The attacker confirms with a DHCP ACK, providing:
   - An IP address for the victim (usually in the legitimate subnet so the victim retains connectivity),
   - The **attacker's own IP address as the DNS server** (option 6 in DHCP),
   - Optionally, a valid default gateway and domain search suffix to avoid detection.

5. **All the victim's DNS queries are now sent to the attacker's DNS server.**

### Why this works — lack of DHCP authentication

DHCP was designed for convenience in managed environments and **provides no cryptographic authentication** of DHCP server identity. The client has no way to verify that a DHCP Offer came from the authorized server; it blindly accepts the fastest responder. Protocols like **DHCP Option 82 (Relay Agent Information)** help in routed environments to identify the switch port, but on the same broadcast domain the attacker is seen as just another host.

### Impact

Once the victim's DNS resolution is controlled:

- The attacker can **redirect any hostname** to arbitrary IPs — for example, resolving `bank.example.com` to a phishing page.
- The attacker can **perform man-in-the-middle attacks** on internal services by resolving internal hostnames to their own machine.
- The attacker can **observe all URLs and domains** the victim queries (if they run a logging resolver).

### Why it is confined to the subnetwork

DHCP Discover/Request broadcasts do not cross routers, so the attack requires **Layer-2 proximity** — the attacker must be on the same physical or virtual LAN as the victim. This is why the question specifies "clients belonging to the same subnetwork as the attacking host."

### Mitigations (brief)

- **DHCP snooping** on managed switches: the switch port infrastructure drops DHCP offers from unauthorized ports.
- **Dynamic ARP Inspection (DAI)** and **IP Source Guard** to bind IPs to authorized MAC addresses.
- **Static DNS configuration** for high-security clients (defeats DHCP entirely).
- **DNSSEC** on the client side: even if the attacker answers, DNSSEC signatures would reveal the answer as unauthorized.

---

## Summary

A malicious host on the same subnetwork can **spoof the DHCP server** and deliver a DNS server address under its own control. The victim client, having no means to authenticate the DHCP server, blindly accepts the rogue offer and subsequently routes all DNS queries to the attacker. This gives the attacker the ability to redirect, intercept, or log any domain name resolution — a powerful initial foothold for further compromise.
