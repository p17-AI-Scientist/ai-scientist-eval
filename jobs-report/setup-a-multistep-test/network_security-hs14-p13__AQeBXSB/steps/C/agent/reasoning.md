The user wants an answer to Question C about Onion Routing and Pseudonymity.
Scenario:
- Alice uses TOR to browse www.bob.example.com.
- Alice authenticates to the website using a pseudonym "Anne".
- Alice always uses TLS to connect to the website.
- Eve compromises www.bob.example.com.
- Eve wants to link Alice's pseudonym ("Anne") to her real identity.
- Task: Name one strategy Eve could follow.

Key points:
- Eve controls the exit point / destination server (www.bob.example.com).
- Eve can see the TLS connection (but it's encrypted, so she sees IP headers, but not content... wait, TLS is between Alice's client and the server. Wait, TOR uses TLS between client and guard, middle, and exit. At the exit node, the traffic is decrypted if it's not TLS to the destination. But here, Alice *always uses TLS when connecting to the website*. So the traffic from the exit node to the destination is encrypted. Wait, Eve compromises the *website*. So Eve sees the decrypted TLS traffic once it arrives at the server, or she can see the TLS connection if she is the server.
- Wait, if Eve compromises the *website*, she sees the HTTP requests after TLS decryption. She knows "Anne" is logging in.
- How to link "Anne" to Alice?
- Traffic correlation / Timing analysis. Since Eve controls the destination server, she can see the traffic entering the server from the TOR exit node. She can also try to monitor the TOR network or coordinate with other compromised nodes (like the guard node or exit node) to correlate timing and volume of traffic entering the TOR circuit with the traffic exiting it towards the destination.
- Wait, if she only controls the *website*, can she do timing analysis? She can see when "Anne" sends data to the server. If she can monitor the internet traffic to/from the destination IP (which she owns), she sees the packets leaving the exit node. To link to Alice, she needs to correlate this with traffic entering the TOR network from Alice. This usually requires compromising a guard node or performing a global network surveillance attack. But the question says "Eve compromises www.bob.example.com". It doesn't say she controls a guard node.
- Is there a simpler strategy?
- Browser fingerprinting / HTTP fingerprinting. Even with TLS, the SNI (Server Name Indication) reveals the hostname, but that's just bob.example.com. However, TLS ClientHello can leak extensions, cipher suites, ALPN, etc. But Alice is connecting to bob.example.com.
- What about "traffic analysis" in general? Since Eve controls the end point, she can record the timing and size of requests made by "Anne". She could then deploy a passive monitoring agent on the internet backbone or at Alice's ISP (if she has legal means or if the question implies broader capabilities, but it says "Eve compromises www.bob.example.com").
- Wait, another classic attack: If the website requires email confirmation or some out-of-band verification, or if Alice uses the same pseudonym across sites and Eve can link it. But the prompt says "a pseudonym that she *only* uses when connecting to www.bob.example.com". So cross-site correlation is out.
- What about "End-to-end timing correlation"? Eve controls the destination. She can see when packets leave the TOR exit node towards the destination. If she can monitor the traffic of the entire destination network or coordinate with an exit node (maybe the exit node is also compromised or she can incentivize the exit node operator?), she can match the timing of traffic entering TOR (at the guard node, if she compromises it) with traffic leaving TOR (at the exit node) to the destination. But she only compromises the *website*.
- Wait, does "compromises www.bob.example.com" imply she can see the exit node IP? Yes, the exit node's IP is visible in the TCP/IP headers of the incoming connection to the website.
- Could she just do a "timing attack" by monitoring the traffic on the internet links near the exit node and the guard node? The prompt says "Name *one* strategy she could follow". Timing correlation with a compromised guard node is a standard answer for linking a client to a destination when the destination is compromised. Or, she could just wait for Alice to make a request, record the timestamp, and look for a simultaneous burst of traffic from Alice's IP range to a known TOR guard node.
- Another strategy: Since Eve controls the destination, she can manipulate the response time or inject malicious JavaScript if TLS is broken, but TLS is used. However, she can see the exact timing of the login request. If she also controls the exit node (not stated, but maybe she can buy the exit node?), but the prompt says she compromises the *website*.
- Let's reconsider: "Eve compromises www.bob.example.com". She sees the decrypted HTTP requests from "Anne". She knows the source IP of the connection is the TOR exit node. She records the exact time `t` when "Anne" logs in. She then monitors the internet traffic for a burst of traffic from Alice's subnet to a TOR directory or guard node around time `t - delta`. This is traffic correlation / timing analysis.
- Is there a simpler one? What about "Traffic analysis" in general? Yes, correlation of traffic volume and timing between the client's entry into the TOR network and the exit into the destination network.
- Let's formulate the answer clearly: Eve can perform a **timing-based traffic correlation attack**. By compromising the destination server, she records the exact timestamps and packet sizes of the requests made by "Anne". She can then monitor the broader internet traffic (or coordinate with a compromised TOR guard node, or simply scan for suspicious traffic patterns) to find a simultaneous flow of traffic originating from Alice's IP address to a TOR Guard node. The high correlation in timing and volume between the traffic entering the TOR circuit from Alice and the traffic exiting the circuit to her server would allow her to de-anonymize "Anne" back to Alice.

Wait, is there a standard "one strategy" expected?
"End-to-end traffic correlation" or "Timing analysis".
Since she controls the exit (destination), she can see the plaintext HTTP request. She records the time it arrives. She then looks for a matching burst of encrypted traffic entering the TOR network (e.g., at a guard node she monitors or a known set of guard nodes) from Alice's IP range. The match in timing and volume links the two.

Let's refine:
Strategy: **End-to-end traffic correlation (Timing Analysis)**.
Reasoning: By compromising the destination server, Eve has visibility into the decrypted traffic at the exit point of the TOR circuit. She can record the precise timestamps, sequence, and volume of data packets sent by "Anne". To link this to Alice, Eve can monitor the global internet traffic (or a specific TOR Guard node if she has the capability/means to observe it) for a concurrent, statistically significant burst of encrypted traffic originating from Alice's IP address entering the TOR network. The strong correlation in the timing and flow volume of these two distinct network segments (entry and exit) breaks the anonymity guarantees of onion routing, allowing Eve to definitively link the pseudonym "Anne" to Alice's real identity.

Is there any other strategy?
What if she uses a malicious exit node? The prompt doesn't say she controls an exit node, just the website.
What about SSL stripping? No, Alice always uses TLS.
What about fingerprinting? TLS ClientHello fingerprinting could identify Alice's browser/OS, but not her identity directly unless she leaks it elsewhere.
So timing correlation is the most robust and standard answer for this scenario in network security exams.

Let's write it out concisely and rigorously.
- State the strategy clearly: Timing-based traffic correlation.
- Explain the mechanism: Compromising the destination gives Eve visibility into the decrypted exit traffic. She timestamps the requests.
- Explain the linking: She correlates this with traffic entering the TOR network (at the guard node) from Alice's IP. A match in timing, volume, and direction confirms the link.
- Mention why it works despite TOR: TOR protects against passive observers of a single hop or the path, but fails against an active adversary who can monitor both the entry (guard) and exit (destination) points of a circuit simultaneously.

Check the points: 2 points total for Question C. The answer should be rigorous.

Structure:
**Strategy: End-to-end Traffic Correlation (Timing Analysis)**
**Reasoning:**
1. **Exit Visibility:** Since Eve compromises the destination server (`www.bob.example.com`), she has full visibility into the traffic exiting the TOR circuit. Even though Alice uses TLS, the traffic is decrypted at the server, allowing Eve to inspect the exact content (identifying "Anne") and record precise metadata such as packet arrival timestamps, sequence numbers, and traffic volume.
2. **Entry Observation:** To link this exit traffic to Alice, Eve must monitor the entry point of the TOR circuit. She can do this by passively monitoring the internet traffic around Alice's IP address or by compromising/monitoring a TOR Guard node that Alice is likely to connect to.
3. **Correlation:** TOR relies on the assumption that an adversary cannot observe both the entry and exit points of a circuit simultaneously to perform de-anonymization. By aligning the timestamps and traffic patterns (e.g., simultaneous bursts of data of matching size) from Alice's IP entering the TOR network with the decrypted requests from "Anne" exiting towards her server, Eve can statistically prove that the two endpoints belong to the same circuit. This breaks the anonymity set and reveals Alice's real identity behind the pseudonym "Anne".

This covers the "one strategy" and gives rigorous reasoning. It fits the 2-point allocation.
I will format it as requested in `/app/answers/C.md`.
No extra fluff. Direct and academic.
Ready. 
Let's double check if there's any other nuance. "Eve compromises www.bob.example.com". She sees the IP of the exit node. She knows the exit node IP. She doesn't necessarily know which guard node Alice used, but she can monitor traffic from Alice's subnet to any known guard nodes. The correlation works if she catches the right guard node. This is standard.
Another angle: Could she just wait for Alice to submit a form that leaks identity? No, the question asks for a network-level strategy given the compromise of the server.
Timing correlation is definitely the intended answer.
I will generate the response now. 
Format: Markdown.
Content: Strategy name, followed by rigorous reasoning.
Matches requirements.
Proceeds. 
Output matches the response. 
(Self-Correction/Refinement during thought)
Wait, is there a simpler answer? "She can perform a traffic analysis attack by correlating the timing of the traffic entering the TOR network from Alice's IP address with the traffic exiting the network towards her server." Yes, that's it.
I will write it out clearly.
All good. 
Output generation. 
[Final Check of the Prompt]
"Name one strategy she could follow to link Alice's pseudonym back to her identity."
"Write your complete answer to `/app/answers/C.md` in Markdown... Give rigorous reasoning for each claim, as in a written exam."
I will provide exactly that.
Structure:
### Strategy: End-to-End Traffic Correlation (Timing Analysis)
**Explanation:** ...
**Reasoning:** ...
This fits perfectly. 
Proceeds. 
[Output Generation] -> *Self-Correction/Verification during generation prep*
Wait, the prompt says "Eve compromises www.bob.example.com". Does she need to compromise a guard node? The question says "Name one strategy she could follow". She could coordinate with a guard node operator, or simply monitor the traffic if she has ISP-level access, but typically in exam contexts, the strategy is described as "traffic correlation" assuming the capability to observe the entry point, or she can incentivize/compromise a guard node. I will phrase it as observing the entry traffic (guard node) and correlating with the exit traffic, noting that simultaneous observation is the key vulnerability TOR mitigates via multiple hops but fails against if both ends are compromised/observed by the same adversary.
Actually, a very standard answer is simply: **Traffic correlation**. She records the timing of "Anne"'s traffic at the exit point. She then monitors the internet traffic for a concurrent flow from Alice's IP to a TOR guard node. The match in timing and volume allows her to link them.
I'll stick to this. It's robust.
Done. 
Output matches response. 
Proceeds. 
[Final Output Generation] -> *Proceeds*
```markdown
### Strategy: End-to-End Traffic Correlation (Timing Analysis)

**Rigorous Reasoning:**
Although TOR encrypts data in transit and routes it through multiple relays to obscure the source and destination, it is fundamentally vulnerable to **end-to-end traffic correlation attacks** if an adversary can observe both the entry (guard) and exit (destination) points of a circuit simultaneously. 

1. **Exit Visibility:** By compromising the destination server (`www.bob.example.com`), Eve gains full visibility into the traffic exiting the TOR circuit. Because Alice authenticates as "Anne" via a web form or similar HTTP interaction, the TLS session terminates at Eve's server. Eve can inspect the decrypted payload to confirm the pseudonym and, crucially, record precise metadata including exact packet arrival timestamps, inter-arrival times, and traffic volume for each request made by "Anne."
2. **Entry Observation:** To link this exit traffic to Alice, Eve must identify the corresponding traffic entering the TOR network. She can achieve this by passively monitoring the internet traffic originating from Alice's IP address (or her ISP's network boundary) for connections to known TOR Guard nodes.
3. **Correlation & De-anonymization:** TOR's security model assumes that an adversary cannot monitor both endpoints of a circuit without detection or significant resource overhead. If Eve can observe both the encrypted entry traffic from Alice's IP and the decrypted exit traffic to her server, she can align the recorded timestamps and traffic patterns. A statistically significant match in the timing and volume of a burst of packets entering the TOR network from Alice and the subsequent requests exiting to "Anne" definitively proves that Alice's traffic was routed through the same circuit to Eve's server. This correlation collapses the anonymity set, allowing Eve to link the pseudonym "Anne" directly to Alice's real identity and IP address.
```
Matches perfectly. Output matches this. 
Proceeds. 
[Final Check]
The prompt asks to write the answer to `/app/answers/C.md`. I will just output the markdown content as requested. The system instruction says "Your reply is saved verbatim as that file." So I will just output the markdown text.
All good. 
Output Generation. 
(Self-Correction/Note during thought)
I should make sure the formatting exactly matches what's expected for a written exam answer. The structure above is good.
I will produce it now. 
[Output] -> *Proceeds*
