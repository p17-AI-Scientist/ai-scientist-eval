# Question B.1 – Security Issues of an Open Recursive Resolver

When an enterprise exposes its recursive DNS resolver to the public Internet, the resolver becomes a **trust anchor** for anyone on the network.  This creates several serious security problems.  Two of the most important are described below.

---

## 1. The resolver can be abused for DNS‑amplification (reflection) attacks

* **How the attack works** – An attacker sends a small DNS query (e.g., a DNS `ANY` request) to the open resolver with a **spoofed source IP address** that belongs to the intended victim.  Because the resolver is recursive, it will fully resolve the query and send a **large DNS response** (often many kilobytes) back to the spoofed address.
* **Amplification factor** – Typical DNS responses are 10‑30 × larger than the query.  By sending thousands of such spoofed queries, the attacker can generate a massive amount of traffic towards the victim while only using a modest amount of bandwidth themselves.
* **Why this is a problem for the enterprise** – The enterprise’s resolver becomes a *resource* for DDoS attacks against arbitrary targets.  This not only damages the enterprise’s reputation but also consumes its upstream bandwidth, can trigger rate‑limiting on upstream providers, and may lead to the resolver being black‑listed, disrupting legitimate DNS service for the company’s own users.

---

## 2. External parties gain visibility into internal DNS namespace (information leakage & reconnaissance)

* **Internal zones are often reachable only via the corporate resolver.**  If the resolver is reachable from the Internet, an external attacker can directly query names that are part of the internal namespace (e.g., `fileserver.corp.example.com`).
* **Cache snooping and enumeration** – Even if the resolver is configured to refuse non‑authoritative answers for internal zones, the attacker can still infer the existence of internal names by observing response codes, time‑to‑live (TTL) values, or by forcing the resolver to cache records and later probing the cache.  This reveals the structure of the corporate network, hostnames, and services.
* **Facilitates further attacks** – Knowledge of internal hostnames enables targeted phishing, credential‑stealing, or lateral‑movement attacks once the attacker gains any foothold inside the network.  Moreover, the open resolver can be used to perform **cache‑poisoning** attempts against internal zones, potentially injecting malicious records that are then served to internal clients.
* **Impact** – The enterprise loses confidentiality of its internal DNS data and increases the attack surface for subsequent exploits.

---

## Summary

1. **Amplification attacks** – the open resolver can be turned into a high‑bandwidth reflector, causing DDoS collateral damage and possible black‑listing of the enterprise’s DNS service.
2. **Information leakage / reconnaissance** – external users can query or infer internal DNS records, exposing the corporate network topology and enabling further targeted attacks.

Both issues demonstrate why recursive resolvers should be **restricted to trusted internal clients** and protected by access‑control mechanisms (e.g., ACLs, firewall rules, or DNS over TLS with client authentication).