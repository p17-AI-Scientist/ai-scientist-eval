# Question A.2 — One Advantage and One Disadvantage of the Arrangement

## Answer

The arrangement under consideration is Alice connecting to a coffee shop WiFi using WPA-Personal (shared PSK), then establishing a corporate tunnel-mode IPsec VPN, and conducting a Skype call on top of it.

---

### Advantage: Defense in Depth (Layered Security)

**Claim:** The multi-layered encryption architecture provides *defense in depth*: if a single security mechanism is compromised, the remaining layers continue to protect the data.

**Reasoning:** The Skype call payload is protected by three independent cryptographic mechanisms operating at distinct layers:

1. If the WPA-Personal shared key is known by another coffee-shop patron (a realistic concern, since baristas typically give the same password to every customer), Eve can decrypt the wireless frames. However, the resulting IPsec-encrypted payload remains unreadable without the IPsec Security Association (SA) keys.
2. If the IPsec SA keys were somehow compromised (e.g., through a vulnerable key-exchange protocol such as ISAKMP/IKE with weak pre-shared secrets), the TLS records and the Skype application-layer encryption still protect the actual audio content.
3. If both WPA and IPsec are broken, Skype's own end-to-end encryption ensures that the call media remains confidential, because only the two Skype endpoints possess the application-layer keys.

This layered approach ensures that no single point of failure compromises the entire communication. An attacker would need to break **all** encryption layers simultaneously to recover the Skype audio, which is computationally infeasible if even one layer uses strong cryptography with adequate key lengths.

---

### Disadvantage: WPA-Personal's Inherent Vulnerability in a Public Setting

**Claim:** Using WPA-Personal (PSK) at a coffee shop is a significant security weakness, because the same pre-shared key is distributed to all customers, meaning any person in the coffee shop — including a passive eavesdropper like Eve — can decrypt all wireless traffic at the link layer.

**Reasoning:** WPA-Personal relies on a single shared passphrase known to every device on the network. In a coffee shop, the barista gives this passphrase to every customer. Consequently:

- **Eve can decrypt all WPA-encrypted frames.** Since she has the same PSK, she can compute the pairwise transient keys (PTKs) for any unicast frame and recover the plaintext IP packets. This completely nullifies the link-layer encryption for her.
- **She can inject arbitrary frames.** With knowledge of the PSK, Eve can authenticate to the access point and inject malicious traffic into Alice's session.
- **There is no mutual authentication or per-user encryption.** Unlike enterprise WPA (802.1X/EAP), where each user authenticates individually with their own credentials, WPA-Personal provides no per-user confidentiality or integrity guarantees on the wireless link.

While the IPsec VPN and Skype encryption still protect the data *above* the link layer, the WPA-Personal weakness means that Eve is not merely a passive observer — she is an active participant on the same local network, which opens the door to man-in-the-middle attacks, session hijacking, and local traffic manipulation before the IPsec tunnel. This is arguably the **primary security flaw** in Alice's arrangement.

---

### Secondary (Additional) Disadvantage: Performance and Overhead

As a secondary disadvantage, the stacking of multiple encryption layers introduces **significant performance overhead**:

- **CPU cost:** Each layer performs its own cryptographic operations. Alice's laptop must encrypt data four times (WPA, IPsec, TLS, Skype) and Bob's endpoint (or the Skype relay) must decrypt it correspondingly. This is especially problematic on mobile devices.
- **Header overhead and MTU issues:** Tunnel-mode IPsec adds an outer IP header (20 bytes), an ESP header (8 bytes), and an ESP trailer (padding + integrity data, at least 12–16 bytes), increasing packet size by roughly 40–60 bytes per packet. Combined with WPA's 802.11 headers and TLS record overhead, this can push packets above the MTU, triggering fragmentation. Fragmented IPsec packets are particularly problematic because IPsec processes entire packets as a unit — a single lost fragment renders the whole packet useless.
- **Latency:** Each encryption/decryption layer adds processing delay, and retransmissions (especially from wireless losses) compound the problem, resulting in potentially noticeable audio lag in a real-time Skype call.

---

### Summary

| Aspect | Detail |
|--------|--------|
| **Advantage** | **Defense in depth** — multiple independent encryption layers ensure that compromising one does not reveal the call content. |
| **Disadvantage** | **WPA-Personal exposes the link layer** to anyone who knows the shared password (which is everyone in the coffee shop), enabling frame decryption, injection, and potential man-in-the-middle attacks before data reaches the IPsec tunnel. |
