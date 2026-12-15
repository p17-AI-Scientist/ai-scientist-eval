# Question A.2 — One Advantage and One Disadvantage

## Advantage: Defense in Depth and Corporate Traffic Isolation

The arrangement provides strong **defense in depth**. The WPA pre-shared key is a shared secret that the barista distributes to all customers — Eve, by virtue of being in the coffee shop, can obtain this key and decrypt all WPA-encrypted frames on the air. However, this does **not** compromise the confidentiality of Alice's corporate traffic, because the IPsec tunnel encrypts the entire IP packet (including TLS headers and the Skype-encrypted media) independently of the link-layer security.

Even if Eve possesses the WPA key, she is stopped at the IPsec layer. She cannot read the encapsulated corporate traffic without the IPsec Security Association (SA) keys, which are derived through a separate key-management protocol (e.g., IKE) and are known only to Alice's laptop and the corporate VPN gateway. This provides **strong isolation**: Alice's corporate traffic appears as opaque ciphertext to all intermediate networks (the WiFi network, the ISP, any routers along the way). The corporate VPN effectively creates a private, encrypted "tunnel" through the public infrastructure.

Furthermore, if the WPA password were compromised in the future, Alice's ongoing sessions remain protected because the higher-layer protocols (TLS, IPsec) use their own key-exchange mechanisms (e.g., ECDHE) that provide forward secrecy independently of the WPA key.

## Disadvantage: Performance Overhead from Multiple Encryption/Decapsulation Layers

The arrangement introduces **significant performance overhead** due to multiple nested encryption and encapsulation layers. Each packet must undergo:

1. **Skype encryption** at the application layer.
2. **TLS record encryption** (including HMAC/authenticated encryption overhead).
3. **IPsec ESP encapsulation and encryption** — this adds an IP header, ESP header, ESP trailer (padding, next header, SPI, ICV), and encryption overhead. Tunnel mode adds a *full* additional IP header.
4. **WPA/AES-CCMP encryption** at the MAC sublayer, which adds a MIC (Message Integrity Code) trailer.

Each layer adds **overhead** (headers, padding, authentication tags) that increases the packet size, and each layer requires **computational work** (encryption, MAC computation, decapsulation). This results in:

- **Increased latency** due to processing time at each layer and larger packet sizes requiring more transmission time.
- **Reduced effective throughput** because the encrypted + encapsulated packets are larger, consuming more airtime on the wireless link (which already has limited capacity and higher loss rates than wired links).
- **CPU burden** on Alice's laptop, which is particularly relevant if the device is a resource-constrained endpoint.

Additionally, the **MTU** of the underlying physical network (e.g., the WiFi link) is not increased by the VPN, so the added encapsulation headers from IPsec can cause IP fragmentation, further degrading performance.

---

## Conclusion

- **Advantage:** Defense in depth ensures that corporate traffic remains confidential even on an untrusted network — a compromised or shared WPA key does not expose the IPsec-encrypted payload.
- **Disadvantage:** Nested encapsulation and multiple encryption layers impose measurable overhead in terms of latency, throughput, and computational cost, which is especially impactful on resource-constrained devices and wireless links.
