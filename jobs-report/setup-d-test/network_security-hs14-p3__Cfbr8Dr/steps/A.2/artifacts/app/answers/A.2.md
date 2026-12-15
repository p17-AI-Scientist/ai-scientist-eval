# Answer to Question A.2 — Secure Channels

## The Arrangement Under Consideration

The "arrangement" refers to Alice's multi-layer encryption setup: she connects to a public coffee shop WiFi using WPA (link-layer encryption), then establishes a corporate tunnel-mode IPsec VPN (network-layer encryption) over that connection, while Skype provides its own end-to-end encryption (application-layer encryption) for the call content. From A.1, we established that the Skype call content is encrypted three times — at the application, network, and link layers.

---

## Advantage: Defense in Depth (Layered Security)

**Claim:** The multi-layer encryption arrangement provides defense in depth, ensuring that the compromise of one security layer does not necessarily lead to the exposure of the plaintext application data.

**Reasoning:** Each encryption layer operates with different cryptographic material, keys, and trust assumptions:

- **WPA** protects the wireless link between Alice and the access point. An attacker on the same WiFi network (such as Eve) cannot decrypt the over-the-air frames without the WPA passphrase, even if she captures all 802.11 frames.
- **IPsec tunnel mode** protects all traffic between Alice's laptop and the corporate VPN gateway. It provides confidentiality against network-layer eavesdroppers and integrity protection via ESP's authentication. Importantly, the IPsec keys are managed independently of WPA via IKE, and the VPN tunnel persists regardless of which access point Alice connects to.
- **Skype's end-to-end encryption** operates independently of both lower layers. Even if both WPA and IPsec were compromised (e.g., the WPA passphrase is leaked, and the corporate VPN gateway is under the attacker's control), the Skype media content would remain protected because Skype's encryption keys never leave Alice's and Bob's devices.

This layered approach ensures that **no single point of failure** compromises the confidentiality of the Skype call. An attacker would need to simultaneously compromise all three layers — break WPA encryption, intercept and decrypt the IPsec tunnel at the gateway, *and* break Skype's proprietary encryption protocol — to recover the plaintext audio. This is substantially harder than compromising any single layer, embodying the principle of **defense in depth** (also known as layered security).

Moreover, the arrangement provides **security boundary isolation**: each layer protects against different threat models. WPA protects against local wireless sniffers; IPsec protects against intermediaries and network-layer observers; Skype protects against the corporate VPN provider itself (a significant concern, as corporate gateways are under the organization's control and could potentially log or inspect all traffic).

---

## Disadvantage: Performance Overhead and Degraded VoIP Quality

**Claim:** The triple-encryption arrangement introduces significant computational overhead, latency, and packet size expansion that is particularly detrimental to real-time applications like Skype voice calls.

**Reasoning:** The performance degradation arises from multiple sources:

1. **Encryption/decryption computational cost:** Each layer requires Alice's device to perform separate encryption operations before transmission and decryption upon reception. For the uplink, the data is encrypted by Skype (application layer), then by IPsec/ESP (network layer), and finally by WPA (link layer) — three distinct symmetric encryption operations per packet. For the downlink, the inverse decryption process applies. On a laptop connected to a public WiFi with potentially limited resources, this triple encryption overhead consumes CPU cycles, increases processing latency, and drains battery.

2. **Encapsulation header bloat and MTU issues:** Each encapsulation layer adds its own headers:
   - IPsec tunnel mode adds an outer IP header (20 bytes IPv4) and an ESP trailer (padding, integrity data, ESP header, and authentication tag — typically 16–20 bytes or more for AES-GCM or CBC+HMAC).
   - WPA adds the 802.11 MAC header (24 bytes minimum) and a MIC for frame integrity.
   - Skype itself adds SRTP-like headers on top of the RTP/UDP/IP stack.

   This cumulative header overhead increases the total packet size, which is problematic because:
   - It can cause **MTU fragmentation** when the encapsulated packet exceeds the underlying link's MTU. Fragmentation adds jitter (fragments arrive out of order) and increases latency — both are critical for real-time VoIP.
   - Over a wireless link with limited bandwidth (typical of a public coffee shop WiFi), larger packets mean more transmission time per packet, increasing queuing delay and jitter.

3. **Latency sensitivity of VoIP:** Unlike email or file transfer, voice traffic is extremely sensitive to latency and jitter. SIP signaling alone requires low latency for call setup. RTP media streams are sensitive to:
   - **End-to-end latency:** A delay exceeding ~150 ms makes conversational speech awkward.
   - **Jitter (delay variation):** Causes uneven audio playback, leading to dropped syllables or choppy speech.
   - **Packet loss:** VoIP codecs have limited error concealment; even 1–2% packet loss degrades quality noticeably.

   The added processing time from triple encryption, combined with the larger packet sizes on a constrained wireless medium, can cause these delays and jitter to exceed acceptable thresholds. The VPN routing also adds a potentially large geographically distant path (Alice's traffic may route to a faraway corporate VPN gateway and back) before reaching the public Internet toward Bob, adding further RTT that the Skype codec cannot compensate for.

---

## Summary

| Aspect | Advantage: Defense in Depth | Disadvantage: Performance Overhead |
|--------|---------------------------|-----------------------------------|
| **Nature** | Security property — multiple independent layers raise the bar for attackers | Resource property — triple encryption adds computation, headers, and latency |
| **Threat mitigated** | Compromise of any single layer does not expose plaintext | Degraded real-time service quality; potential failure of VoIP |
| **Key principle** | No single point of failure; each layer has independent keys and trust assumptions | Layered encryption is not free — each layer incurs cryptographic, bandwidth, and latency costs |
| **Why it matters** | Even a compromised WPA network or inspected VPN tunnel does not reveal Skype content | The latency and jitter from triple encapsulation on a constrained wireless link can render real-time voice calls unusable |

The arrangement is a **trade-off between security and performance**: maximum confidentiality is achieved through layered encryption, but at the cost of computational resources and real-time applicability. In a network security context, whether this trade-off is acceptable depends on the relative priority of confidentiality (e.g., corporate communications compliance) versus real-time performance quality.
