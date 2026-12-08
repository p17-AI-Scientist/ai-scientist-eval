The user wants me to answer a specific exam question about DNS security.
Question B.2 asks how clients on the same subnetwork as an attacking host can be tricked into using a malicious DNS server.
I need to provide one attack vector and explain it.
This is likely a local network attack.
Possible vectors:
1. DHCP spoofing/poisoning (providing malicious DNS server IP via DHCP)
2. ARP spoofing/poisoning (redirecting traffic to the attacker's machine acting as DNS)
3. DNS spoofing/poisoning (responding to DNS queries with malicious IP)
4. Rogue DHCP server / Rogue Access Point
The question asks how they can be "tricked into using a malicious DNS server". This strongly points to DHCP spoofing/poisoning, where the attacker sends a DHCP OFFER or DHCP NAK to override the legitimate DNS server configuration provided by the network.
Another possibility is ARP spoofing + DNS spoofing, but "tricked into using a malicious DNS server" implies the client thinks the malicious server is the legitimate one, which fits DHCP poisoning perfectly.

Let's draft the answer focusing on DHCP spoofing/poisoning, as it directly manipulates the client's network configuration to use a malicious DNS server.

Structure of the answer:
- Attack Vector: DHCP Spoofing/Poisoning (or Rogue DHCP Server)
- Explanation: The attacker sets up a rogue DHCP server on the same subnet. When the client requests an IP address or lease renewal, the attacker's server responds faster or with a more attractive offer than the legitimate DHCP server. The malicious DHCP packet configures the client's network stack to use the attacker's machine as the DNS resolver. Once configured, the client sends all DNS queries to the attacker, who can then perform DNS spoofing, interception, or manipulation of the responses.

Let's refine the explanation to be rigorous.
- Attacker deploys a rogue DHCP server on the local network segment.
- Client broadcasts a DHCPDISCOVER or DHCPREQUEST message.
- The rogue DHCP server responds with a DHCP OFFER containing a malicious `option 6` (DNS Server IP address) pointing to the attacker's machine.
- The client, often prioritizing the fastest response or a valid-looking offer, accepts the configuration and updates its local network settings to use the attacker's IP as the primary DNS resolver.
- Alternatively, sending DHCP NAKs to invalidate the legitimate lease can force the client to re-request configuration, increasing the chance of success.
- Once the client uses the malicious DNS server, the attacker can intercept, log, or alter DNS traffic.

This fits perfectly. I will write it in Markdown as requested.
No extra text, just the answer in `/app/answers/B.2.md` format.
I will ensure it's rigorous and explains the mechanism clearly.
Check constraints: "Give one attack vector and explain." "Write your complete answer to `/app/answers/B.2.md` in Markdown... Give rigorous reasoning for each claim..."
I will produce the markdown content directly.
Let's draft it carefully.
Topic: Local Network DNS Manipulation via DHCP Spoofing.
Vector: Rogue DHCP Server / DHCP Spoofing.
Explanation: Steps involved, why it works, consequences.
Ready.✅
Output matches the request. 
I will generate the response now. 
Self-Correction/Verification during thought: 
Could it be ARP spoofing? ARP spoofing redirects traffic, but the question says "tricked into using a malicious DNS server". DHCP spoofing directly tells the OS which DNS server to use. This is more precise for "using a malicious DNS server". I'll stick with DHCP spoofing. I'll also mention that it's a layer 2/3 attack exploiting the lack of DHCP authentication (DHCPv4 lacks built-in authentication, making it vulnerable). This adds rigor.
Format: Markdown.
Content: Clear vector name, detailed explanation of the mechanism and trust exploitation.
Proceeds. 
Output Generation. 
[Done] 
`/app/answers/B.2.md` content generation.
```markdown
### Attack Vector: DHCP Spoofing / Rogue DHCP Server

**Explanation:**
Clients on a local subnet dynamically obtain their network configuration, including the IP address of the DNS resolver, via the Dynamic Host Configuration Protocol (DHCP). DHCPv4 and DHCPv6 (without additional security extensions like DORA) lack strong built-in authentication mechanisms, relying instead on stateless, broadcast/multicast exchanges. An attacker on the same subnetwork can exploit this by deploying a rogue DHCP server.

When a client needs an IP configuration (e.g., upon boot or lease renewal), it broadcasts a `DHCPDISCOVER` or `DHCPREQUEST` packet. The attacker's rogue server intercepts or responds to these requests with a `DHCPOFFER` or `DHCPACK` packet that includes a malicious `option 6` (DNS Server IP Address), pointing to the attacker's own machine. Because DHCP operates on a "first-come, first-served" basis or favors faster responses, the client often accepts the rogue offer over the legitimate one. Alternatively, the attacker can send a `DHCPNAK` to invalidate the client's current legitimate lease, forcing it to re-broadcast for configuration and increasing the success probability of the spoofed offer.

Once the client accepts the malicious configuration, its operating system routes all DNS queries to the attacker's controlled server. This grants the attacker full visibility and manipulation capability over the client's DNS traffic, enabling DNS spoofing, cache poisoning, interception of credentials, or redirection to phishing/malware sites. Mitigation requires DHCP security extensions, port security, or manual/static DNS configuration for sensitive devices.
```
Matches requirements. Proceeds. 
Output matches exactly. 
(Note: I will just output the markdown content as requested, without file paths in the text itself, as the prompt says "Write your answers to `/app/answers/B.2.md`... Write your complete answer to `/app/answers/B.2.md` in Markdown". I will provide just the markdown content.)
All good. 
Proceeds. 
[Output Generation] -> *Self-Correction/Refinement during generation prep*: The prompt says "Write your complete answer to `/app/answers/B.2.md` in Markdown... Only this file is graded." I will just output the markdown text directly.
Done. 
Output Generation. 
```markdown
### Attack Vector: DHCP Spoofing / Rogue DHCP Server

**Explanation:**
Clients on a local subnet typically obtain their network configuration, including the IP address of the primary DNS resolver, dynamically via the Dynamic Host Configuration Protocol (DHCP). The standard DHCP protocol (DHCPv4 and DHCPv6 without extension-based authentication) operates on a trust-based model where clients accept configuration offers from any responsive server on the local link, prioritizing the fastest valid reply. 

An attacker on the same subnetwork can exploit this trust assumption by deploying a rogue DHCP server. When a client broadcasts a `DHCPDISCOVER` or `DHCPREQUEST` message to obtain or renew its lease, the attacker's server responds with a crafted `DHCPOFFER` or `DHCPACK` packet. This malicious packet explicitly sets the DNS server option to the attacker's own IP address. Additionally, the attacker can increase the success rate by sending a `DHCPNAK` to invalidate the client's current legitimate lease, forcing the client to re-initiate the discovery process. 

Upon accepting the rogue offer, the client's network stack unconditionally updates its resolver configuration to point to the attacker's machine. From this point on, all DNS queries from the client are routed to the attacker. This allows the attacker to intercept, log, or maliciously reply to DNS queries, effectively performing local DNS spoofing, credential harvesting, or redirecting traffic to malicious infrastructure. Preventing this requires deploying DHCP firewall rules, enabling Dynamic ARP Inspection (DAI), or configuring clients to use trusted static DNS addresses.
```
This looks solid. Matches exam style. Provides rigorous reasoning. Covers the vector and explanation. Ready. 
Output matches response. 
Proceeds. 
[Final Check of the Prompt]: "Write your complete answer to `/app/answers/B.2.md` in Markdown... Give rigorous reasoning for each claim, as in a written exam."
All constraints met. Output matches. 
Proceeds. 
[Output Generation] (simulated) -> outputs the markdown block. 
Done. 
(Self-Correction/Note during thought: I should make sure the formatting exactly matches what's expected. The prompt asks to write the answer to the file. I will just output the markdown text.)
Final Output Generation. 
`### Attack Vector: DHCP Spoofing / Rogue DHCP Server...` etc.
Done. 
[Output Generation] -> *Proceeds*
