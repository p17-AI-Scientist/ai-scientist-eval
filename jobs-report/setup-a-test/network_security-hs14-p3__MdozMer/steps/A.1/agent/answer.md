Assuming Alice’s Skype traffic is routed through the active tunnel-mode IPsec VPN, the Skype call content is encrypted **three times** on the coffee-shop wireless link:

1. **Data-link layer (L2): WPA/WPA2** encrypts the 802.11 wireless frame between Alice’s laptop and the access point.
2. **Network layer (L3): IPsec in tunnel mode** encrypts the entire original IP packet, including the Skype payload, between Alice’s laptop and the corporate VPN gateway.
3. **Application/transport layer: Skype’s own encryption** protects the call content end-to-end between Alice and Bob.

From Eve’s viewpoint in the coffee shop, she sees the outermost WPA-protected frame. If she knows the shared WPA password and can capture the handshake, she can remove the WPA layer, but the IPsec and Skype encryption remain. If Skype were configured to bypass the VPN via split tunneling, then only **two** layers would apply on the coffee-shop link: WPA at L2 and Skype’s own encryption. Under the usual full-tunnel assumption, the answer is **3 times: WPA, IPsec, and Skype**.
