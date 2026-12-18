# Question A – NAT (1 point)

**Answer:**

Segregating workstations that are used mainly for Web browsing onto an RFC 1918 network (e.g. 10.0.0.0/8) and placing them behind a **NAPT** (Network Address and Port Translation) does **not** effectively prevent attacks against the browser.

---

### Why NAPT does not stop browser‑directed attacks

1. **NAPT is a *address‑translation* mechanism, not a filter.**
   - It rewrites the source address/port of outbound packets and maintains a mapping table so that return traffic can be routed back to the internal host.  It does **not** inspect or block the payload of those packets.
2. **Browser‑initiated traffic is allowed by design.**
   - The browser is the client; it creates outbound connections to arbitrary public servers (HTTP/HTTPS, WebSocket, etc.).  Those connections are exactly what NAPT is built to allow.  Malicious content (drive‑by exploits, malicious scripts, phishing pages) is delivered **through** these allowed outbound flows, so NAPT cannot block it.
3. **Inbound attacks that target the browser are rare, but NAPT does not eliminate them.**
   - If an external attacker can discover a port forwarding rule (e.g., via UPnP or manual static mapping), the translated address can be reached.  Moreover, many modern NAT traversal techniques (hole‑punching, TURN/STS) can create inbound channels even without explicit port maps.
4. **Lack of application‑layer protection.**
   - Attacks such as malicious JavaScript, buffer‑overflow exploits in rendering engines, or same‑origin‑policy bypasses occur after the HTTP request succeeds.  Protection against these requires a **browser‑level** sandbox, an IDS/IPS, or a proxy that performs deep packet inspection – none of which NAPT provides.
5. **Internal network isolation is a *defence‑in‑depth* benefit, not a primary mitigation.**
   - Placing browsers on a private network limits the blast radius of a compromised workstation (e.g., it cannot directly reach internal services).  However, it does **not** protect the workstation’s own browser from being compromised.

---

### Conclusion

NAPT (or any NAT) primarily hides internal address space and blocks unsolicited inbound connections unless a mapping exists.  Since most web‑browser attacks are delivered over **outbound** connections initiated by the browser itself, NAT provides little or no protection against those attacks.  Effective mitigation requires additional controls such as host‑based firewalls, web‑content filtering, sandboxed browsers, IDS/IPS, or application‑layer gateways.
