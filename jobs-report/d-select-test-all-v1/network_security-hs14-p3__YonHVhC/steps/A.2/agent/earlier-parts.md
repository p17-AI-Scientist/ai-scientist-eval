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

# Answer to Question A.1

**Number of encryptions:** **Three**

**Layers at which the Skype media payload is encrypted (from Eve’s point of view):**

1. **Data‑link layer – WPA/WPA2**
   * The wireless LAN uses WPA (or WPA2) with a pre‑shared key obtained from the barista. All frames transmitted over the air are encrypted with the WPA PTK. This protects the entire IP packet (including the later IPsec payload) from any eavesdropper on the Wi‑Fi link.

2. **Network layer – IPsec tunnel mode**
   * Alice’s laptop establishes a corporate VPN using *tunnel‑mode* IPsec. The original IP packet that carries the Skype traffic is encapsulated inside a new IP header and the payload is encrypted (ESP). Eve therefore sees only an encrypted ESP payload; the original source/destination addresses and the Skype payload are hidden.

3. **Application (or transport) layer – Skype’s own end‑to‑end encryption**
   * Skype encrypts its signalling and media. Signalling is protected by TLS (or a similar secure channel) and the voice/video payload is protected by SRTP. This encryption is performed by the Skype client on Alice’s device and by the Skype server on the other end, independent of the underlying IPsec tunnel. Consequently, even if an attacker could peel off the outer IPsec layer, the Skype payload would still be unreadable.

---

**Reasoning**

- Eve is physically present in the coffee shop and can capture the wireless frames. The first visible protection she encounters is the WPA encryption at the link layer.
- After the WPA layer, the packet is still an IP packet that is destined for the corporate VPN gateway. Because the VPN is configured in *tunnel mode*, the original IP packet (which already contains the encrypted Skype payload) is encapsulated and encrypted with ESP. Thus a second, independent encryption layer is applied.
- Finally, Skype itself encrypts the call data end‑to‑end. This encryption is performed before the packet is handed to the OS network stack, so it is encapsulated inside the IPsec payload and consequently also inside the WPA‑encrypted frame. Hence a third encryption.

Therefore, from Eve’s perspective the content of the Skype call is encrypted **three times**, at the **link‑layer (WPA), network‑layer (IPsec tunnel‑mode), and application‑layer (Skype/TLS‑SRTP)**.
