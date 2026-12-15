# Question B.1 – Why allowing recursive queries from the Internet to an enterprise resolver is insecure  

## 1. The resolver becomes an **open recursive service** that can be abused for DDoS amplification  

* **Mechanism** – An attacker sends a DNS query with a forged source address (the victim’s IP) to the enterprise resolver.  
* The resolver performs the full recursion (queries authoritative servers, follows referrals, possibly traverses DNSSEC validation) and sends the (often much larger) answer back to the spoofed source address.  
* Because the response size can be several times larger than the request (especially when DNSSEC signatures are present), each request yields a **traffic amplification factor** of 5 – 30.  
* The attacker can therefore turn the resolver into a **reflection/amplifier** and launch a high‑volume DDoS attack against any target whose IP address he can spoof.  

**Security impact**  
* The enterprise’s network bandwidth is consumed by processing and transmitting large volumes of DNS traffic.  
* The resolver’s public IP reputation may be damaged (it could be listed on “open resolver” blacklists).  
* Legal liability may arise if the resolver is used to attack third‑party services.  

---

## 2. The resolver leaks **internal network information** and enables further attacks  

### a) Enumeration of internal zones (bailiwick leakage)  

* When the resolver is asked for names that belong to the company’s internal namespaces (e.g., `host.corp.example.com`), it will answer from its cache or from authoritative internal servers, thereby revealing the existence of private zones, sub‑domains, and possibly hostnames.  
* An external attacker can query the resolver with a large list of candidate names (dictionary attacks) and infer which names exist from the presence or absence of responses. This **zone‑walking** leaks the internal DNS topology.

### b) DNS‑based attacks against internal services  

* With knowledge of internal hostnames and addresses, an attacker can launch **DNS rebinding** or **cross‑site scripting** attacks that cause a victim’s browser to communicate with internal services that are otherwise protected by the corporate firewall.  
* The resolver can also be used for **DNS tunneling** (exfiltrating data from the internal network) because the attacker can embed data in sub‑domain labels that the resolver forwards to internal authoritative servers; the responses travel back over the same open channel, bypassing perimeter defenses.

### c) Cache‑poisoning leverage  

* An externally reachable recursive resolver is a prime target for **cache‑poisoning** (e.g., Kaminsky‑style attacks).  
* If the attacker succeeds in poisoning the cache, all internal clients that rely on this resolver will receive forged records (e.g., a malicious `gateway.corp.example.com` pointing to an attacker‑controlled IP), leading to man‑in‑the‑middle or credential‑stealing attacks.

**Security impact**  
* Confidential corporate information (hostname, service structure) is disclosed to unauthenticated Internet actors.  
* The attacker can use that knowledge to craft targeted attacks against internal systems that otherwise would be hidden behind the corporate perimeter.  
* Successful cache poisoning can undermine the trust model of the whole internal network, allowing long‑term redirection of traffic to malicious hosts.

---

### Summary  

Allowing the corporate resolver to answer recursive queries from the Internet turns it into an **open service** that can be abused for:

1. **DDoS amplification/reflection**, draining the enterprise’s bandwidth and risking legal/operational consequences.  
2. **Information leakage and subsequent attacks** on internal infrastructure, including zone enumeration, DNS‑rebinding, tunneling, and cache‑poisoning, all of which compromise confidentiality, integrity, and availability of enterprise resources.  

Both effects directly threaten the security posture of the organization and therefore the practice should be avoided.
