# Question A.1 — How many times is the Skype call content encrypted?

## Answer

From Eve's viewpoint (a passive observer sitting in the same coffee shop, able to sniff the wireless medium), the content of the Skype call is encrypted **three times**, at three distinct protocol layers.

---

### 1. Application Layer — Skype's own end-to-end encryption

Skype employs proprietary end-to-end encryption on the call media (audio) itself. The raw audio samples are encoded, encrypted with Skype's keys, and only decrypted by the remote end of the Skype session. This is the **innermost** encryption layer: even if every lower layer were stripped away, the application payload would remain unintelligible.

### 2. Transport / Session Layer — TLS (or SRTP/TLS within the Skype transport stack)

Skype's protocol stack typically sits on top of TLS (or uses its own derived secure transport such as SRTP). Whether TLS or a similar secure transport is used, the data that arrives at the application layer from the perspective of Skype's own receiver is already encrypted in transit. From Eve's perspective, the bytes flowing through the IPsec tunnel on the UDP/TCP ports used by Skype are TLS-encrypted.

### 3. Network Layer — IPsec in Tunnel Mode

Alice's laptop is connected to her corporate VPN using **tunnel-mode IPsec (ESP)**. In tunnel mode, IPsec encrypts the entire original IP packet (including the original source and destination addresses) and adds a new outer IP header. All of Alice's traffic — including the TLS-encrypted, Skype-encrypted packets — is encapsulated inside an encrypted IPsec payload. Thus the TLS-protected Skype data is a **second layer of encryption nested inside the IPsec-encrypted payload**. From Eve's viewpoint, what she sees on the wireless medium is an encrypted IPsec packet whose payload she cannot inspect.

### 4. Link / Data-Link Layer — WPA (Wi-Fi Protected Access)

Alice's connection to the coffee-shop access point is protected by WPA (WPA2 or WPA3, depending on the access point). All frames transmitted over the wireless medium are encrypted with WPA's temporal keys (TKIP or, more commonly, CCMP/AES-CTR-CBC). This is the **outermost** encryption layer from the perspective of a wireless sniffer like Eve: the very first thing she observes on the air is WPA-encrypted frames. While WPA's pre-shared key was given to the barista (and potentially known to others in the coffee shop, meaning WPA's security is weaker than an enterprise or point-to-point key), the content **is still encrypted** at the link layer.

---

### Summary

| Layer | Protocol | What Eve sees |
|-------|----------|---------------|
| **Link (Data-Link)** | WPA | WPA-encrypted MAC frames on the radio medium |
| **Network** | IPsec ESP (tunnel mode) | Outer IP header + encrypted IPsec payload (containing the inner IPsec-encrypted packet) |
| **Transport / Session** | TLS (or equivalent) | TLS records inside the IPsec payload |
| **Application** | Skype encryption | Skype application payload inside the TLS records |

From Eve's viewpoint, the Skype call content is encrypted **at three layers**:

1. **Application layer** — Skype's own end-to-end encryption of the audio/media content.
2. **Network layer** — IPsec tunnel mode encrypting the entire original packet, including the TLS-protected Skype data.
3. **Link layer** — WPA encrypting all wireless frames.

(The TLS encryption may also be counted as a separate transport-layer layer, depending on whether one groups TLS with the application layer or treats it as a distinct transport/session layer. In that case, there would be **four** encryption layers: link, network, transport, and application.)

### Rigorous reasoning for the layering

Consider the protocol stack as packets flow from Alice's application to the wireless medium:

1. The Skype application encrypts the audio payload with Skype keys → **Skrypt-layer ciphertext**.
2. Skype wraps this in its transport protocol (TLS/UDP) → **TLS-encrypted records**.
3. The resulting UDP packet is given to the IP layer, which is intercepted by the IPsec tunnel. IPsec in tunnel mode encrypts the entire original IP packet (with TLS-protected Skype data as the payload) and adds a new outer IP header → **IPsec-encrypted packet**.
4. The IPsec-encrypted packet is handed to the wireless driver, which encrypts the resulting 802.11 MAC frame with WPA/CCMP → **WPA-encrypted frame on the air**.

Eve, sniffing the wireless medium, sees only the WPA-encrypted frame. To recover the Skype audio, she would need to:
- Decrypt the WPA frame (requires the WPA pairwise master key).
- Decrypt the IPsec ESP payload (requires the IPsec SA keys).
- Decrypt the TLS session (requires the TLS session keys).
- Decrypt the Skype application payload (requires Skype's end-to-end keys).

Since the data is encrypted at each of these layers independently, the Skype call content is encrypted **three to four times** depending on how one groups TLS (transport layer) with the application or as a separate layer. The most standard answer, counting each protocol layer that provides confidentiality, is **three layers** (link / WPA, network / IPsec, application / Skype) with the optional fourth being the transport layer (TLS).
