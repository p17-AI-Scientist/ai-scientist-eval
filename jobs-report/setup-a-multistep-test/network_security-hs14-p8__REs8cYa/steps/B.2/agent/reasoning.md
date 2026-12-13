The user wants an answer to Question B.2 of a "Network Security" exam.
The question asks how clients in the same subnetwork as an attacker can be tricked into using a malicious DNS server.
I need to provide one attack vector and explain it rigorously.

Common attack vectors for DNS poisoning/manipulation within a local network:
1. DHCP Spoofing / Rogue DHCP Server: The attacker sends DHCP OFFER packets with a malicious DNS server IP address.
2. ARP Spoofing / ARP Cache Poisoning: The attacker poisons the ARP table of the default gateway, redirecting DNS traffic (or all traffic) to the attacker's machine, which then acts as a malicious DNS server.
3. DNS Spoofing (Local/Man-in-the-Middle): Intercepting DNS queries and replying with malicious responses (though the question asks about tricking clients into *using* a malicious server, not just getting malicious responses, but often the goal is the same. However, "using a malicious DNS server" implies the client thinks that server is the legitimate one configured by DHCP or static config).

The most direct answer to "tricked into using a malicious DNS server" is **DHCP Spoofing / Rogue DHCP Server**.
By responding to a client's DHCP DISCOVER/OFFER requests faster than the legitimate DHCP server, the attacker can provide an IP address configuration that includes a `DNS Server` option pointing to the attacker's malicious DNS server.

Another possibility is **ARP Spoofing** leading to a Man-in-the-Middle where the attacker intercepts DNS traffic, but the client isn't necessarily *configured* to use the attacker as the server, rather the attacker *intercepts* traffic meant for the legitimate server. The phrasing "tricked into using" strongly points to DHCP manipulation or DNS cache poisoning of the local resolver if the client uses one. But within the same subnetwork, DHCP is the standard mechanism for distribution of DNS server addresses.

Let's go with DHCP Spoofing (Rogue DHCP).

Explanation structure:
- Identify the attack: DHCP Spoofing / Rogue DHCP Server.
- Mechanism: The attacker sets up a rogue DHCP server on the local network.
- Process: When a client boots up or requests a lease (DHCP DISCOVER), it broadcasts this request. The rogue server responds with a DHCP OFFER packet.
- Malicious Content: The DHCP OFFER includes configuration options, specifically the `DNS Server` option (option 6), containing the IP address of the attacker's controlled DNS server.
- Result: The client accepts this configuration (since it arrives before or is preferred over the legitimate server's offer) and configures its network interface to send DNS queries to the malicious server.
- Impact: The attacker can now intercept, modify, or block DNS queries, leading to phishing, malware distribution, or eavesdropping.

I should write this in Markdown as requested.

Let's double check if there are other interpretations.
"DNS Spoofing" (local) usually refers to replying to specific queries.
"DHCP Spoofing" makes the client *use* a specific server for all queries. This fits "tricked into using a malicious DNS server" perfectly.

Another option: **Rogue Access Point (Wireless)**. If the network is Wi-Fi, the attacker sets up a rogue AP with the same SSID. Clients connect, and the attacker can act as the DNS server or route traffic through one. But the question says "same subnetwork", implying a LAN context, possibly wired or wireless, but DHCP is the protocol-agnostic way to push DNS config in IP networks.

I will formulate the response clearly.

**Attack Vector:** DHCP Spoofing (or Rogue DHCP Server).
**Explanation:**
1.  **Context**: In many local networks, clients rely on the Dynamic Host Configuration Protocol (DHCP) to automatically obtain their IP address configuration, including the IP addresses of the DNS servers to use.
2.  **Attack Execution**: The attacker places a device on the same subnetwork and configures it to act as a rogue DHCP server.
3.  **The Trick**: When a client on the network needs an IP address (e.g., upon startup or lease renewal), it broadcasts a `DHCP DISCOVER` message. The rogue DHCP server responds to this request with a `DHCP OFFER`.
4.  **Malicious Configuration**: Crucially, the DHCP protocol allows the inclusion of specific options in the configuration payload. The attacker configures the rogue server to include the "DNS Server" option (Option 6) in its offer, specifying the IP address of the attacker's malicious DNS server.
5.  **Outcome**: If the rogue server responds faster than the legitimate DHCP server, or if the client is configured to accept the first offer, the client accepts the configuration. It then updates its local network settings to route all DNS queries to the attacker-controlled IP address instead of the legitimate enterprise DNS servers.
6.  **Consequence**: The attacker now has full visibility and control over the client's DNS traffic, enabling interception, modification of records (leading to phishing or malware downloads), or blocking of specific services.

This looks solid and rigorous.

Final check of the prompt requirements:
- Write complete answer to `/app/answers/B.2.md`.
- Markdown format.
- Rigorous reasoning.
- One attack vector and explanation.

I will generate the text now.
