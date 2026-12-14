# Answer A – NAT and Browser Security

Segregating workstations onto a private RFC 1918 network and using **NAPT** (Network Address Port Translation) does **not** effectively prevent attacks against the web browser.

### Why NAT alone is insufficient
1. **Inbound‑only protection** – NAPT blocks unsolicited inbound connections that are not associated with an existing outbound session.  It therefore protects services that *listen* on the host (e.g., a public web server) but it does **not** stop traffic that originates from the internal host and is allowed back in as part of the same session.
2. **Browser‑initiated traffic** – Modern attacks (drive‑by exploits, malicious JavaScript, XSS, CSRF, phishing, etc.) are delivered over connections that the browser *initiates* to external sites.  Because those connections are expected, NAPT dutifully translates the source address/port and permits the returning packets.  The NAT device does not examine payloads, so any malicious code received reaches the browser unchanged.
3. **Lack of inspection** – NAT performs only address/port translation; it provides no packet‑filtering, stateful inspection, or content filtering.  Exploits that rely on protocol‑level weaknesses (e.g., malformed HTTP responses) are unaffected.
4. **Port randomisation is limited** – Although NAPT often selects random high‑number source ports, an attacker can still target the specific outbound session once it has been established, or simply exploit the browser regardless of the source port.

### What NAT *does* achieve
- Hides the internal IP address space from the Internet, reducing the attack surface for services that listen on the host.
- Prevents direct inbound scanning or exploitation of services that are *not* explicitly port‑forwarded.

### Conclusion
While NAPT improves **network‑level isolation**, it does **not** provide effective protection against attacks that are delivered through the browser’s own outbound connections.  Additional defenses (host‑based firewalls, IDS/IPS, content filtering, sandboxing, and secure browsing configurations) are required to mitigate browser‑targeted threats.
