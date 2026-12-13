

One primary attack vector that allows a local attacker to trick clients into using a malicious DNS server is **DHCP Spoofing** (also known as using a **Rogue DHCP Server**).

### Attack Vector: DHCP Spoofing

**Explanation:**
In many local network environments, IP clients rely on the Dynamic Host Configuration Protocol (DHCP) to automatically acquire necessary network configuration parameters, including the IP addresses of the authoritative DNS servers. This trust mechanism can be exploited as follows:

1.  **Setup**: The attacker connects a device to the same subnetwork and configures it to operate as a rogue DHCP server.
2.  **Discovery**: When a legitimate client on the network needs to join or rejoin the network (e.g., during boot-up or lease renewal), it broadcasts a `DHCP DISCOVER` packet seeking configuration options.
3.  **Interception and Manipulation**: The rogue DHCP server, being on the same Layer 2 broadcast domain, responds to the `DHCP DISCOVER` with a `DHCP OFFER` packet. Crucially, the DHCP protocol allows for the inclusion of specific configuration options within the offer payload. The attacker configures the rogue server to include the `DNS Server` option (Option 6) within this packet.
4.  **The Deception**: The IP address specified in this option is that of the attacker's controlled DNS server rather than the legitimate enterprise DNS server.
5.  **Result**: If the rogue server responds faster than the legitimate DHCP server, or if the client is configured to accept the first available offer, the client accepts the configuration. It then updates its local network settings to direct all subsequent DNS queries to the malicious IP address provided by the attacker.
6.  **Impact**: Once the client is using the malicious DNS server, the attacker gains the ability to intercept, modify, or block DNS responses. This facilitates attacks such as phishing (by resolving legitimate domain names to attacker-controlled IP addresses), malware distribution, or eavesdropping on user activity.