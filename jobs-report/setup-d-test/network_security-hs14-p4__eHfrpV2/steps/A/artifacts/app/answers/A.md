# Question A – NAT (1 point)

**Answer:**

Placing the workstations that are used primarily for web browsing on an RFC 1918 private‑address network (e.g., 10.0.0.0/8) and providing them access to the Internet through Network Address and Port Translation (NAPT) **does not by itself guarantee protection against attacks against the browser**.  The NAPT device hides the internal IP addresses and multiplexes many internal hosts onto a single public address, which gives the following security effects:

1. **Source‑address concealment** – an external attacker cannot directly address a specific internal host because the public address is shared.  This removes a class of attacks that rely on knowing the victim’s IP (e.g., direct TCP SYN floods to a known host).
2. **Implicit inbound‑filtering** – most NAPT implementations only allow inbound traffic that belongs to a connection that was initiated from the inside (stateful return traffic).  Unsolicited inbound packets are dropped, which blocks many unsolicited exploits.

However, these effects are **insufficient** to “effectively prevent attacks against the browser” for several reasons:

* **Application‑layer attacks originate from the inside‑to‑outside flow.**  The browser initiates HTTP/HTTPS connections to external servers; the response traffic is allowed back through NAPT.  If a malicious web site delivers a payload that exploits a browser vulnerability, the NAPT device will forward the malicious payload unchanged because it is part of an established, expected flow.  NAT does not inspect or sanitize the payload.
* **IP‑spoofing and reflection attacks** are not mitigated by the internal placement; the attacker can still launch attacks *from* the compromised browser outward (e.g., DDoS amplification, ransomware communication).  The NAT simply masks the internal address, but the compromised host can still perform harmful actions.
* **Lack of deeper inspection** – without an additional firewall, IDS/IPS, or web‑filtering component, NAPT provides no protection against cross‑site scripting, drive‑by exploits, malicious scripts, or credential‑theft attacks that target the browser’s processing of content.
* **Port‑forwarding exceptions** – any manually configured port‑forwarding or DMZ host would expose internal machines, undermining the protection.

**Conclusion:**  NAPT gives basic network‑address hiding and stateful return‑traffic filtering, which can stop unsolicited inbound attacks, but it does **not** stop attacks that are delivered over legitimate outbound connections initiated by the browser.  Effective protection requires additional layers such as a dedicated firewall with packet‑inspection rules, an IDS/IPS, and host‑based security measures (e.g., browser hardening, sandboxing, patch management).