

### Attack Vector: Rogue DHCP Server (DHCP Spoofing)

**Explanation:**
Clients on a local subnetwork typically rely on the Dynamic Host Configuration Protocol (DHCP) to automatically obtain their network configuration, which includes the IP addresses of authoritative DNS resolvers. An attacker residing on the same subnetwork can exploit this trust model through the following process:

1. **Server Deployment:** The attacker sets up a rogue DHCP server on the local network segment.
2. **Client Request:** When a client boots up or requests a lease, it broadcasts a `DHCPDISCOVER` message to find an available DHCP server.
3. **Malicious Offer:** The attacker's rogue server listens on the broadcast domain and replies with a `DHCPOFFER` packet. Crucially, this packet contains a crafted DNS Server Option (Option 6) that specifies the attacker's own DNS server IP address instead of the legitimate enterprise DNS server.
4. **Race Condition Exploitation:** Standard DHCP clients are designed to accept the first valid `DHCPOFFER` they receive. Unless the legitimate DHCP server has a decisive latency or network-path advantage, the rogue offer typically wins the race.
5. **Configuration Hijack:** The client accepts the malicious configuration and reconfigures its network stack to route all DNS queries to the attacker's DNS server.

**Security Impact:** Once the victim client is configured to use the malicious DNS server, the attacker gains full control over the client's DNS resolution process. This enables DNS spoofing, cache poisoning, selective response dropping, or redirection to phishing and malware infrastructure, completely bypassing the enterprise's intended DNS resolution path and security controls.