# Answer A.1 – Encryption of the Skype Call

**Question:** How many times is the content of the Skype call encrypted (as seen from Eve’s viewpoint) and at which OSI layers?

---

## Short answer
The Skype call payload is encrypted **three** times:

1. **Application layer** – Skype’s own end‑to‑end encryption (often built on TLS/DTLS).
2. **Network layer** – IPsec in tunnel mode, which encrypts the entire original IP packet (including the already‑encrypted Skype payload).
3. **Data‑link layer** – WPA/WPA2 (or newer) encryption of the Wi‑Fi frames between Alice’s laptop and the coffee‑shop access point.

---

## Detailed reasoning

1. **Skype encryption (Application layer, OSI Layer 7)**
   *Skype encrypts the voice/audio payload before it is handed to the operating system’s networking stack.  This is an end‑to‑end protection between Alice’s Skype client and Bob’s Skype client.  From Eve’s point of view the plain‑text voice data never leaves Alice’s device in clear form.

2. **IPsec tunnel‑mode (Network layer, OSI Layer 3)**
   *Alice’s laptop establishes a corporate VPN using tunnel‑mode IPsec. In tunnel mode a *new* IP header is added, and the original IP packet (which already contains the Skype‑encrypted payload) is encrypted with ESP (Encapsulating Security Payload).  Thus the whole original packet, including the Skype ciphertext, is wrapped inside an IPsec‑protected envelope.  Eve can see only the outer IP header and the ESP ciphertext.

3. **WPA/WPA2 (Data‑link layer, OSI Layer 2)**
   *The coffee‑shop Wi‑Fi link uses WPA/WPA2 (or a later variant).  Every 802.11 frame transmitted over the air is encrypted with a per‑session key derived from the WPA password.  Consequently the IPsec packet (which already carries the doubly‑encrypted Skype data) is further encrypted at the link layer before it is emitted on the air.  Eve, who is a passive eavesdropper on the same Wi‑Fi network, can only capture the encrypted 802.11 frames.

Because each of these mechanisms operates at a distinct layer of the protocol stack, the payload is wrapped three times, each layer providing independence of the others.  Eve would need to break **all three** layers to recover the original voice content.

---

**Therefore, the content of the Skype call is encrypted three times – at the Application (Skype), Network (IPsec tunnel‑mode), and Data‑link (WPA) layers.**
