## B.2 Tricking same-subnet clients into using a malicious DNS server

**Attack vector: rogue DHCP server (DHCP spoofing).**

DHCP is typically unauthenticated, and clients on the same subnet broadcast DHCPDISCOVER messages to find a server. An attacking host on that subnet can run a rogue DHCP server and reply to these broadcasts with a DHCPOFFER containing attacker-controlled configuration, including the **DNS server option** pointing to the attacker’s machine or another malicious resolver. If the client accepts this offer—often because the rogue server replies faster than the legitimate DHCP server, or because the attacker first performs DHCP starvation to exhaust the legitimate server’s address pool—the client configures the malicious DNS server and will send its future DNS queries there.

Once clients use the malicious DNS server, the attacker can resolve names to arbitrary IP addresses, redirect users to phishing or malware sites, or selectively block/alter DNS answers. The attack works because the clients are in the same broadcast domain as the attacker and therefore receive the rogue DHCP replies, and because clients generally do not authenticate DHCP servers or the DNS configuration they receive.
