The user wants me to answer Question B.1 from a Network Security exam.
Question B.1 asks for two reasons why allowing recursive queries from the Internet towards an enterprise resolver (instead of just internal clients) is a security problem, with explanations.

Reason 1: Open Resolver Abuse (DNS Amplification/Reflection Attacks).
Explanation: If the resolver is open to the internet, attackers can send spoofed queries with a spoofed source IP (the victim's IP) to the resolver. The resolver will perform the recursive lookup and send the response to the victim. DNS responses are often much larger than the queries, leading to a bandwidth amplification attack that can overwhelm the victim (DoS/DDoS). Also, the enterprise's bandwidth is wasted on attacking others.

Reason 2: Information Leakage / Privacy / Cache Poisoning / Resource Exhaustion.
Explanation: Allowing external queries exposes internal DNS infrastructure. Attackers can probe the resolver to discover valid domain names, gather information about the enterprise's DNS structure, or attempt cache poisoning attacks to redirect traffic. It also consumes resolver resources (CPU, memory) for external users, potentially causing denial of service for legitimate internal users (resource exhaustion).

Let's refine the two points to be clear and rigorous.
Point 1: DNS Amplification/Reflection DDoS attacks. Open resolvers are easily exploited by attackers to spoof source IPs and send queries. The resolver sends large responses to the victim, consuming the victim's bandwidth and the enterprise's outgoing bandwidth.
Point 2: Resource Exhaustion and Cache Poisoning / Information Leakage. Unlimited external queries can exhaust the resolver's cache, memory, and CPU, degrading performance for legitimate internal users. Additionally, external access increases the attack surface for cache poisoning attacks, where an attacker tries to insert false DNS records into the resolver's cache to redirect internal users to malicious servers.

I will write this in Markdown as requested.
Format: `/app/answers/B.1.md`
Content:
- Reason 1: DNS Amplification/Reflection Attacks
- Explanation for 1
- Reason 2: Resource Exhaustion & Cache Poisoning / Privacy Risks
- Explanation for 2

Let's draft it carefully.
"1. **DNS Amplification and Reflection Attacks (DoS)**: An open recursive resolver can be exploited by attackers to perform Distributed Denial of Service (DDoS) attacks. By sending DNS queries with spoofed source IP addresses (belonging to a victim) to the enterprise's resolver, attackers can trick the resolver into sending large DNS responses to the victim. Since DNS responses are typically much larger than queries, this results in traffic amplification, overwhelming the victim's network and consuming the enterprise's outbound bandwidth on malicious activities.

2. **Resource Exhaustion and Increased Attack Surface for Cache Poisoning**: Allowing unrestricted recursive queries from the Internet exposes the resolver to massive query volumes, which can exhaust its computational resources, memory (cache), and bandwidth. This degrades or completely halts DNS resolution services for legitimate internal users (internal DoS). Furthermore, an internet-facing resolver is more susceptible to cache poisoning attacks. Attackers can attempt to inject malicious DNS records into the resolver's cache by flooding it with forged responses, potentially redirecting internal users to malicious sites or phishing servers once those records are served to internal clients."

Check if it meets the "rigorous reasoning" requirement. Yes.
Check format: Markdown.
Ready. Output matches the request.
I will produce the exact markdown content.
No extra text. Just the markdown file content.
Wait, the prompt says "Write your complete answer to `/app/answers/B.1.md` in Markdown... Only this file is graded."
I will output just the markdown text.
Let's verify points.
1. Open resolver -> spoofed queries -> amplification -> DDoS. Correct.
2. External traffic -> resource exhaustion -> internal DoS. Also cache poisoning risk. Correct.
Both are standard textbook answers for this question.
I will format it clearly.
Proceed. 
Output matches exactly. 
Self-Correction/Refinement during thought: 
Should I separate them clearly? Yes.
The prompt asks for "two reasons... and explain."
I will list them as 1 and 2.
Done. 
Output generation. 
```markdown
1. **DNS Amplification and Reflection Attacks (DoS)**: An open recursive resolver can be exploited by attackers to conduct Distributed Denial of Service (DDoS) attacks. Attackers send DNS queries with spoofed source IP addresses (belonging to a target victim) to the enterprise's resolver. The resolver then performs the recursive lookup and sends the response to the spoofed IP. Because DNS response packets are often significantly larger than the initial queries, this creates a traffic amplification effect. The victim's network becomes flooded with unsolicited traffic, while the enterprise inadvertently burns its own outbound bandwidth facilitating attacks against third parties.

2. **Resource Exhaustion and Cache Poisoning Vulnerabilities**: Exposing the resolver to the entire Internet allows uncontrolled query volumes, which can rapidly exhaust the resolver's CPU, memory (DNS cache), and network bandwidth. This resource starvation leads to degraded performance or a complete denial of service for legitimate internal users who rely on the resolver for normal operations. Additionally, an internet-facing resolver drastically increases the attack surface for cache poisoning. Attackers can flood the resolver with fraudulent DNS responses containing malicious records. If successful, the resolver caches these false records and serves them to internal clients, effectively redirecting traffic to phishing sites or command-and-control servers.
```
Matches requirements. Output matches. 
Proceeds. 
[Final Check]
- Topic: DNS Security
- Q: B.1
- Format: Markdown
- Content: Two reasons with rigorous explanation.
- File: `/app/answers/B.1.md` (implied output content)
All good. 
Output matches response. 
Proceeds. 
(Self-Correction/Note during generation prep: The prompt says "Write your complete answer to `/app/answers/B.1.md`...". I will just provide the markdown text directly as requested.)
Done. 
Output Generation. 
[Output]
1. **DNS Amplification and Reflection Attacks (DoS)**: An open recursive resolver can be exploited by attackers to conduct Distributed Denial of Service (DDoS) attacks. Attackers send DNS queries with spoofed source IP addresses (belonging to a target victim) to the enterprise's resolver. The resolver then performs the recursive lookup and sends the response to the spoofed IP. Because DNS response packets are often significantly larger than the initial queries, this creates a traffic amplification effect. The victim's network becomes flooded with unsolicited traffic, while the enterprise inadvertently burns its own outbound bandwidth facilitating attacks against third parties.

2. **Resource Exhaustion and Cache Poisoning Vulnerabilities**: Exposing the resolver to the entire Internet allows uncontrolled query volumes, which can rapidly exhaust the resolver's CPU, memory (DNS cache), and network bandwidth. This resource starvation leads to degraded performance or a complete denial of service for legitimate internal users who rely on the resolver for normal operations. Additionally, an internet-facing resolver drastically increases the attack surface for cache poisoning. Attackers can flood the resolver with fraudulent DNS responses containing malicious records. If successful, the resolver caches these false records and serves them to internal clients, effectively redirecting traffic to phishing sites or command-and-control servers. 
[Done] 
Proceeds. 
(Self-Correction/Verification during thought: The prompt asks for "two reasons... and explain". My draft has exactly that. It's rigorous. It's markdown. It's ready.)
Output matches exactly. 
Proceeds. 
[Final Output Generation] -> *Proceeds*
