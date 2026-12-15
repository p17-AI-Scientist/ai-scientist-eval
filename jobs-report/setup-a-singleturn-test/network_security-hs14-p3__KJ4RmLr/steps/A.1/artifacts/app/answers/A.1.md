**Answer – How many times is the Skype‑call content encrypted and at which OSI/TCP‑IP layers?**

| Encryption | OSI (or TCP‑IP) layer | What is encrypted (relative to the original voice payload) |
|------------|----------------------|------------------------------------------------------------|
| **Skype end‑to‑end crypto** | **Application (Layer 7)** – (implemented within the Skype client, typically using DTLS/SRTP‑like protection) | The raw audio (and any signalling) is encrypted by Skype before it is handed to the OS networking stack. |
| **IPsec (tunnel mode) ** | **Network (Layer 3)** – IPsec operates on the IP packet level. In tunnel mode the *entire original IP packet* (including its inner IP header and the Skype payload) is encapsulated and encrypted, then a new outer IP header is added. | The already‑encrypted Skype payload (plus its inner IP header) is protected again by IPsec, producing a new encrypted IP packet. |
| **WPA/WPA2 (PSK) ** | **Data‑link (Layer 2)** – the Wi‑Fi MAC layer (IEEE 802.11) encrypts every frame on the wireless link between Alice’s laptop and the access point. | The whole IPsec packet (including its outer IP header) is placed inside an 802.11 frame that is encrypted with the pre‑shared WPA key. |

### Reasoning

1. **Skype’s own encryption**  
   - Skype is a peer‑to‑peer VoIP application. Before any bytes leave the application, the audio stream is encrypted (often using DTLS/SRTP). Hence the *plain* voice never appears on the wire.

2. **IPsec tunnel‑mode**  
   - Alice’s laptop establishes a corporate VPN using *tunnel‑mode* IPsec. In this mode the **entire inner IP packet** (which already contains the Skype‑encrypted payload) is encrypted and encapsulated in a new outer IP header. This provides confidentiality at the network layer, independent of the underlying link‑layer protection.

3. **WPA/WPA2 on the Wi‑Fi link**  
   - The coffee‑shop AP uses WPA with a PSK. WPA encrypts every 802.11 MAC frame. Thus the outer IP packet (the IPsec‑protected packet) is carried inside a Wi‑Fi frame that is encrypted on the physical medium.

From Eve’s perspective (sitting in the same coffee shop), she can only capture the radio frames. Those frames are WPA‑encrypted, so she cannot see the outer IP header nor the inner IPsec payload. Consequently, the Skype voice data is **encrypted three times**: once by Skype (application layer), again by IPsec (network layer), and finally by WPA (data‑link layer).
