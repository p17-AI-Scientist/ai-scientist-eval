# Question B.1 – Security Problems of an Open Recursive Resolver

When an enterprise configures its recursive DNS resolver so that **any host on the Internet** may send recursive queries, the resolver becomes an *open resolver*.  This design choice introduces several serious security consequences.  Two of the most important are described below.

---

## 1. Amplification and Reflection – Facilitating Large‑scale DDoS Attacks

### Mechanism
* A recursive resolver answers a query by contacting authoritative servers on behalf of the client, then returns the answer (or an error) to the client.
* The response size is typically **larger** than the request size because it contains the full answer section, additional resource records, and DNSSEC signatures (if DNSSEC is enabled).
* An attacker can craft a DNS query with a **spoofed source IP address** that belongs to a victim.  The open resolver receives the query, performs the recursion, and sends the **much larger DNS response to the victim’s address**.

### Why it is a problem for the enterprise
1. **Bandwidth amplification** – The ratio between response and request can be 10 : 1 or more.  By sending a relatively small amount of traffic to its own resolver, an attacker can cause the resolver to flood the victim with many megabytes of traffic per second.  The enterprise’s network and the resolver’s upstream link become a weapon used against external targets.
2. **Attribution and legal liability** – The traffic appears to originate from the enterprise’s IP range.  If the attack is large enough to cause damage, the enterprise may be blamed for participating in a DDoS campaign, leading to reputation loss and possible legal consequences.
3. **Resource exhaustion for the enterprise** – Even if the victim is off‑network, the resolver still has to perform the recursive look‑ups, consuming CPU, memory, and outbound bandwidth.  A sustained attack can degrade legitimate DNS service for the enterprise’s own users, causing denial‑of‑service to internal clients.

### Formal reasoning
Let **Q** be a DNS query of size *s_q* ≈ 60 B and **R** the corresponding recursive response of size *s_r* ≈ 600 B (typical when DNSSEC signatures are included).  The amplification factor *A = s_r / s_q ≈ 10*.  If an attacker sends *n* spoofed queries per second, the victim receives *n·s_r* bytes per second, while the attacker only needs to transmit *n·s_q* bytes.  The enterprise’s resolver therefore becomes a **high‑throughput reflector** with minimal effort from the attacker.

---

## 2. Information Leakage and Abuse of the Resolver for Reconnaissance / Data Exfiltration

### Mechanism
* Recursive resolvers are trusted by internal clients to resolve **any** domain.  When they are reachable from the Internet, an external adversary can issue **any‑type** queries (e.g., ANY, TXT, or DNS‑based “tunnel” queries) and observe the resolver’s behaviour.
* The attacker can perform **zone‑walking** of internal zones that are not meant to be publicly visible.  Because the resolver will follow the delegation chain, it can return records from private namespaces (e.g., *.corp.example.com*) that are only intended for internal use.
* The attacker can also use the resolver as a **covert channel**: by encoding data in the sub‑domain of a query (e.g., `abcd1234.payload.attacker.com`) the resolver will issue an external lookup, effectively sending the embedded data to an attacker‑controlled authoritative server.  The response can be used to confirm receipt, completing a DNS‑tunnelling exfiltration loop.

### Why it is a problem for the enterprise
1. **Exposure of internal network topology** – Successful recursive queries for internal names reveal hostnames, service types, and sometimes even IP addresses.  This information aids further attacks such as targeted phishing, credential‑stuffing, or lateral movement once the attacker gains a foothold.
2. **Facilitation of DNS‑tunnelling** – Data can be smuggled out of the corporate network without using traditional outbound ports, bypassing firewalls that only inspect HTTP/HTTPS traffic.  Because the resolver forwards the query to the Internet, the attacker’s authoritative server receives the encoded payload.
3. **Cache‑poisoning vectors** – An external adversary can flood the open resolver with crafted responses (e.g., via malicious authoritative servers) in an attempt to insert false records into the resolver’s cache.  Since the resolver is used by internal clients, a successful poisoning event would cause the whole enterprise to trust malicious data (e.g., redirecting users to phishing sites).

### Formal reasoning
Let *D* be the set of internal domain names.  Normally, only trusted internal clients have the ability to issue recursive look‑ups for *D*.  By exposing the resolver, the adversary gains **unrestricted access** to a function `resolve(name) → record` for any *name ∈ D*.  The mapping function becomes effectively public, violating the confidentiality of the internal namespace.  Moreover, the resolver’s cache becomes a shared mutable resource; an attacker can inject a record *r* for a name *n* with a Time‑to‑Live (TTL) value, causing all subsequent internal queries for *n* to receive *r* (poisoned value), which is a classic **cache‑poisoning** attack.

---

## Summary
Allowing recursive queries from the public Internet turns the corporate DNS resolver into an **open recursive service**.  This configuration:
1. Enables the resolver to be abused as a high‑amplification reflector for DDoS attacks, draining enterprise bandwidth and exposing the organization to liability.
2. Leaks internal DNS information, permits covert data exfiltration via DNS tunnelling, and creates a fertile ground for cache‑poisoning attacks, thereby undermining the confidentiality and integrity of the enterprise’s network.

Both issues are severe enough that best practice (e.g., RFC 1918, RFC 7706) mandates that resolvers be **restricted to trusted clients** or be placed behind authentication mechanisms such as DNS over TLS with client certificates.
