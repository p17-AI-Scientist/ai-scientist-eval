# Question C – Scapy Tool (1 point)

**What is Scapy used for in the lab?**

Scapy is a Python‑based interactive packet‑crafting and sniffing library.  In the laboratory it is employed to:

1. **Create custom network packets** (e.g., TCP SYN, UDP, ICMP) with arbitrary header fields.
2. **Inject those packets** into the LAN‑to‑firewall interface to test how the firewall rules react (e.g., probing port 23, generating malformed packets, or simulating an attack).
3. **Capture and analyse the replies** in order to verify whether the firewall drops, rejects, or forwards the traffic.

**Mechanism**

- Scapy represents each protocol layer as a Python class (e.g., `IP()`, `TCP()`).  Instances are stacked using the `/` operator to build a full packet: `packet = IP(dst="A.B.C.D")/TCP(dport=23, flags="S")`.
- The packet object can be displayed, altered, or duplicated before being sent.
- Transmission is performed by functions such as `send()`, `sr()` (send‑and‑receive) or `sr1()` (send‑and‑receive a single reply).  These functions invoke raw sockets, bypassing the operating system’s normal TCP/IP stack, which allows precise control over fields like sequence numbers, TTL, or flags.
- While the packet is in flight, Scapy can also sniff on the same interface (`sniff()`) to capture inbound frames, matching them by criteria (e.g., source IP, port, or TCP flags).
- The result of `sr()` returns a pair of lists – *answered* and *unanswered* packets – enabling the lab script to decide whether the firewall allowed the packet (answered) or filtered it (no answer).

**Why it matters**
Because the lab’s objective is to evaluate the firewall’s behaviour, Scapy provides the low‑level flexibility required to generate traffic that normal tools (e.g., `ping` or a web browser) cannot produce, thereby exposing mis‑configurations or rule gaps.
