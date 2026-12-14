# Answer A.1

**How many times is the content of the Skype call encrypted (as seen from the viewpoint of Eve, who is sitting in the coffee shop with Alice), and at which layers?**

---

### Summary
- The Skype payload is encrypted **three** times.
- The encryptions occur at the following layers of the OSI model (or the equivalent TCP/IP stack):
  1. **Application layer** – Skype’s own end‑to‑end encryption (typically based on TLS/DTLS and SRTP).
  2. **Network layer** – Tunnel‑mode IPsec (ESP) encrypts the entire IP packet, including the already‑encrypted Skype payload.
  3. **Data‑link layer** – WPA/WPA2‑PSK encrypts the 802.11 frame payload that carries the IPsec‑encrypted packet.

---

### Detailed reasoning
1. **Application‑level encryption (Skype)**
   - Skype encrypts voice/video data before it is handed to the operating system’s socket interface.  This is end‑to‑end encryption performed by the Skype client, protecting the media payload from any observer on the path.  From Eve’s perspective, even if she could see the bytes after the lower‑layer encryptions are removed, the Skype payload would still be ciphertext.

2. **Network‑level encryption (IPsec tunnel mode)**
   - Alice’s laptop subsequently encapsulates the whole IP packet (which already contains the Skype ciphertext) inside an IPsec ESP packet.  In tunnel mode a new outer IP header is added and the original IP packet – including the Skype payload – is encrypted and authenticated.  Eve, after capturing the Wi‑Fi frames and (hypothetically) stripping the WPA protection, would see only the ESP ciphertext; the inner Skype ciphertext remains unreadable.

3. **Data‑link‑level encryption (WPA/WPA2‑PSK)**
   - The Wi‑Fi link between Alice’s laptop and the coffee‑shop access point is protected by WPA/WPA2 using the pre‑shared password supplied by the barista.  The entire MAC frame payload – i.e., the IPsec ESP packet – is encrypted with a per‑session key derived from the PSK.  Eve, who is physically present in the coffee shop, can only capture the radio‑frequency frames; the content she sees is the WPA ciphertext.

### Observation from Eve’s point of view
- **First layer she encounters**: the 802.11 frame ciphertext (WPA).  She cannot recover the IPsec ESP packet without the Wi‑Fi key.
- **If the WPA layer were removed** (e.g., by the barista’s AP decrypting for legitimate clients), the next visible ciphertext would be the ESP payload (IPsec).  This still hides the Skype payload.
- **If the IPsec layer were also removed** (e.g., by a corporate gateway that terminates the VPN), the remaining visible ciphertext would be the Skype payload, which is still encrypted by Skype’s own protocol.
- **Only after all three layers are stripped** (which would require compromising the Wi‑Fi PSK, the corporate VPN keys, and the Skype session keys) would the plaintext of the call be exposed.

---

**Therefore, the content of the Skype call is encrypted three times, at the Application, Network (IPsec), and Data‑link (WPA) layers.**
