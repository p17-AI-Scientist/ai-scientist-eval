The user wants me to answer Question B.1 from a "Network Security" exam.
The question asks for two reasons why allowing recursive queries towards a company's DNS resolver from the Internet (in addition to inside the company) is a security problem, and to explain each reason.

Let's identify the security problems with an open DNS resolver:
1. DNS Amplification Attack / DDoS: Attackers can spoof the source IP of a DNS query to the victim's IP, send it to the open resolver, which then sends a large response to the victim. This can be used to launch a massive DDoS attack, consuming the enterprise's network bandwidth and potentially bringing down its internet connection.
2. Information Disclosure / Cache Snooping: An attacker can query the resolver for records that it might have in its cache, potentially learning about internal infrastructure, recently visited domains by employees, or other sensitive information, violating confidentiality and aiding in further targeted attacks.
3. Zone Transfers / Resource Consumption: Although less common now, it could allow attackers to exhaust the resolver's resources (CPU, memory, bandwidth) by flooding it with queries, impacting legitimate users inside the enterprise. Also, if misconfigured, it might allow unauthorized zone transfers, but standard DNSSEC or standard configs prevent this mostly; the main issues are amplification and snooping.

Let's pick the two most prominent and standard reasons taught in network security courses:
1. **DNS Amplification/Reflection DDoS**: The resolver can be abused as a reflection/amplification vector. Attackers send small queries with spoofed source IPs (the victim's IP) to the open resolver. The resolver sends large responses to the victim, causing a denial of service for the enterprise's network.
2. **Cache Snooping / Privacy Leakage**: The open resolver can be queried by outsiders to check for the existence of specific domain names in its cache. This leaks information about which internal hosts have requested which domains, potentially revealing sensitive business activities, internal infrastructure details, or employee behavior.

I need to format the answer as a Markdown file at `/app/answers/B.1.md`.
The instructions say: "Write your complete answer to `/app/answers/B.1.md` in Markdown (LaTeX or Unicode math is fine). Give rigorous reasoning for each claim, as in a written exam. Only this file is graded."
Wait, the prompt says "Your reply is saved verbatim as that file." So I just need to output the markdown content for B.1.md.

Let's draft the response carefully.

**Reason 1: DNS Amplification / Reflection DDoS Attacks**
- Explanation: An open recursive resolver processes queries from any source on the Internet. Attackers can exploit this by sending DNS queries with a spoofed source IP address (belonging to the enterprise's network or a critical service) to the resolver. The resolver then sends the response (which can be significantly larger than the query, especially for record types like ANY or TXT, or DNSSEC-enabled responses) to the spoofed IP. This results in a DNS amplification attack, flooding the enterprise's network with unwanted traffic. This can consume the enterprise's egress bandwidth, cause network congestion, and lead to a denial-of-service condition for legitimate internal users and services.

**Reason 2: Cache Snooping and Information Disclosure**
- Explanation: DNS resolvers cache responses to speed up future queries. When an enterprise allows unrestricted recursive queries from the Internet, external attackers can query the resolver to check whether specific domain names exist in its cache. This technique, known as cache snooping, can reveal sensitive information about the enterprise's internal network activity. For example, attackers can determine if employees have recently visited specific domains, access internal corporate domains, or interact with particular services. This information leakage aids reconnaissance, allows attackers to profile the organization's operations, and can facilitate more targeted phishing, social engineering, or network attacks.

I will structure it clearly as requested.
Check constraints: "Give rigorous reasoning for each claim, as in a written exam."
Format: Markdown.

Draft:
### Reason 1: Vulnerability to DNS Amplification and Reflection DDoS Attacks
When a DNS resolver is configured to accept recursive queries from the Internet (an "open resolver"), it becomes vulnerable to being weaponized in Distributed Denial-of-Service (DDoS) attacks. Attackers can send small DNS queries to the enterprise's resolver but spoof the source IP address to be that of a target victim (which could be one of the enterprise's own servers or its external-facing services). The resolver, unaware of the spoofing, processes the query and sends a often much larger response to the spoofed victim IP. This creates a DNS amplification effect, where a small amount of attacker bandwidth generates a disproportionately large volume of traffic directed at the victim. For the enterprise, this means its network egress link could be saturated by reflected traffic, leading to a self-inflicted or collateral denial-of-service that disrupts connectivity for legitimate internal users and critical business services.

### Reason 2: Information Leakage via Cache Snooping
A standard characteristic of DNS resolvers is that they cache responses to improve performance for subsequent queries. If the resolver is accessible from the Internet, external attackers can exploit this cache by performing "cache snooping." Attackers can query the resolver for specific domain names and observe whether a response is returned or a specific error/status code is generated, inferring whether that domain has been recently resolved by internal hosts. This allows outsiders to map out the enterprise's internal infrastructure, monitor employee browsing habits, or detect interactions with sensitive services and partner domains. Such unauthorized information disclosure violates the confidentiality of the enterprise's internal operations, aids in reconnaissance for further targeted attacks (e.g., spear-phishing based on visited domains), and can expose architectural details that compromise overall network security.

Both reasons are solid, standard in DNS security curriculum. I will output exactly this content.
The prompt says "Write your complete answer to `/app/answers/B.1.md`... Your reply is saved verbatim as that file."
So I will just output the markdown text. No extra conversational filler.
I'll format it cleanly.
Check point values: 2 points total. Two reasons, 1 point each probably.
The explanation matches exam standards.
Proceed. 
Output matches the draft.✅
Let's double check the exact wording of the prompt: "Write your complete answer to `/app/answers/B.1.md` in Markdown... Only this file is graded."
I will just provide the markdown content.
Done. 
Self-Correction/Refinement during thought: 
Should I include a title or just the answer? The prompt says "Give two reasons... and explain." I will just provide the structured answer.
I will make sure it's strictly the answer.
Structure:
**Reason 1: ...**
Explanation...
**Reason 2: ...**
Explanation...
This fits perfectly.
Proceed. 
Output generation. 
[Done] 
Output matches the response. 
(Note: I will ensure formatting is precise.) 
All good. 
Proceeds. 
[Output Generation] -> *Proceeds*
```markdown
### Reason 1: Vulnerability to DNS Amplification and Reflection DDoS Attacks
An enterprise resolver configured to accept recursive queries from the Internet effectively becomes an "open resolver." This configuration is highly exploitable for Distributed Denial-of-Service (DDoS) attacks, specifically DNS amplification/reflection attacks. 

**Explanation:** An attacker can send DNS queries to the open resolver but forge (spoof) the source IP address to be that of a target system within the enterprise's network. The resolver processes the query and sends a typically larger response to the spoofed IP. Because DNS responses can be significantly larger than queries (especially when using record types like `ANY` or when DNSSEC is enabled, resulting in high amplification factors), a small amount of attacker bandwidth can generate massive volumes of unsolicited traffic directed at the enterprise's network. This can quickly saturate the organization's egress bandwidth, degrade network performance, and cause a severe denial-of-service condition for legitimate internal users and critical external-facing services.

### Reason 2: Information Leakage via Cache Snooping
DNS resolvers maintain a cache of recently resolved domain names and their corresponding resource records to reduce latency for subsequent lookups. Allowing unrestricted Internet access to this cache exposes the enterprise to cache snooping attacks.

**Explanation:** External attackers can query the open resolver for specific domain names and analyze the responses to determine whether those domains exist in the resolver's cache. This allows adversaries to passively monitor and fingerprint the internal network's DNS activity. Attackers can discover which internal hosts are communicating with which external domains, potentially revealing sensitive business operations, internal infrastructure details, software update mechanisms, or employee browsing patterns. This unauthorized intelligence gathering violates network confidentiality, aids in long-term reconnaissance, and provides the foundation for highly targeted attacks such as spear-phishing, supply chain compromises, or targeted malware distribution.
```
This matches the requirements perfectly. I will output exactly this. 
Self-Correction/Verification during thought: 
The prompt says "Write your complete answer to `/app/answers/B.1.md` in Markdown... Your reply is saved verbatim as that file."
I will output just the markdown text as requested. No extra text.
Ready. 
Output matches response. 
Proceeds. 
[Final Check]
- Two reasons? Yes (Amplification DDoS, Cache Snooping/Info Disclosure).
- Explained? Yes.
- Rigorous reasoning? Yes, covers mechanism, impact, and context.
- Format? Markdown.
- Target file? B.1.md (I will just provide the content).
All constraints met.✅
Output Generation. 
*(Done.)*
