**Answer – Question B.1**  

Allowing an external (Internet) host to issue *recursive* DNS queries to an internal resolver may appear convenient, but it introduces several serious security problems for the enterprise. Two major issues are:

---

### 1. Amplification‑and‑Reflection DoS (DNS amplification)

| Explanation | Reasoning |
|------------|------------|
| **Recursive resolvers can be abused as open DNS resolvers.** When a remote attacker sends a DNS query with a spoofed source IP (the victim’s address), the resolver will perform the full recursion and send the (often large) answer back to the spoofed address. | The attacker can generate a huge amount of traffic directed at the victim while sending only a small amount of traffic to the resolver (typical amplification factor > 30). Because the resolver is under the enterprise’s control, the attacker can leverage its bandwidth and IP reputation to amplify the attack. |
| **Amplification is possible even with legitimate queries.** Some DNS responses (e.g., DNSSEC‑signed records, ANY queries, or DNSKEY/DS records) are much larger than the request. | The enterprise’s resolver, being authoritative for internal zones, may have large DNSSEC responses (several kilobytes). When these are sent to spoofed external addresses, the attack traffic can overwhelm the victim’s network. |
| **Impact on the enterprise.** The resolver’s outbound link may become saturated, affecting internal services, and the enterprise IP range may be black‑listed by upstream providers. | The attack does not need to target the enterprise directly; the mere fact that it can be used as an amplifier makes the resolver a high‑value target for bot‑net operators. |

*Conclusion*: Exposing a recursive resolver to the Internet creates an **open resolver**, a classic amplification vector that can be used to launch large‑scale DDoS attacks against arbitrary third‑parties, while simultaneously degrading the enterprise’s own network performance and reputation.

---

### 2. Information‑Leakage and Privacy Exposure

| Explanation | Reasoning |
|------------|------------|
| **Recursive resolvers reveal internal DNS namespace.** When an external client asks the resolver to look up a domain that is internal (e.g., `host.corp.example.com`), the resolver will perform the recursion and return the answer. | The attacker learns that such names exist, that they are reachable from inside the corporate network, and can infer the internal naming scheme, network topology, and possibly the existence of sensitive services. |
| **Cache‑side‑channel attacks.** By repeatedly querying the resolver for various names, an outsider can infer which names are already cached, thus discovering which internal hosts have been accessed recently. | Cached entries are returned faster (lower RTT) than uncached ones. Measuring response times enables the attacker to “probe” internal activity without needing direct access to the corporate LAN. |
| **Facilitates reconnaissance for later attacks.** Knowledge of internal hostnames and services can be used to craft targeted phishing, spear‑phishing, or to prepare lateral‑movement exploits once the attacker gains foothold inside the network. | For instance, learning that `vpn.corp.example.com` exists may lead an attacker to focus on VPN‑related vulnerabilities or to attempt credential‑stuffing against that service. |
| **Violation of confidentiality policies.** Many enterprises treat internal DNS data as confidential; exposing it to the public Internet breaches compliance requirements (e.g., GDPR, ISO 27001). | Non‑compliance can result in legal penalties, audit failures, and damage to reputation. |

*Conclusion*: Allowing unrestricted recursive queries from the Internet leaks internal DNS data, undermines privacy, and provides an attacker with valuable reconnaissance material that can be leveraged for subsequent compromise of the enterprise.

---

### Summary

1. **Open‑resolver abuse → DNS amplification DDoS** – harms both victims and the enterprise’s own network.  
2. **External recursion → disclosure of internal DNS topology and cache state** – aids reconnaissance and breaches confidentiality policies.

Both problems arise solely because the resolver is reachable from the public Internet and performs full recursion for unauthenticated callers. The secure design principle is to restrict recursive service to trusted internal clients (or to authenticated VPN users) and to deploy a separate public‑facing resolver that performs only authoritative responses.
