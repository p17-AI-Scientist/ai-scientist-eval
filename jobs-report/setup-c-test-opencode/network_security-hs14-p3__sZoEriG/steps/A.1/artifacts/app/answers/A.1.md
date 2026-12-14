# Answer A.1 – Encryption of the Skype call

**Question:**  *How many times is the content of the Skype call encrypted (as seen from the viewpoint of Eve, who is sitting in the coffee shop with Alice), and at which layers?*

---

### Reasoning

1. **Link‑layer protection (WPA‑PSK)**
   * **What happens:**  The Wi‑Fi access point encrypts every frame that travels over the wireless medium with the pre‑shared key that the barista gave Alice.  This is a *layer‑2* (OSI Data Link) protection.
   * **Eve’s view:**  She can capture the 802.11 frames, but the payload of each frame is already encrypted by WPA.  Hence the *first* encryption of the Skype payload occurs here.

2. **Network‑layer protection (IPsec tunnel mode)**
   * **What happens:**  Alice’s laptop establishes a corporate VPN using *tunnel‑mode IPsec*.  In tunnel mode the entire original IP packet (including the transport‑layer header and the Skype application data) is placed inside an ESP payload and encrypted.  This is a *layer‑3* (OSI Network) protection.
   * **Eve’s view:**  After the Wi‑Fi de‑cryption (which she cannot perform), the next encryption she sees is the ESP payload.  Therefore the *second* encryption of the Skype payload is performed by IPsec.

3. **Application‑layer protection (Skype’s own end‑to‑end encryption)**
   * **What happens:**  Skype (like most modern VoIP services) encrypts its media streams with its own cryptographic protocol (built on top of TLS/DTLS, SRTP, etc.).  This encryption is applied **inside** the payload that IPsec later encrypts.  It resides at the *application* layer (OSI layer 7), technically on top of the transport layer (TCP/UDP – layer 4).
   * **Eve’s view:**  Even if Eve could somehow strip the outer IPsec ESP (which she cannot), the media would still be encrypted by Skype.  This constitutes the *third* encryption of the call content.

### Answer

- The Skype call content is encrypted **three times** from Eve’s perspective.
- The encryptions occur at the following OSI layers:
  1. **Layer 2 – Link layer:** WPA‑PSK on the Wi‑Fi link.
  2. **Layer 3 – Network layer:** IPsec ESP in tunnel mode (the corporate VPN).
  3. **Layer 7 – Application layer:** Skype’s own end‑to‑end encryption (built on TLS/DTLS/SRTP).

Thus, Eve would have to break three independent cryptographic protections—Wi‑Fi, the corporate IPsec tunnel, and Skype’s application‑level encryption—to obtain the plaintext of the call.
