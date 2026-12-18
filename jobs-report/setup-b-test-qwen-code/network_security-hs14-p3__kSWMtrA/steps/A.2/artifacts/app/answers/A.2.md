# Answer A.2 – One Advantage and One Disadvantage

**Advantage – Defense‑in‑depth (layered confidentiality)**

- The three independent encryption mechanisms (WPA/WPA2 at the data‑link layer, IPsec‑ESP tunnel mode at the network layer, and end‑to‑end TLS/DTLS + SRTP used by Skype at the application layer) protect the same traffic against different adversary capabilities.
- An eavesdropper who manages to break **one** of the layers (e.g., cracks the Wi‑Fi pre‑shared key) still faces the remaining layers.  Consequently the probability that the entirety of the Skype media is disclosed drops dramatically, which is precisely the principle of *defense‑in‑depth* taught in network security.
- This layered protection is especially valuable in public‑network settings such as a coffee‑shop where the wireless medium is easily observable.

**Disadvantage – Performance and overhead (latency, bandwidth, MTU fragmentation)**

- Each encryption layer adds processing work (cryptographic transforms, key management) and protocol overhead (extra headers, encapsulation).  The IPsec tunnel encapsulates the original IP packet, and the Wi‑Fi encryption adds per‑frame protection, which together increase the overall packet size.
- The larger packets may exceed the Path MTU, causing fragmentation and additional re‑assembly latency.  Moreover, the CPU cycles required for three independent encryptions can increase round‑trip time, which is noticeable in interactive real‑time communication such as a Skype call.
- In resource‑constrained environments (e.g., laptops with limited battery or low‑power CPUs) this overhead can reduce battery life and degrade user experience.

---

Thus, the arrangement provides strong *defense‑in‑depth* confidentiality, but at the cost of increased *latency and processing overhead* that may impact performance and usability.
