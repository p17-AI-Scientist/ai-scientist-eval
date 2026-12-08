**Answer: Three times**, for Alice’s side of the Skype call as observed by Eve on the coffee-shop WLAN, assuming Alice’s corporate VPN is used in full-tunnel mode.

From outer to inner:

1. **Data-link layer — WPA/WPA2 (IEEE 802.11).**  
   Alice’s laptop encrypts each wireless frame to the coffee-shop access point using the WPA/WPA2 link-layer key. This protects the entire IP packet, including the IPsec packet, only over the wireless hop.

2. **Network layer — IPsec ESP in tunnel mode.**  
   The corporate VPN encrypts the original IP packet—containing the Skype UDP/RTP traffic—inside an IPsec ESP tunnel between Alice’s VPN client and the corporate VPN gateway. In tunnel mode, the entire inner IP packet is encrypted; only an outer IP header is visible.

3. **Application layer — Skype.**  
   The Skype call media itself is encrypted by Skype’s own application-level/overlay encryption (e.g., SRTP or equivalent). This encryption is between the Skype endpoints and is independent of, and additional to, the VPN and WLAN encryption.

Thus Eve sniffing the coffee-shop wireless medium sees nested ciphertext:

\[
\text{WPA ciphertext}\bigl(\text{IPsec ESP ciphertext}(\text{Skype ciphertext(media)})\bigr).
\]

If Eve knows the WPA key and captures the handshake, she may remove the outermost WPA layer, but she still faces the IPsec ESP encryption and the Skype encryption. If split tunneling were configured so that Skype traffic bypassed the corporate VPN, then the Skype flow would have only two encryption layers over the WLAN—WPA and Skype—but under the usual full-tunnel interpretation of the stated VPN setup, the call content is encrypted **three times**.
