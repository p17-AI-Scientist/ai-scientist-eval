# Question A.2 — Answer

The arrangement — Alice connecting to a corporate VPN over an untrusted public WiFi network — presents several trade-offs. Below is one advantage and one disadvantage, each with rigorous justification.

---

## Advantage: Secure access to internal corporate resources over an untrusted link

A corporate VPN **establishes a cryptographically protected tunnel** between Alice's laptop and the corporate network gateway, encrypting all IP traffic traversing the coffee shop WiFi. This means:

- **Confidentiality on the last hop**: Even though the coffee shop WiFi is a broadcast medium that is trivially sniffable, the IPsec tunnel encrypts every packet between Alice and the VPN gateway. Eve's passive eavesdropping is futile — she sees only ciphertext (outer IP header + ESP payload).
- **IP address and topology hiding**: In tunnel mode, Alice's true IP address and the internal corporate addressing scheme are never exposed on the public Internet; only the VPN gateway's IP address is visible.
- **Policy enforcement and access control**: The VPN authenticates Alice (via credentials, certificates, or MFA) and grants her access to internal services (email servers, file shares, intranets) that are firewalled off from the public Internet.

Without the VPN, Alice's email traffic and any other communications over the coffee shop WiFi would be visible to Eve (unless the application itself provides encryption), and she would be unable to reach any internal corporate resources.

## Disadvantage: Concentrated trust and single point of failure at the VPN gateway

The VPN architecture **concentrates risk** at a single network entity — the corporate VPN server — which is a significant vulnerability:

- **The VPN server sees all plaintext (or near-plaintext) traffic**: The IPsec tunnel terminates at the corporate gateway, where all traffic is decrypted before being forwarded into the corporate LAN. If the VPN server is compromised (via malware, misconfiguration, or insider threat), Eve-equivalent actors gain access to *all* of Alice's traffic, defeating the purpose of the tunnel.
- **A single credential or certificate compromise exposes everything**: If Alice's VPN credentials are stolen (e.g., through phishing), the attacker can impersonate her and access all corporate resources. The same is true for the VPN server's private key — if it is lost or stolen, an attacker can decrypt historical traffic (if replayed) or impersonate the gateway (man-in-the-middle).
- **Performance and availability**: The VPN gateway is a single point of failure. If it goes down, Alice loses all access to corporate resources while on the road. Additionally, encryption/decryption overhead and the potentially long path to the gateway (if the VPN endpoint is distant) introduce latency and reduce throughput — a concern for latency-sensitive applications like Skype calls, which are already bearing their own application-layer encryption overhead.

---

### Alternative disadvantage: Double encryption overhead

The combination of application-layer encryption (Skype) and network-layer encryption (IPsec) means the same data is encrypted **twice**, which is computationally redundant: the Skype payload is encrypted by Skype, then re-encrypted by IPsec, then decrypted at the gateway and decrypted again by Skype at the destination. While this does not weaken security (layered encryption does not weaken a layer below it), it incurs unnecessary CPU and bandwidth overhead, and increases the protocol complexity — which can introduce implementation vulnerabilities.
