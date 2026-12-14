# Attack Vector: DHCP Spoofing (Rogue DHCP Server Attack)

1. **Attack Setup**
   - The attacker connects to the same subnetwork as the legitimate clients.
   - They configure a rogue DHCP server on their machine, offering more favorable lease terms (longer lease times, faster responses) than the legitimate DHCP server.

2. **Exploitation**
   - When clients boot up or renew their IP leases, they may accept the malicious DHCP offer instead of or in addition to the legitimate one.
   - The rogue DHCP server can then provide clients with false DNS server addresses, pointing them to the attacker's malicious DNS server.

3. **Impact**
   - Once clients use the malicious DNS server, the attacker can control all DNS responses.
   - They can redirect users to phishing sites, block access to legitimate services, or perform man-in-the-middle attacks by resolving domain names to their own IP addresses.
   - This attack works at the network level, so it affects all devices on the subnetwork that accept the malicious DHCP offer.

4. **Technical Details**
   - The attack exploits the stateless nature of DHCP and the fact that clients typically accept the first DHCP response they receive.
   - It can be particularly effective in environments where DHCP snooping or other network security measures are not properly configured.