# Question A.1 — Encryption of the Skype Call Content

## Answer: The content of the Skype call is encrypted **4 times**, at 4 distinct layers.

---

## Rigorous reasoning

To determine how many times the Skype call content is encrypted, we must trace the packet as it is constructed (from inside out, following the send path on Alice's laptop) and then consider what Eve observes on the wire.

### Setup recap

- **Alice** is in a coffee shop, connected via WPA-secured WiFi.
- Alice runs a corporate **IPsec tunnel-mode VPN** client on her laptop.
- Alice places a **Skype** call to Bob.
- **Eve** is on the same coffee-shop WiFi network (she does **not** have the WPA PSK).

The send path of the Skype media packets on Alice's laptop follows this sequence:

> Skype application → TLS transport → IPsec VPN tunnel → WPA WiFi link → air

### Layer-by-layer analysis (from inside out)

#### 1. Application layer — Skype's proprietary media encryption

Skype encrypts the actual audio/video media content end-to-end using its own proprietary encryption scheme (historically based on SRTP with AES). This is the **innermost encryption layer**: the raw media samples produced by Alice's microphone are encrypted so that only the Skype stack on Bob's client (or the Skype relay server) can decrypt them.

- **What is encrypted:** The actual audio/video payload.
- **Encryption:** Skype proprietary (e.g., AES-based SRTP).

#### 2. Transport layer — TLS (or SSL) encryption

Skype establishes a **TLS/SSL connection** between its client and the Skype infrastructure (relay servers or Bob's client). All data sent within this TLS session — including the already-encrypted Skype media payload — is encrypted by the TLS record protocol. This provides confidentiality and integrity for the transport channel between Alice's laptop and the Skype server.

- **What is encrypted:** The TLS record layer payload, which contains the Skype-encrypted media data and any Skype protocol messages.
- **Encryption:** TLS record protocol (typically AES-GCM or AES-CBC).

#### 3. Network layer — IPsec tunnel-mode encryption

Alice's laptop is connected to her corporate VPN via **IPsec in tunnel mode**. In tunnel mode, IPsec (typically using ESP — Encapsulating Security Payload) encrypts the **entire inner IP packet** and adds a new outer IP header. This means the TLS-encrypted payload (along with the inner IP header) is fully encrypted by IPsec.

- **What is encrypted:** The entire inner IP packet, including the TLS-encrypted payload, inner IP header, and any transport-layer headers.
- **Encryption:** IPsec ESP (typically AES-CCM or AES-GCM).
- **Note:** In tunnel mode, the outer IP header (source = VPN client on laptop, destination = VPN gateway) is in the clear, but **everything after it** is encrypted.

#### 4. Data link layer — WPA/WPA2 encryption

Alice's laptop sends the IPsec-encrypted frame over the coffee-shop WiFi link. The link layer uses **WPA (or WPA2) with WPA-PSK** authentication and typically **AES-CCMP** (derived from the WPA pairwise master key). Every wireless frame transmitted over the air is encrypted at the MAC sublayer.

- **What is encrypted:** The entire MAC frame payload (i.e., the IPsec-encrypted IP packet), plus certain MAC header fields.
- **Encryption:** AES-CCMP (Counter Mode with CBC-MAC Protocol).
- **Important:** Eve is on the same WiFi network but does not possess the WPA pre-shared key. Therefore, she cannot decrypt these frames.

---

## Summary table

| Order | Layer | Protocol | What is encrypted |
|-------|-------|----------|-------------------|
| 1st (innermost) | Application | Skype proprietary encryption | Raw audio/video media samples |
| 2nd | Transport | TLS/SSL | Skype-encrypted media + TLS headers |
| 3rd | Network | IPsec ESP (tunnel mode) | TLS-encrypted payload + inner IP header |
| 4th (outermost) | Data Link | WPA/WPA2 (AES-CCMP) | IPsec-encrypted packet + MAC header fields |

---

## Conclusion

The content of the Skype call is encrypted **4 times**:

1. **At the application layer** by Skype's proprietary media encryption.
2. **At the transport layer** by the TLS record protocol.
3. **At the network layer** by IPsec ESP in tunnel mode.
4. **At the data link layer** by WPA/WPA2 AES-CCMP.

From Eve's vantage point in the coffee shop, every single byte she captures on the wireless medium is encrypted under all four of these schemes simultaneously. She would need all four corresponding keys (WPA PSK, TLS session keys, IPsec SA keys, and Skype encryption keys) to recover the original media content — which, given Eve's limited position (same WiFi but no PSK), she cannot obtain.

This layered ("onion-like") encryption is a fundamental principle of defense in depth in network security, providing strong confidentiality guarantees even if one layer is weakened.
