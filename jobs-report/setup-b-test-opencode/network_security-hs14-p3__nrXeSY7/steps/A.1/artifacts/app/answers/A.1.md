# Answer A.1

**How many times is the content of the Skype call encrypted (as seen from Eve in the coffee shop) and at which layers?**

---

Eve can observe the traffic on the Wi‑Fi link that Alice uses.  The same bits travel through three distinct security mechanisms, each performed at a different OSI/TCP‑IP layer:

1. **Link‑layer encryption – WPA2 (or WPA3)***
   * **Layer:** Data‑link (Layer 2).  The Wi‑Fi radio uses the pre‑shared password supplied by the barista to encrypt every 802.11 frame with a per‑session temporal key (TK).  Consequently, the *entire* Ethernet‑style frame – including the IP header, TCP/UDP headers and the encrypted Skype payload – is ciphertext on the air.  From Eve’s perspective the first, outermost encryption is the WPA protection.

2. **Network‑layer encryption – IPsec in tunnel mode***
   * **Layer:** Network (Layer 3).  Alice’s laptop has an active IPsec tunnel to the corporate gateway.  In tunnel mode the original IP packet (which already carries the encrypted Wi‑Fi frame) is encapsulated inside a new IP packet whose payload is protected by the ESP (Encapsulating Security Payload) protocol.  ESP provides confidentiality (and integrity) of the *inner* IP packet.  Thus the Skype packets are encrypted again by IPsec before they leave the laptop.

3. **Application‑layer encryption – Skype’s own end‑to‑end protection***
   * **Layer:** Application (Layer 7) – or, more precisely, the transport that Skype uses (TLS/DTLS for signalling and SRTP for media).  Skype encrypts the voice/audio stream before handing it to the operating system’s socket API.  This means that even after the IPsec header is removed at the corporate gateway, the payload that reaches the Skype server (and ultimately the other participant) is still ciphertext produced by Skype’s end‑to‑end crypto.

### Summary
- **Number of encryptions:** **Three** distinct encryptions of the call content are visible to Eve.
- **Layers:**
  1. **Layer 2 (Data link):** WPA/WPA2‑PSK.
  2. **Layer 3 (Network):** IPsec ESP in tunnel mode.
  3. **Layer 7 (Application):** Skype’s own end‑to‑end encryption (TLS/DTLS + SRTP).

Eve therefore never sees the clear‑text audio; it is wrapped in three successive cryptographic layers before it reaches the physical medium.
