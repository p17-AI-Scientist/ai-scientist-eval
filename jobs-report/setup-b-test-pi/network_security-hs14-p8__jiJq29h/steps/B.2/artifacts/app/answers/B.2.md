# Attack Vector: DHCP Spoofing

An attacker can use DHCP spoofing to distribute malicious DNS server addresses to clients on the same subnetwork:

1. The attacker listens for DHCP discover messages from clients trying to obtain an IP address.
2. The attacker responds with a forged DHCP offer that includes the attacker's malicious DNS server address.
3. If the attacker's response reaches the client before the legitimate DHCP server's response, the client may accept the malicious offer.
4. The client then configures its network settings using the information from the malicious DHCP response, including using the attacker's DNS server.

This attack works because DHCP is a connectionless protocol that relies on broadcast messages, making it vulnerable to spoofing. Once clients use the malicious DNS server, the attacker can perform various attacks such as phishing, man-in-the-middle attacks, or data exfiltration by redirecting legitimate domains to malicious sites.