# Answer to Question A.2

**One advantage and one disadvantage of the described arrangement (Wi‑Fi WPA/WPA2, IPsec tunnel‑mode VPN, and Skype’s own end‑to‑end encryption).**

---

## Advantage – Defense‑in‑Depth (Layered Security)

The three independent protection mechanisms operate at different layers of the protocol stack:

1. **Link‑layer (WPA/WPA2)** protects the wireless medium from passive eavesdropping and casual attackers who do not know the pre‑shared key.
2. **Network‑layer (IPsec tunnel mode)** secures the traffic against any adversary on the Internet path, including compromised or malicious Wi‑Fi access points and the corporate gateway.
3. **Application‑layer (Skype’s SRTP/TLS)** provides *end‑to‑end* confidentiality and integrity, guaranteeing that even if the VPN endpoint or the Wi‑Fi network is compromised, the call payload remains unreadable to anyone who is not a legitimate Skype participant.

Because each layer encrypts the data **independently** and uses different keys and cryptographic suites, an attacker would have to break **all three** mechanisms to obtain the clear‑text call content. This layered (“defense‑in‑depth”) approach dramatically reduces the overall risk and satisfies the principle of *least privilege* for each security component.

---

## Disadvantage – Performance Overhead and MTU Fragmentation

Each encryption step adds computational work and extra protocol headers:

* **CPU load** – The laptop must perform three separate cryptographic operations (SRTP/TLS, IPsec ESP, and WPA2 CCMP). On modest devices this can increase CPU usage, leading to higher power consumption and possibly reduced battery life.
* **Increased latency** – The processing time for encapsulating/encrypting at the IPsec layer and for encrypting each 802.11 frame adds measurable delay, which is noticeable in interactive real‑time communications such as voice/video calls.
* **MTU reduction** – IPsec tunnel mode adds an outer IP header plus ESP overhead (≈20–40 bytes), and the Wi‑Fi encryption adds another 8–16 bytes. The effective Maximum Transmission Unit shrinks, often requiring fragmentation or Path MTU Discovery. Fragmentation can cause packet loss or additional retransmissions, further degrading call quality.

Thus, while the arrangement is very secure, it imposes a non‑trivial performance penalty, which can be a practical drawback in bandwidth‑constrained or latency‑sensitive environments.

---

**Summary**: The primary **advantage** is strong, layered confidentiality (defense‑in‑depth). The main **disadvantage** is the added computational and latency overhead, including MTU‑related complications, which can impair user experience for real‑time communications.
