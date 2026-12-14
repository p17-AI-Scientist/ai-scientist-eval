# Question A.2 — One Advantage and One Disadvantage of the Arrangement

**Arrangement:** Alice connects to a corporate VPN (tunnel-mode IPsec) over a WPA-protected coffee shop Wi-Fi network to check email and make Skype calls.

---

## Advantage: End-to-end security beyond the Wi-Fi link

**Claim:** The corporate VPN extends confidentiality and integrity protection well beyond the local wireless link, protecting all traffic from Alice to her corporate network over the public Internet.

**Reasoning:** WPA (typically WPA2 or WPA3 with AES-CCMP) only secures the communication between Alice's laptop and the local access point. Once frames leave the access point and travel through the access point's upstream network, across the public Internet, to the corporate VPN gateway, they are no longer protected by WPA. Without the VPN, this traffic would traverse the Internet in the clear (or at best, with whatever application-level encryption is independently deployed). By establishing a tunnel-mode IPsec Security Association with the corporate gateway, every packet — whether it is email, a Skype call, or any other traffic — is encrypted and integrity-protected from Alice's laptop all the way to the corporate network. This is crucial on untrusted networks where an attacker could perform traffic analysis, replay attacks, or injection on the public Internet between the coffee shop and the corporate perimeter.

---

## Disadvantage: Performance overhead from stacked encryption

**Claim:** The arrangement introduces significant performance overhead due to multiple layers of encryption and encapsulation, resulting in increased latency, reduced throughput, and higher CPU utilization — which is particularly detrimental to real-time applications like voice/video calls.

**Reasoning:** Each layer of encryption and encapsulation adds overhead:

- **WPA** encrypts every frame on the wireless link and adds its own headers/trailer, consuming CPU cycles on Alice's laptop and the access point, while also adding several bytes per frame.
- **IPsec tunnel mode** adds an outer IP header, an ESP header, and an ESP trailer (including integrity check data and padding), plus encrypts the entire inner packet. This increases per-packet overhead by roughly 20–60 bytes depending on the algorithm and padding, and doubles the encryption work — once for WPA and once for IPsec ESP.
- **Skype's own application-layer encryption** adds yet another layer of CPU-intensive symmetric encryption on the media payload.

For a Skype call, where low latency and consistent bandwidth are essential, this stacked overhead can manifest as increased jitter, reduced audio quality, call drops, or higher battery consumption on Alice's laptop. In contrast, bypassing the VPN (if the coffee shop were trusted) would avoid the IPsec overhead entirely at the cost of exposing traffic on the public Internet.
