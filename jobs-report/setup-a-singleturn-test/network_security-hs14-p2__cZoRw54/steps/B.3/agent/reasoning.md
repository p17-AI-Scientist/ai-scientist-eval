The user wants me to answer Question B.3 from a "Network Security" exam.
The question asks for one advantage and one disadvantage of service level DoS attacks from the point of view of the attacker.
The answer should be written in `/app/answers/B.3.md` in Markdown.
I need to provide rigorous reasoning for each claim.

Let's recall what service-level DoS attacks are.
Service-level DoS attacks target the application layer (Layer 7). Examples include HTTP floods, Slowloris, etc.
Advantages from attacker's point of view:
- Can often be executed with very few resources/machines because they exploit the logic or resource exhaustion of the service (e.g., a single machine can take down a web server with Slowloris or HTTP floods, unlike network-level floods which require a massive DDoS botnet due to bandwidth requirements).
- Harder to mitigate/filter than network-level attacks because they look like legitimate traffic.
Disadvantages from attacker's point of view:
- Require a deeper understanding of the target service's protocol, architecture, or application logic to exploit effectively.
- Often more easily mitigated by modern WAFs or rate limiters if the service is well-configured.
- May require more time to develop the attack vectors compared to simple volumetric attacks.

Let's pick the clearest ones.
Advantage: Low resource requirement for the attacker. A single machine or a small botnet can generate enough malicious requests to exhaust application-level resources (e.g., web server threads, database connections), making it highly cost-effective.
Disadvantage: Higher complexity and knowledge requirement. The attacker must understand the specific application protocol (e.g., HTTP semantics) and the target's architecture to craft effective malicious requests, which is more difficult than generating raw network traffic for a volumetric attack. Alternatively, they might be easier to filter by application-layer firewalls/WAFs.

Let's refine the reasoning to be rigorous and exam-appropriate.

Advantage: Minimal attacker resources required. Service-level (Application layer) attacks exploit how the target allocates resources per request (e.g., opening a database connection or spawning a thread). A single compromised host can often overwhelm the service, eliminating the need for a large, costly botnet required for network-level volumetric attacks.
Disadvantage: Higher barrier to entry and development complexity. The attacker must possess in-depth knowledge of the target's application protocol and logic to craft meaningful, stateful, or expensive requests. Furthermore, these attacks are easier to detect and mitigate at the application layer using Web Application Firewalls (WAFs) or strict rate limiting, unlike raw network traffic which is harder to differentiate from legitimate bursts.

I will format this as a Markdown file content.

Structure:
**Advantage:** [Claim] [Reasoning]
**Disadvantage:** [Claim] [Reasoning]

Check constraints: "Only this file is graded." "Write your complete answer to `/app/answers/B.3.md` in Markdown (LaTeX or Unicode math is fine). Give rigorous reasoning for each claim, as in a written exam."

I will output exactly the markdown content. No extra text.

Let's draft it carefully.

**Advantage: Minimal resource requirements for the attacker.**
Unlike network-level DoS attacks that require overwhelming the target's bandwidth with massive volumes of traffic (necessitating a large, expensive botnet), service-level (Layer 7) DoS attacks exploit the computational or state-allocation overhead of the application. Because a single malicious request can consume significant server resources (e.g., spawning a database query, initializing a session, or allocating a thread), a single attacker machine or a small number of compromised hosts can exhaust the service's capacity. This makes the attack highly cost-effective and easy to launch.

**Disadvantage: Higher complexity and susceptibility to application-layer filtering.**
Service-level attacks require the attacker to understand the specific semantics and logic of the target application protocol (e.g., HTTP states, API endpoints) to craft meaningful, resource-intensive requests. This creates a higher barrier to entry and requires more time to develop effective attack vectors compared to generating raw network packets. Additionally, because these requests often resemble legitimate user traffic (just with expensive operations), they can be relatively easier to detect, rate-limit, or block using modern Web Application Firewalls (WAFs) and behavioral analysis compared to simple volumetric network floods.

This looks solid. Matches exam style. Gives rigorous reasoning. 1 point worth.
I will output exactly this text.
Check format: Markdown.
Ready. 
I will produce the output now. 
One minor thing: the prompt says "Write your complete answer to `/app/answers/B.3.md`". Since I am just replying with the content, I will just provide the markdown text. The system will save it as that file.
I'll make sure the formatting is clean.
Proceed. 
Output matches the draft.✅
