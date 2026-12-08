The user wants me to answer Question B.1 from a "Network Security" exam.
Question: For the convenience of their laptop users, an enterprise allows recursive queries towards their resolver not only from inside the company, but also from the Internet. Give two reasons why this is a security problem for this enterprise and explain.

Reasons why allowing recursive queries from the internet is a security problem:
1. Open Resolver Attack / DNS Amplification Attack: The resolver can be abused by attackers to reflect and amplify DDoS attacks. Attackers send spoofed queries with the victim's IP as the source, and the resolver sends large responses to the victim.
2. Information Disclosure / Cache Poisoning / Privacy: Allowing external queries exposes the resolver's cache, which may contain sensitive internal information (e.g., internal domain names being resolved). It also increases the attack surface for cache poisoning attacks from the internet. Also, it reveals internal network structure.

Let's refine these points for a rigorous exam answer.
Reason 1: DDoS Amplification/Reflection Attack. The resolver becomes an open recursive resolver. Attackers can send DNS queries with a spoofed source IP address (the target's IP) to the resolver. The resolver then sends the large response to the target, causing a high volume of traffic (amplification factor can be high) and overwhelming the target's network (DoS attack).
Reason 2: Information Leakage / Internal Network Discovery. Recursive resolvers typically cache responses. If external users can query the resolver, they can potentially probe the resolver's cache to discover internal domain names, IP addresses, or services used by the enterprise. This information can be used for further targeted attacks against the enterprise.
Reason 3 (alternative): Cache Poisoning. Exposing the resolver to the internet increases the attack surface for cache poisoning attacks, as there are more potential attackers who can attempt to inject malicious DNS records into the resolver's cache.

I will formulate a concise, rigorous answer covering two main reasons: DDoS amplification and Information leakage/privacy.

Structure of the answer:
1. Open Resolver / DNS Amplification DDoS Attack
2. Information Disclosure / Internal Network Reconnaissance

Let's draft it carefully.

**Reason 1: DNS Amplification and Reflection DDoS Attacks**
By allowing recursive queries from the Internet, the enterprise's DNS resolver becomes an "open resolver." Attackers can exploit this by sending crafted DNS queries with a spoofed source IP address (the IP of the target they wish to attack) to the resolver. The resolver processes the query and sends a typically much larger DNS response directly to the spoofed target. This allows attackers to amplify their attack traffic (often by a factor of 10x to 50x or more) and reflect it off the enterprise's server, potentially causing a severe Denial-of-Service (DoS) attack against the victim or overwhelming the enterprise's own network bandwidth.

**Reason 2: Information Disclosure and Internal Network Reconnaissance**
Recursive resolvers cache the responses to DNS queries they process. If the resolver is accessible from the Internet, malicious actors can send specific queries to probe the resolver's cache or force it to resolve internal enterprise domain names. By analyzing the responses (e.g., response times, existence of records, or specific error codes), an attacker can perform reconnaissance to map out the enterprise's internal network topology, discover internal hostnames, and identify critical infrastructure. This information leakage compromises the confidentiality of the enterprise's internal network structure and aids in planning more targeted attacks.

Check against requirements: "Give two reasons why this is a security problem for this enterprise and explain." "Write your complete answer to `/app/answers/B.1.md` in Markdown... rigorous reasoning..."

The draft looks solid. I will output it directly.
No extra fluff. Just the markdown content.
I'll format it clearly.
Done. 
Self-Correction/Verification during thought:
- Is cache poisoning a better second point? Information disclosure is very specific to "enterprise" context (internal names). Cache poisoning is valid but info disclosure is more direct to "enterprise security problem". I'll stick with info disclosure/reconnaissance. Actually, I can mention both cache poisoning and info disclosure, but the prompt asks for two reasons. I'll stick to the two strongest ones.
- DDoS amplification is definitely #1.
- Information leakage is #2.
- Both are standard textbook answers for open resolvers.

Output matches the draft.
Proceeds. 
Generating response. 
Note: The prompt says "Write your complete answer to `/app/answers/B.1.md` in Markdown". I will just provide the markdown content.
I will ensure it's strictly the answer.
Ready. 
Output matches the response. 
[Done] 
Output Generation. 
```markdown
**1. DNS Amplification and Reflection DDoS Attacks**
Allowing recursive queries from the Internet turns the enterprise's DNS server into an "open resolver." Attackers can exploit this by sending DNS queries with spoofed source IP addresses (targeting a victim) to the resolver. The resolver processes these queries and sends the often significantly larger DNS responses directly to the spoofed target. This facilitates reflection and amplification Denial-of-Service (DDoS) attacks, where the attacker leverages the resolver's bandwidth and response size to overwhelm the victim's network infrastructure. Furthermore, this can consume the enterprise's own egress bandwidth and strain its network resources.

**2. Information Disclosure and Internal Reconnaissance**
Recursive resolvers cache responses to optimize subsequent queries. When exposed to the Internet, the resolver becomes an attack surface for cache probing and internal network mapping. Malicious actors can send queries for internal domain names (e.g., `server.internal.corp`) to determine if they exist, infer the network topology, or discover sensitive internal hostnames and IP addresses by analyzing response times or records. This leakage of internal infrastructure details compromises the confidentiality of the enterprise's network and provides threat actors with valuable intelligence for planning targeted, low-level attacks such as direct exploitation of discovered services.
```
Wait, the prompt says "Only this file is graded." and asks me to write the answer. I will just output the markdown text as requested.
All good. 
Proceeding. 
[Output Generation] -> *Self-Correction/Refinement during generation prep*: I'll make sure the formatting strictly follows the prompt's request for an exam answer. The prompt asks for Markdown. I will provide exactly that.
Done. 
Output matches response. 
[Final Check]
Question B.1 asks for two reasons.
Reason 1: Open resolver -> DDoS amplification.
Reason 2: Open resolver -> Information leakage/cache probing.
Both explained rigorously.
Matches network security curriculum.
Ready. 
Output Generation. 
*(Note: I will output just the markdown content as instructed.)*
