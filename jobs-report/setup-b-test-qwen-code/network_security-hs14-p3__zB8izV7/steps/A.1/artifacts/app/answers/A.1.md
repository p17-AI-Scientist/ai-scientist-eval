# Answer to Question A.1

## Answer: 3 times

The content of the Skype call is encrypted **three times**, at three distinct layers of the protocol stack:

---

### 1. Application Layer — Skype Encryption

Skype encrypts the entire media stream end-to-end using its proprietary encryption (based on SRTP — Secure Real-Time Transport Protocol, along with additional proprietary obfuscation and authentication). The plaintext audio/video is encrypted before it ever leaves the Skype application. From the perspective of anyone observing the network traffic, the Skype payload is already ciphertext.

**Why this counts:** The original media content is transformed from plaintext to ciphertext at this layer. Any observer (including Eve) who can inspect the application payload sees only encrypted bytes.

---

### 2. Network Layer — Tunnel-Mode IPsec (ESP)

Alice's laptop routes the Skype traffic through her corporate VPN. In **tunnel-mode IPsec**, the entire inner IP packet is encapsulated and processed by the Encapsulating Security Payload (ESP) protocol. ESP provides:

- **Confidentiality** via encryption of the entire inner IP packet (header + payload), using a symmetric cipher (typically AES in CBC or GCM mode).
- **Integrity/authentication** via a Integrity Check Value (ICV).

Thus, the already-encrypted Skype payload (inside the inner UDP/IP datagram) is encrypted **a second time** by ESP.

**Why this counts:** The inner IP packet — including the encrypted Skype datagram — is itself encrypted by IPsec ESP. Eve cannot see the inner protocol headers or payload without the ESP security association (SA) keys.

---

### 3. Data Link Layer — WPA (802.11 encryption)

Alice connects to the coffee shop WiFi using WPA (WPA2/WPA3 with CCMP/AES encryption). All frames transmitted over the air on the 802.11 link are encrypted using the temporal key derived from the WPA pairwise master key (PMK). This means the IPsec-encrypted packets are encrypted **a third time** before being sent over the wireless medium.

**Why this counts:** WPA encrypts every 802.11 frame on the air interface. Even if Eve could somehow decrypt the IPsec ESP (which she cannot without the SA keys), she must first break WPA to capture the frames in the first place.

---

### What Eve Sees

Eve, sniffing the coffee shop WiFi, observes only WPA-encrypted 802.11 frames. Even if she could break WPA (e.g., by obtaining the WPA password through social engineering or a dictionary attack on the pairwise handshake), she would then see IPsec ESP packets — with the encrypted Skype payload hidden inside. She cannot decrypt either the IPsec tunnel or the Skype application-layer encryption without the respective keys.

### Summary Table

| Layer | Protocol | What is Encrypted |
|---|---|---|
| Application | Skype (SRTP / proprietary) | Audio/video media content |
| Network | IPsec ESP (tunnel mode) | Inner IP packet (including encrypted Skype payload) |
| Data Link | WPA (802.11 CCMP/AES) | All over-the-air frames |

**Therefore, the content of the Skype call is encrypted exactly 3 times.**
