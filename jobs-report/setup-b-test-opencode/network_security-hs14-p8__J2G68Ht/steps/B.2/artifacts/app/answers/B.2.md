One attack vector that can trick clients in the same subnetwork into using a malicious DNS server is through **DHCP Spoofing** (also known as DHCP Starvation Attack). Here's how it works:

1. **Attacker's Setup:**
   - The attacker connects to the same subnetwork as the target clients.
   - The attacker sets up a rogue DHCP server on their machine, configured to offer IP addresses and DNS server information.

2. **DHCP Starvation:**
   - The attacker sends a flood of DHCP requests to the legitimate DHCP server, exhausting the pool of available IP addresses.
   - This prevents legitimate clients from obtaining valid IP configurations from the real DHCP server.

3. **Offering Malicious Configuration:**
   - When legitimate clients request IP configurations, the attacker's rogue DHCP server responds first (due to network timing or being closer to the clients).
   - The rogue DHCP server offers valid IP addresses but includes the attacker's malicious DNS server in the configuration.

4. **Clients Using Malicious DNS:**
   - The clients accept the DHCP offer, including the malicious DNS server information.
   - From this point onward, all DNS queries from these clients are sent to the attacker's malicious DNS server.

5. **Exploitation:**
   - The attacker's DNS server can then respond with malicious or altered DNS records, redirecting users to phishing sites, intercepting traffic, or performing other malicious activities.

This attack exploits the trust that clients place in DHCP responses and the fact that DHCP servers typically respond to any client on the local network. It's particularly effective in environments where network security measures are not properly implemented to validate DHCP responses.