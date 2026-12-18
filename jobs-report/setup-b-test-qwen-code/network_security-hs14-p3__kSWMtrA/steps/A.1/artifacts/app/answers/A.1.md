# Answer A.1 – Encryption of the Skype Call

**Result:** The payload of the Skype call is encrypted **three** times as observed by an eavesdropper (Eve) on the coffee‑shop Wi‑Fi.

---

## 1. Application‑layer encryption (Skype)
- Skype (like most modern VoIP/messaging services) establishes a TLS/DTLS session and protects media with SRTP.  
- This encryption is **end‑to‑end** between Alice’s Skype client and the Skype server (or the peer).  
- From Eve’s perspective the **application data** (the voice/video payload) is already ciphertext before any network processing occurs.

## 2. Network‑layer encryption (IPsec – tunnel mode)
- Alice has a corporate VPN that uses *tunnel‑mode IPsec*.  
- In tunnel mode the **entire original IP packet** (including the encrypted Skype payload) is encapsulated and encrypted with ESP (Encapsulating Security Payload).  
- Consequently, the ciphertext produced by Skype is placed inside an IPsec packet, which is then encrypted again.  
- Eve therefore sees an IPsec‑encrypted packet; without the VPN keys she cannot recover the inner IP packet nor the Skype ciphertext.

## 3. Data‑link‑layer encryption (Wi‑Fi WPA/WPA2)
- The coffee‑shop Wi‑Fi uses WPA (or WPA2) to protect the wireless medium.  
- WPA encrypts each 802.11 frame with a per‑session PTK derived from the PSK given by the barista.  
- The **whole IPsec packet** (including its encrypted payload) is transmitted inside a WPA‑protected frame.  
- Eve, who is only able to capture the over‑the‑air frames, sees only the WPA ciphertext.

---

## Summary of Encryption Layers
| Layer (OSI model) | Protocol / Mechanism | What is encrypted at this layer | Visibility to Eve |
|-------------------|----------------------|--------------------------------|-------------------|
| **Application** (Layer 7) | Skype (TLS/DTLS + SRTP) | Voice/video payload (already ciphertext) | **Encrypted** – appears as TLS/SRTP ciphertext inside the IP packet |
| **Network** (Layer 3) | IPsec – ESP, tunnel mode | Entire original IP packet (including Skype ciphertext) | **Encrypted** – appears as ESP ciphertext inside the Wi‑Fi frame |
| **Data Link** (Layer 2) | WPA/WPA2 (CCMP/AES) | Entire IPsec packet (the ESP ciphertext) | **Encrypted** – appears as a scrambled 802.11 frame on the wireless medium |

Thus, from Eve’s point of view the Skype call traverses **three distinct encryption stages**: application‑level (Skype), network‑level (IPsec tunnel), and link‑level (Wi‑Fi WPA).  Each stage independently provides confidentiality, so the content is encrypted three times.
