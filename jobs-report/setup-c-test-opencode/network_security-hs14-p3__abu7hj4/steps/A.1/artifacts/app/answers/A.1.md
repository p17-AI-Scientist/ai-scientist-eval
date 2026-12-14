# Answer A.1: Number of Encryptions of the Skype Call Content

**Answer: The content of the Skype call is encrypted 3 times**, at three different layers of the protocol stack, as seen from Eve's viewpoint (who is located in the coffee shop with Alice).

---

## Layer 1 — Application Layer: Skype's Own Encryption

Skype encrypts the call's audio media stream using its own proprietary encryption protocol, which is based on Secure Real-Time Transport Protocol (SRTP) with AES-256 in CBC mode for the media and Diffie–Hellman key exchange for session key establishment. This is the *first* encryption layer applied to the Skype call content. Without this encryption, an observer would be able to read the raw audio.

**Result:** An eavesdropper sees ciphertext of the encrypted audio payload (SRTP ciphertext).

---

## Layer 2 — Network Layer: IPsec Tunnel-Mode Encryption

Alice's laptop routes all traffic destined for the Skype server through the corporate VPN tunnel established with IPsec in tunnel mode. In tunnel mode, the IPsec encapsulation protocol (ESP) encrypts the *entire original IP packet*, including both the original payload and the original IP header. The Skype-encrypted SRTP packet sits inside this original IP packet's payload, which is then encrypted and encapsulated by IPsec.

This constitutes the *second* encryption layer. Even if someone could break the WPA link encryption, the traffic would still be protected by IPsec encryption.

**Result:** An eavesdropper sees ciphertext of the IPsec-ESP packet, containing a ciphertext of the original IP packet (which itself contains SRTP ciphertext).

---

## Layer 3 — Data Link / Wireless Link Layer: WPA Encryption

Alice's laptop communicates with the coffee shop's wireless access point over an IEEE 802.11 Wi-Fi link secured with WPA (or WPA2). WPA uses the Temporal Key Integrity Protocol (TKIP) or CCMP (AES-CCMP) to encrypt every frame transmitted over the wireless link. This means that every frame Alice's laptop sends — including the IPsec-encrypted packets — is encrypted at the link layer before it is transmitted over the air.

This constitutes the *third* encryption layer. Eve, sitting in the coffee shop and potentially able to capture radio frames on the same Wi-Fi channel, would see WPA-encrypted frames. She cannot decrypt them without the WPA pairwise master key (PMK), which is derived from the passphrase provided by the barista.

**Result:** An eavesdropper captures radio frames that are encrypted with WPA session keys. Inside each frame is the IPsec-encrypted payload, which in turn contains the Skype-encrypted call content.

---

## Summary

From Eve's viewpoint as a passive eavesdropper in the coffee shop, the Skype call content is encrypted **three times**, at the following layers (listed in order from outermost to innermost):

| # | Layer | Protocol | What is encrypted |
|---|-------|----------|-------------------|
| 1 | Data Link (Layer 2) | WPA/WPA2 (IEEE 802.11) | All frames between Alice's laptop and the AP |
| 2 | Network (Layer 3) | IPsec ESP (Tunnel Mode) | Entire original IP packet |
| 3 | Application (Layer 7) | Skype (SRTP-based) | The actual audio/media call content |

Thus, **the answer is 3**.

---

### Additional Notes

- **No additional TLS/TCP-level encryption**: Skype uses its own application-layer encryption rather than relying on standard TLS for media transport, so there is no separate TLS layer.
- **WPA only protects the wireless hop**: WPA encryption is terminated at the access point. The traffic from the AP to the Internet and beyond is not protected by WPA. However, the IPsec tunnel (Layer 3) and Skype encryption (Layer 7) continue to protect the data end-to-end regardless of the intermediate networks.
- **Skype signaling vs. media**: Skype typically uses separate encrypted channels for signaling (SIP over TLS) and media (SRTP). Both the signaling and media are encrypted, but the question specifically asks about the *content* of the Skype call (i.e., the audio media), which is covered by the three layers described above.
