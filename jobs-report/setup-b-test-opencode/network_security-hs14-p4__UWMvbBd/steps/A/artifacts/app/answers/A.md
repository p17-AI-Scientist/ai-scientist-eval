# Question A – NAT (1 point)

**Answer:**  Segregating web‑browsing workstations onto a private RFC 1918 network and placing them behind a NAPT (Network Address and Port Translation) device does **not** *effectively* prevent attacks against the browser.

---

## Why NAPT is not a full defence

1. **Only inbound‑connection filtering** – NAPT hides internal IP addresses from the Internet and, by default, blocks unsolicited inbound connections unless a port‑forwarding rule is created.  The protection stops an attacker from *directly* targeting a host that never opened a listening socket.

2. **Browser‑initiated traffic is allowed** – Modern browsers constantly open outbound TCP connections (HTTP/HTTPS, WebSocket, DNS over TCP/UDP, etc.).  NAPT creates a temporary mapping for each outbound flow and automatically permits the corresponding inbound replies.  Any payload that reaches the browser through these allowed flows is not inspected by NAPT, so a malicious web page can still exploit browser vulnerabilities (drive‑by downloads, malicious JavaScript, heap sprays, etc.).

3. **No deep packet inspection** – NAPT operates at the transport layer (IP/Port).  It does not examine the application‑layer content.  Therefore it cannot detect or block malicious HTML/JavaScript, malformed TLS handshakes, or exploit code embedded in legitimate‑looking traffic.

4. **NAT traversal mechanisms** – Features such as UPnP, PCP, or ICE allow internal hosts to request inbound port mappings or create peer‑to‑peer paths.  If a browser or a plug‑in enables such mechanisms, an attacker can obtain a reachable port despite the NAT.

5. **Internal threat surface** – The private network does not protect against attacks originating from other trusted internal hosts (e.g., a compromised VPN endpoint, a malicious proxy, or a compromised LAN device).  The browser can be attacked from within the same RFC 1918 segment.

## What NAPT *does* provide

* It reduces the **exposed attack surface** for services that listen on the host (e.g., a local web server or file‑sharing daemon).  Those services become unreachable from the Internet unless explicitly forwarded.
* It provides a limited form of **source‑address privacy** – external observers cannot directly see the internal address of the workstation.

## Conclusion

While NAPT offers useful *network‑level* isolation for inbound connection attempts, it does **not** prevent attacks that are delivered over the legitimate outbound connections a browser must make.  Effective protection against browser‑targeted attacks still requires host‑based defenses (patched browsers, sandboxing, intrusion‑prevention systems, content filtering, etc.) in addition to the NAT.
