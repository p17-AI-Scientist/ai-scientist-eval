# Question A.1 — How many times is the content of the Skype call encrypted?

**Answer: Three times.** The Skype call content is encrypted at three distinct layers of the protocol stack. From Eve's viewpoint (eavesdropping on the coffee shop network), these are:

---

## 1. Application layer — Skype's proprietary encryption

Skype encrypts the voice/media payload itself using its proprietary secure protocol (historically the SRP — Skype Relaying Protocol — built on a custom key-exchange derived from Diffie–Hellman, and more recently SRTP or DTLS-SRTP in some modes). The raw audio data is encrypted before it is handed down to the transport layer.

- **Protocol layer:** Application (Layer 7)
- **What is protected:** The actual call media (and in Skype's case, also signaling and session control data).
- **Eve sees:** An opaque ciphertext blob in the payload of whatever transport protocol is being used.

---

## 2. Network layer — IPsec tunnel mode

Alice's laptop establishes a tunnel-mode IPsec Security Association (SA) with her corporate VPN gateway. In tunnel mode, the **entire original IP packet** (including its header and payload) is encrypted by IPsec (using ESP — Encapsulating Security Payload, which provides confidentiality). A new outer IP header (with the VPN gateway as destination) is prepended.

- **Protocol layer:** Network (Layer 3)
- **What is protected:** Everything inside the IPsec tunnel — all transport-layer headers (TCP/UDP), all application-layer data, and the original IP header.
- **Eve sees:** Encrypted ESP payload with a new outer IP header whose source is Alice's LAN IP and whose destination is the corporate VPN gateway IP. She cannot inspect the inner packet at all.

---

## 3. Link layer — WPA (Wi-Fi Protected Access)

Alice's laptop encrypts the frames transmitted over the Wi-Fi link using WPA (typically WPA2-AES-CCMP or WPA3-SAE). All wireless frames between the laptop and the access point are encrypted at the data-link layer using a pairwise transient key (PTK) derived from the pre-shared WPA passphrase.

- **Protocol layer:** Link / Data Link (Layer 2)
- **What is protected:** All frames on the wireless medium — including the IPsec-encrypted packets above.
- **Eve sees:** Encrypted 802.11 data frames on the coffee shop wireless medium. The entire frame body (which contains the IPsec-encrypted packet) is encrypted under the WPA session key.

---

## Summary table

| Layer | Encryption mechanism | What Eve sees on the coffee shop Wi-Fi |
|-------|---------------------|----------------------------------------|
| **Application (L7)** | Skype proprietary encryption | Ciphertext of the voice media |
| **Network (L3)** | IPsec ESP (tunnel mode) | Encrypted ESP payload inside new outer IP header |
| **Link (L2)** | WPA/WPA2 AES-CCMP | Encrypted 802.11 frames on the wireless medium |

**Therefore, the content of the Skype call is encrypted three times as it travels from Alice's laptop to the VPN gateway (and beyond), as observed by an eavesdropper on the coffee shop network.**

---

## Additional clarification

- The transport layer (TCP/UDP) is **not** encrypted per se; its headers are visible to anyone who could decrypt the layers above and below. However, because IPsec tunnel mode encrypts the entire inner IP packet (including transport headers) and WPA encrypts everything on the air, Eve cannot recover the unencrypted transport headers either.
- Skype calls typically use UDP (or sometimes TCP) at the transport layer, but this does not introduce an additional encryption layer — it is a transport protocol, not an encryption protocol.
- Eve, sitting in the coffee shop, sees all three encryptions stacked: WPA-encrypted frames on the air, which contain IPsec-encrypted packets, which in turn contain Skype-encrypted media data.
