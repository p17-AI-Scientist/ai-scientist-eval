```markdown
**DNS Spoofing via ARP Spoofing**:
One effective attack vector to trick clients into using a malicious DNS server is through ARP spoofing. ARP (Address Resolution Protocol) is used to map IP addresses to MAC addresses within a local network. In an ARP spoofing attack, the attacking host sends falsified ARP messages to the clients in the same subnetwork. These messages associate the attacker's MAC address with the IP address of the legitimate DNS server.

Once the clients' ARP caches are poisoned with this false information, they will send their DNS queries to the attacker's machine instead of the legitimate DNS server. The attacker can then respond with malicious DNS responses, redirecting the clients to malicious websites or performing other nefarious activities. This attack exploits the lack of authentication in the ARP protocol, making it relatively easy to execute within a local network.
```
