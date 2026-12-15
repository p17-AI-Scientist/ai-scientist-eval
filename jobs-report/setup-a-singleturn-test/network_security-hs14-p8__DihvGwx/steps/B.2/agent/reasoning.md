The user wants me to answer Question B.2 from a university "Network Security" exam.
The question asks: "How can clients belonging to the same subnetwork as the attacking host be tricked into using a malicious DNS server? Give one attack vector and explain."
I need to write the answer in Markdown format and save it to `/app/answers/B.2.md`.
Wait, the prompt says "Your reply is saved verbatim as that file." So I just need to output the content of the file.

Question B.2 (2 points)
How can clients belonging to the same subnetwork as the attacking host be tricked into using a malicious DNS server? Give one attack vector and explain.

Attack vector: DHCP spoofing / Rogue DHCP server.
Explanation: If an attacker is on the same local network (subnetwork), they can set up a rogue DHCP server. When a client boots up or requests a lease, the rogue DHCP server replies with its own offered IP configuration, including the address of the malicious DNS server (option 6 in DHCP). Because DHCP requests are broadcast and the first reply is typically accepted by the client, the rogue server's response can win the race against the legitimate DHCP server, causing the client to use the attacker's DNS server. This allows the attacker to intercept, modify, or spoof DNS responses.

Another vector: ARP spoofing/poisoning combined with a rogue DNS server (or DNS redirect). But DHCP spoofing is a very direct way to *trick them into using a malicious DNS server*.
Another vector: DNS rebinding? No, that's for browsers.
Another vector: NDP spoofing (in IPv6) or ARP poisoning.
Let's stick with DHCP spoofing (Rogue DHCP Server). It's a classic L2 attack for DNS redirection.

Let's structure the answer clearly.
Attack Vector: Rogue DHCP Server (DHCP Spoofing).
Explanation:
1. Clients on a subnetwork typically obtain their IP configuration, including DNS server addresses, via DHCP broadcasts.
2. An attacker on the same subnetwork can run a rogue DHCP server that listens for DHCPDISCOVER messages.
3. The attacker sends a DHCPOFFER packet containing a crafted response that specifies the attacker's own DNS server address in the DNS Server Option (Option 6).
4. Since DHCP clients generally accept the first valid offer they receive, the rogue offer often outcompetes the legitimate DHCP server.
5. Consequently, the client configures its network stack to use the malicious DNS server, allowing the attacker to perform DNS spoofing, cache poisoning, or traffic interception.

Check point value: 2 points. The explanation is thorough and rigorous.

Let's verify if there's any other standard answer expected. "clients belonging to the same subnetwork as the attacking host" -> L2 attack. DHCP spoofing is the textbook answer for redirecting DNS usage locally. ARP poisoning could also redirect DNS queries if the attacker runs a local DNS proxy, but DHCP spoofing explicitly *tricks them into using a malicious DNS server* by handing out the attacker's IP as the DNS server. Both are valid, but DHCP spoofing is more direct for "using a malicious DNS server". I'll describe DHCP spoofing clearly.

I will format it as requested: Markdown.
I'll output just the content.

Content:
### Attack Vector: Rogue DHCP Server (DHCP Spoofing)

**Explanation:**
Clients on a local subnetwork typically rely on the Dynamic Host Configuration Protocol (DHCP) to automatically obtain their network configuration, which includes the IP addresses of authoritative DNS resolvers. An attacker residing on the same subnetwork can exploit this trust model through the following steps:

1. **Setup:** The attacker deploys a rogue DHCP server on the local network.
2. **Discovery:** When a client (or a newly connected device) broadcasts a `DHCPDISCOVER` packet to locate a DHCP server, the attacker's rogue server intercepts or concurrently receives this broadcast.
3. **Malicious Offer:** The rogue server responds with a `DHCPOFFER` packet that includes a crafted DNS Server Option (Option 6), explicitly listing the attacker's own DNS server IP address.
4. **Race Condition Exploitation:** Standard DHCP client implementations typically accept the first valid `DHCPOFFER` they receive. Unless the legitimate DHCP server has a significant timing/network advantage, the rogue offer wins the race.
5. **Configuration:** The client accepts the malicious DNS IP and configures its network stack to route all DNS queries to the attacker. 

Once the client is tricked into using the malicious DNS server, the attacker can perform DNS spoofing, cache poisoning, or intercept and modify DNS responses to redirect users to phishing sites or other malicious infrastructure, completely bypassing the enterprise's intended DNS security controls.

This covers the "how" and "explain" requirements rigorously. Matches exam style.
I will produce exactly this text.
No extra fluff.
Done. 
Let's double check if there are other vectors. ARP spoofing + local DNS redirect is also valid, but DHCP spoofing is more direct for "using a malicious DNS server". I'll stick with DHCP spoofing.
The prompt says "Give one attack vector and explain."
I will write it out carefully.
All good.
Proceeding. 
Output matches the requested format.
File: `/app/answers/B.2.md` -> I just output the text.
Ready. 
Self-Correction/Refinement during thought: 
Should I mention ARP spoofing as an alternative or just stick to one? The prompt says "Give one attack vector". I'll give exactly one. DHCP spoofing is perfect.
I will ensure the formatting is clean Markdown.
Done. 
Output Generation. 
[Output matches the response]
```markdown
### Attack Vector: Rogue DHCP Server (DHCP Spoofing)

**Explanation:**
Clients on a local subnetwork typically rely on the Dynamic Host Configuration Protocol (DHCP) to automatically obtain their network configuration, which includes the IP addresses of authoritative DNS resolvers. An attacker residing on the same subnetwork can exploit this trust model through the following process:

1. **Server Deployment:** The attacker sets up a rogue DHCP server on the local network segment.
2. **Client Request:** When a client boots up or requests a lease, it broadcasts a `DHCPDISCOVER` message to find an available DHCP server.
3. **Malicious Offer:** The attacker's rogue server intercepts this broadcast (or operates on the same broadcast domain) and replies with a `DHCPOFFER` packet. Crucially, this packet contains a crafted DNS Server Option (Option 6) that specifies the attacker's own DNS server IP address instead of the legitimate enterprise DNS server.
4. **Race Condition:** Standard DHCP clients are designed to accept the first valid `DHCPOFFER` they receive. Unless the legitimate DHCP server has a decisive latency advantage, the rogue offer typically wins the race.
5. **Configuration Hijack:** The client accepts the malicious configuration and reconfigures its network stack to route all DNS queries to the attacker's DNS server.

**Security Impact:** Once the victim client is configured to use the malicious DNS server, the attacker gains the ability to intercept, modify, or completely spoof DNS responses. This allows for DNS cache poisoning, redirection to phishing/malware sites, or denial-of-service against specific domains, effectively bypassing the enterprise's intended DNS resolution and security policies.
```
This looks solid. Matches the 2-point requirement. Rigorous reasoning provided. Exact content.
Proceeds. 
Output matches response. 
(Self-Correction/Verification during generation prep)
Wait, the prompt says "Only this file is graded." and "Your reply is saved verbatim as that file."
I will just output the markdown content directly.
No extra text.
Done. 
Proceeds. 
[Output Generation] -> *Proceeds*
