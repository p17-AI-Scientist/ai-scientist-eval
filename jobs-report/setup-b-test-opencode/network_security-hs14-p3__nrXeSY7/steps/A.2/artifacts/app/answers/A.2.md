# Answer A.2

**Advantage** – *Defense‑in‑depth*.

- Because the call is protected at three independent layers (link, network, and application), an attacker would have to break **all** of them to obtain the clear‑text audio.  Even if the Wi‑Fi password were compromised (e.g., via a rogue access point), the IPsec tunnel would still keep the traffic confidential, and vice‑versa.  This layered security greatly reduces the risk of a single point of failure and limits the impact of any one compromised mechanism.

**Disadvantage** – *Increased overhead and latency*.

- Each encryption step adds processing (CPU for crypto, packet encapsulation/decapsulation) and extra header bytes.  The WPA frame adds a 4‑byte MIC and IV; IPsec in tunnel mode adds new IP and ESP headers (≈ 20‑40 bytes) plus authentication data; Skype adds its own TLS/SRTP overhead.  The cumulative effect is larger packet sizes, higher bandwidth consumption, and additional latency, which can degrade real‑time voice quality, especially on limited‑capacity links such as a public Wi‑Fi hotspot.

Both points follow directly from the layered architecture described in the scenario.
