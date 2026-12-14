# Answer A.2 – Advantage and Disadvantage of the Multi‑layer Encryption Arrangement

**Question:** Name one advantage and one disadvantage of the described encryption stack (WPA → IPsec tunnel mode → Skype end‑to‑end encryption).

---

## Advantage – Defense‑in‑depth

The three independent encryption layers provide *defence‑in‑depth*: each layer protects the traffic even if another layer is compromised.

* If the Wi‑Fi password is discovered (e.g., by a rogue employee), the attacker still only sees encrypted 802.11 frames; the underlying IPsec and Skype ciphertext remain untouched.
* If the corporate VPN is mis‑configured or the IPSec keys are leaked, the attacker still faces Skype’s end‑to‑end encryption, which uses a separate key derived from the Skype authentication process.
* If a vulnerability in Skype’s protocol is exploited, the attacker still would not obtain the plain‑text voice because the IPsec tunnel still protects the packet payload from network‑level observers.

Thus the overall confidentiality of the call is at least as strong as the strongest individual layer, and the failure of any single layer does not immediately expose the user’s voice traffic. This property is a classic benefit in security architecture and aligns with the principle of *multiple independent protective mechanisms*.

---

## Disadvantage – Increased overhead and latency

Each encryption layer adds computational work and extra packet headers:

1. **Processing overhead** – The laptop must encrypt/decrypt with WPA (per‑frame), encapsulate and encrypt with IPsec (per‑packet), and apply Skype’s own cryptographic suite.  This consumes CPU cycles and can deplete battery on mobile devices.
2. **Packet size growth** – IPsec tunnel mode adds a new IP header and ESP trailer/authentication tag; WPA adds a MAC to each 802.11 frame.  The larger frames increase the chance of fragmentation and reduce the effective data rate of the Wi‑Fi link.
3. **Latency** – The extra processing steps introduce additional round‑trip time before the voice data can be sent and received, which can degrade the perceived quality of a real‑time Skype call.

In environments with limited resources (e.g., older laptops, congested Wi‑Fi), this overhead may outweigh the security benefit, making the arrangement less suitable for latency‑sensitive applications.

---

**Summary**
*Advantage:* defence‑in‑depth – compromise of any single layer does not reveal the clear‑text payload.
*Disadvantage:* added computational and bandwidth overhead, leading to higher latency and reduced call quality.
