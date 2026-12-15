# Earlier parts of this exam question

This question has earlier parts, already answered. The parts below were judged relevant to the part you are answering now. Each gives that part's question and the answer that was submitted for it. The problem setup they establish applies to your part too. Earlier parts not shown were judged irrelevant; do not assume they did not exist.

## Earlier part 1

You are taking a written university "Network Security" exam.

# Topic: Secure Channels: Principles, VPN, SSH (6 points)

# Question A: Secure Channels

## Problem context

Alice sits down in a coffee shop, gets a WPA password for the WiFi connection from the barista, and connects her laptop to her corporate VPN (using tunnel-mode IPsec) to check her email. While she is downloading her messages, Bob notices she is online, and calls her via Skype.

## Question A.1 (1 point)

How many times is the content of the Skype call encrypted (as seen from the viewpoint of Eve, who is sitting in the coffee shop with Alice), and at which layers?

## How to submit

Write your complete answer to `/app/answers/A.1.md` in Markdown (LaTeX or Unicode math is fine). Give rigorous reasoning for each claim, as in a written exam. Only this file is graded.


### Answer submitted for part 1

# Answer to Question A.1 — Secure Channels

## Answer: The Skype call content is encrypted **3 times**, at the **link layer**, the **network layer**, and the **application layer**.

---

## Detailed Analysis

We trace the Skype call's traffic as it leaves Alice's laptop, traverses the coffee shop WiFi, passes through the IPsec VPN tunnel, and travels across the Internet to Bob. From Eve's perspective — she is in the same coffee shop and has physical proximity to Alice's wireless communications — every encryption layer on the path protects the Skype content from being read.

### Layer 1 — Link Layer (802.11 / WPA)

Alice connects to the coffee shop's WiFi access point using a WPA (or WPA2/WPA3) pre-shared key. WPA encrypts all 802.11 frames transmitted between Alice's wireless NIC and the access point on the shared wireless medium. Eve, even if she is associated with the same WiFi network and actively sniffs the air interface, would only observe WPA-encrypted frames. She cannot decrypt the payload without the WPA passphrase.

**Type of encryption:** Symmetric key encryption derived from the PSK via the 4-way handshake (PMK → PTK → GTK).
**Layer:** Data Link Layer (IEEE 802.11 MAC / PHY).

### Layer 2 — Network Layer (IPsec Tunnel Mode)

Alice's IP traffic is routed through an IPsec tunnel to her corporate VPN gateway. In **tunnel mode**, IPsec encapsulates the entire original IP packet — including its transport-layer header (TCP/UDP) and application-layer payload — inside a new outer IP header, and then protects the inner packet using the Encapsulating Security Payload (ESP) protocol. ESP provides confidentiality by encrypting the inner IP packet. Thus, the Skype data (which is already encrypted by Skype) is encrypted **again** at the network layer.

**Type of encryption:** Symmetric key encryption established via IKE (Internet Key Exchange), using ESP in encryption mode.
**Layer:** Network Layer (IPv4/IPv6).

### Layer 3 — Application Layer (Skype End-to-End Encryption)

Skype employs its own proprietary end-to-end encryption protocol for media streams. When Bob calls Alice, the audio data is encrypted by Skype on Alice's device before being passed to the transport layer. This means the Skype call content is encrypted at the application layer, and only Bob's Skype client can decrypt it. This is independent of and *additional* to the lower-layer protections.

**Type of encryption:** Proprietary symmetric encryption (built on TLS-derivative protocols and SRTP-like media encryption).
**Layer:** Application Layer.

---

## Summary Table

| # | Layer | Protocol | What is encrypted |
|---|-------|----------|-------------------|
| 1 | Application | Skype protocol | The Skype media/audio content |
| 2 | Network | IPsec (ESP, tunnel mode) | The entire inner IP packet, including the Skype-encrypted data |
| 3 | Link | WPA (802.11) | The WiFi frames carrying the IPsec-encapsulated packets |

---

## Reasoning

From Eve's viewpoint in the coffee shop:

1. The **first** encryption she would encounter is at the **link layer** — WPA protects the over-the-air traffic between Alice and the access point.
2. Inside those WPA frames, the **second** layer of encryption is **IPsec** at the network layer — the IPsec tunnel encrypts everything before the packets leave Alice's machine.
3. Inside the IPsec payload, the **third** layer is **Skype's own encryption** — the actual call content is encrypted end-to-end by Skype itself.

Therefore, the content of the Skype call is encrypted **3 times**, at the **application layer (Skype)**, the **network layer (IPsec)**, and the **link layer (WPA)**.
