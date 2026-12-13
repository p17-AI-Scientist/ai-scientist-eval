**Answer A.2**

| Aspect | Description | Reasoning |
|--------|-------------|-----------|
| **Advantage** | **Defense‑in‑depth (layered security)** – the same traffic is protected at three independent layers (application, network, link). | If one protection layer is compromised (e.g., the Wi‑Fi PSK is cracked), the attacker still faces the IPsec ESP encryption; if the IPsec tunnel is broken (e.g., mis‑configuration), the Skype end‑to‑end encryption still hides the media. The probability that an adversary can break *all* three layers simultaneously is much lower than breaking any single layer, thus the overall confidentiality of the call is increased. |
| **Disadvantage** | **Performance overhead and latency** – each layer adds its own cryptographic processing (key schedule, encryption/decryption, integrity checks) and packet expansion (ESP headers, extra 802.11 MAC fields). | On a laptop with limited CPU (especially in a public‑place power‑constrained scenario) the cumulative cost can noticeably increase CPU usage, battery drain, and end‑to‑end delay. The extra headers also enlarge the frame, raising the chance of fragmentation and retransmission on the wireless link, which further degrades user experience (e.g., choppy audio/video). |

Thus the arrangement yields stronger confidentiality through multiple independent protections, but it comes at the price of higher computational and bandwidth overhead.
