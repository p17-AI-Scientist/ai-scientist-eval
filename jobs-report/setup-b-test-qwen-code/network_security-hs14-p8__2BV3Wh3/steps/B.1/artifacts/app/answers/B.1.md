# Question B.1 – Security problems of exposing a recursive resolver

Allowing the corporate recursive resolver to be queried from the Internet creates several serious security problems.  Two of the most important are:

---

## 1. Amplification‑and‑reflection DoS attacks (DNS‑based DDoS)

* **Mechanism** – An attacker sends a small DNS request (e.g., an ANY or NS query) with a spoofed source address that belongs to a victim.  Because the resolver is recursive, it will follow the request, contact authoritative servers and then send the (often large) answer back to the spoofed address.
* **Why it is a problem for the enterprise**
  * The corporate resolver can be turned into a high‑capacity reflector, sending megabytes of DNS traffic to the victim for each tiny query it receives.  This magnifies the attacker’s bandwidth and can be used to launch large‑scale DDoS attacks.
  * The traffic originates from the enterprise’s IP space, which may damage the company’s reputation and lead to black‑listing of its network.
* **Impact** – Even if the company’s own services are not the target, the resolver can be exhausted (its query‑rate limit, CPU, or bandwidth), causing denial‑of‑service for internal users who rely on DNS resolution.

---

## 2. Cache‑poisoning and DNS‑forwarding abuse (bringing external threats into the internal network)

* **Mechanism** – Open recursive resolvers are attractive to attackers because they can be used to perform DNS cache‑poisoning attacks against domains that the resolver queries on behalf of internal users.  The attacker can craft malicious responses that are cached and then served to legitimate internal clients.
* **Why it is a problem for the enterprise**
  * If the resolver is reachable from the Internet, an attacker can probe it for vulnerable software versions, trigger known pointer‑validation bugs (e.g., Kaminsky‑style attacks) and inject false records.
  * The poisoned cache can cause internal hosts to be redirected to malicious IP addresses, enabling phishing, malware download, or lateral movement inside the corporate network.
  * Moreover, the resolver can be used as a proxy for DNS‑tunnelling or exfiltration: an attacker can embed data in sub‑domain queries that the resolver forwards to the Internet and then extracts the responses, bypassing typical egress filtering.
* **Impact** – The enterprise loses the guarantee that its internal DNS answers are trustworthy, undermining the entire name‑resolution infrastructure and potentially compromising confidentiality, integrity, and availability of internal services.

---

### Summary

Exposing a corporate recursive resolver to the public Internet undermines both **availability** (through amplification‑based DDoS) and **integrity/confidentiality** (through cache‑poisoning, DNS‑tunnelling, and exfiltration).  Best practice is to restrict recursion to trusted internal hosts and to use a forwarder or split‑horizon DNS architecture for external queries.
