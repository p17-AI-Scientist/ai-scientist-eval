# Answer to Question B.2

One attack vector to trick clients into using a malicious DNS server is through **DNS Spoofing** or **DNS Cache Poisoning**. Here's how it can be executed:

1. **ARP Spoofing**: The attacking host can send falsified ARP (Address Resolution Protocol) messages to the clients in the same subnetwork. This allows the attacker to link their MAC address with the IP address of the legitimate DNS server. As a result, the clients will send their DNS queries to the attacker's machine instead of the legitimate DNS server.

2. **Exploitation of Unsecured Protocols**: If the network uses unsecured protocols like DHCP, the attacker can respond to DHCP requests with a rogue DHCP offer that provides the IP address of the malicious DNS server. Clients that accept this offer will use the attacker's DNS server for name resolution.

3. **Man-in-the-Middle (MitM) Attacks**: The attacker can intercept the communication between the clients and the legitimate DNS server. By exploiting vulnerabilities in the network, such as weak encryption or unsecured Wi-Fi, the attacker can redirect DNS queries to their malicious server.

Once the clients are tricked into using the malicious DNS server, the attacker can manipulate DNS responses, redirect traffic, or perform other malicious activities, such as phishing or data theft. This highlights the importance of securing network protocols and implementing measures like DNSSEC to prevent such attacks.
