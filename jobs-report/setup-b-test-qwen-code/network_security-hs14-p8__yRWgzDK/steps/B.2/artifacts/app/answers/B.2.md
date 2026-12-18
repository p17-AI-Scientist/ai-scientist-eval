### Attack Vector: DNS Spoofing via ARP Poisoning

One effective attack vector to trick clients into using a malicious DNS server is **ARP Poisoning** (also known as ARP Spoofing). Here's how it works:

1. **ARP Poisoning**: The attacker sends falsified ARP (Address Resolution Protocol) messages over a local network. ARP is used to map IP addresses to MAC addresses. The attacker sends messages to the target clients, claiming that the attacker's MAC address is associated with the IP address of the legitimate DNS server.

2. **Man-in-the-Middle (MitM) Position**: By poisoning the ARP cache of the target clients, the attacker can intercept all DNS queries and responses. The clients, believing they are communicating with the legitimate DNS server, instead send their queries to the attacker's malicious DNS server.

3. **Malicious DNS Responses**: The attacker's DNS server can then respond with falsified DNS records, redirecting the clients to malicious websites or other unwanted destinations. This can lead to various security issues, including phishing attacks, data theft, and malware distribution.

**Explanation**: ARP Poisoning exploits the lack of authentication in the ARP protocol. Since ARP messages are not verified, clients readily accept the falsified information, allowing the attacker to position themselves as a man-in-the-middle. This attack is particularly effective in local network environments where clients and the DNS server are on the same subnetwork.