**Answer A.1**

Under the usual full-tunnel assumption, the Skype call content is encrypted **three times**:

1. **Application layer (L7):** Skype encrypts the call/media between Alice’s Skype client and Bob’s Skype client. This is the innermost encryption.
2. **Network layer (L3):** The Skype IP packets are carried through Alice’s corporate VPN using **tunnel-mode IPsec/ESP**, so IPsec encrypts the entire inner IP packet between Alice’s laptop and the VPN gateway. This is not end-to-end; the VPN gateway decrypts it before forwarding traffic onward.
3. **Data-link/link layer (L2):** The resulting IPsec packets are sent over the coffee-shop Wi-Fi and are encrypted by **WPA/WPA2** between Alice’s laptop and the wireless access point. The access point decrypts this layer.

Thus, from Eve’s viewpoint on the wireless medium, the wireless frame is WPA-encrypted; inside it is an IPsec-encrypted tunnel packet; inside that is the Skype-encrypted call content. Hence the content is nested inside **three encryption layers: WPA at L2, IPsec at L3, and Skype at L7/application**.

Caveat: if Eve is an authorized Wi-Fi user who knows the WPA PSK and can recover Alice’s pairwise key, then WPA is transparent to Eve and only the IPsec and Skype layers protect the content from her. If split tunneling is configured so that Skype traffic bypasses the VPN, the IPsec layer would be absent. Under the standard assumption that the VPN is a full tunnel and Eve lacks the WPA key, the answer is **three times: WPA, IPsec, Skype**.
