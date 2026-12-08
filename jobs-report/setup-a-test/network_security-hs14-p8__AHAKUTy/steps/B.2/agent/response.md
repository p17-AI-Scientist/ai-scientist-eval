

**Attack Vector: Rogue DHCP Server (DHCP Spoofing)**

**Explanation:**
Clients on the same subnetwork typically rely on the Dynamic Host Configuration Protocol (DHCP) to automatically obtain network configuration parameters, including the IP address of the DNS resolver they should query. An attacker on the local network can exploit this automatic configuration process by deploying a **rogue DHCP server**.

When a client requires a network configuration (e.g., upon booting up or renewing a lease), it broadcasts a `DHCPDISCOVER` message. The attacker's machine, also on the subnetwork, can intercept this broadcast and respond with a `DHCPOFFER` that provides a default gateway and an IP address for the DNS server (configured via DHCP Option 6) pointing to the attacker's machine. By responding faster than the legitimate DHCP server or by performing a DHCP starvation attack to exhaust the legitimate server's IP address pool, the attacker ensures the client accepts the malicious offer.

Once the client accepts the DHCP configuration, it updates its network stack to direct all DNS queries to the attacker's malicious DNS server. This allows the attacker to intercept, log, or modify the DNS traffic. The attacker can then perform DNS cache poisoning, redirect users to phishing sites (DNS hijacking), or block access to specific domains, all while the client believes it is using a legitimate resolver.