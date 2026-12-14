# Question A.1 — Answer

The content of the Skype call is encrypted **three times**, at **three distinct layers**, as observed by Eve who is passively sniffing the coffee shop WiFi link.

---

### 1. Application layer — Skype end-to-end encryption

Skype encrypts the audio call data ( RTP/RTCP or its proprietary signaling) at the application layer before handing it to the transport layer. This is an end-to-end encryption mechanism: only Alice's Skype client and Bob's Skype client possess the keys needed to decrypt the media stream. From Eve's viewpoint, the application-layer payload is already ciphertext before it enters any lower layer of the protocol stack.

### 2. Network layer — IPsec tunnel mode encryption

The Skype-encrypted packet, encapsulated in an inner IP packet, is fed into the IPsec tunnel driver. In **tunnel mode**, IPsec encrypts the **entire inner IP packet** (original source/destination IP addresses, protocol header, and the already-encrypted Skype payload) and encapsulates it in a new outer IP header addressed to the corporate VPN gateway. The confidentiality is provided by the ESP (Encapsulating Security Payload) protocol using keys negotiated via IKE.

Eve (and indeed anyone on the path between Alice and the VPN gateway) can see the **outer IP header** in plaintext (source = Alice's IP, destination = VPN gateway's IP, protocol = ESP), but the **inner packet** is fully encrypted and authenticated by IPsec. Thus, the Skype payload — and even Alice's original IP address — remain hidden from Eve.

### 3. Data-link layer — WPA (802.11) encryption

As the IPsec-encrypted frame is transmitted over the air from Alice's wireless NIC to the coffee shop access point, the IEEE 802.11 MAC data frame is encrypted using WPA (WPA2/WPA3) with a temporal key derived during the 4-way handshake. WPA provides hop-by-hop (link-layer) confidentiality between the client and the AP. Eve, who is on the same wireless network, can capture the raw 802.11 radio frames but cannot decrypt the encrypted data frames without the Pairwise Master Key (PMK).

---

### Summary table

| Layer          | Protocol / Mechanism    | Scope of Encryption                           | Keys known to Eve? |
|----------------|-------------------------|-----------------------------------------------|--------------------|
| Application    | Skype (SRTP/proprietary)| Skype media payload only                      | No                 |
| Network        | IPsec ESP (tunnel mode) | Entire inner IP packet + Skype payload        | No                 |
| Data-link      | WPA (AES-CCMP)          | 802.11 MAC frame body (APDUs)                 | No (PMK secret)    |

---

### Reasoning

The three encryptions are **cumulative** (nested): the plaintext Skype data is first encrypted by Skype, then the result is encrypted by IPsec, and finally the IPsec ciphertext is encrypted by WPA for over-the-air transmission. Eve sitting in the coffee shop faces **all three** encryption barriers when trying to observe the Skype call content:

- Breaking WPA alone would expose her to IPsec-encrypted packets whose inner contents she still could not decrypt.
- Breaking IPsec alone (or in addition to WPA) would expose the Skype application-layer ciphertext, which is still protected by Skype's keys.
- Breaking Skype's encryption would require compromising the end-to-end session keys, which is independent of the network-level encryptions.

Consequently, the Skype call content is encrypted **three times**, at the **data-link layer (WPA)**, the **network layer (IPsec)**, and the **application layer (Skype)**.
