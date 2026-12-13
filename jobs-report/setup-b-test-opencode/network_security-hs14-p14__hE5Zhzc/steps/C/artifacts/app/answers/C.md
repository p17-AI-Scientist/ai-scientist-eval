# Question C: Scapy Tool (1 point)

**Purpose in the lab**

In the lab Scapy is used as a **packet‑generation and manipulation framework** that allows the student to craft custom network packets (e.g., TCP SYNs, ICMP echo requests, or raw IP packets) and send them directly from a host on the LAN to the firewall or the web server.  By constructing packets with arbitrary header fields the student can test the firewall rules, simulate attacks, or verify that the IPSec tunnels behave as expected.

**Mechanism**

1. **Python‑based DSL** – Scapy provides a Python API where each protocol layer is represented by a class (`IP()`, `TCP()`, `UDP()`, `ICMP()`, …).  Instances are stacked using the `/` operator, which creates a layered packet object.
   ```python
   pkt = IP(dst="A.B.C.D")/TCP(dport=23, flags="S")
   ```
2. **Dynamic field handling** – Missing fields are automatically calculated (e.g., checksums, length) when the packet is sent, ensuring that crafted packets are syntactically valid without manual computation.
3. **Sending & receiving** – The `send()` or `sr()` functions place the packet on a raw socket.  `sr()` also captures the first reply, allowing the script to infer the firewall’s response (e.g., no reply → filtered, SYN‑ACK → open).
4. **Forcing edge cases** – Because the user controls every header field, Scapy can generate malformed or unusual packets (e.g., custom TCP flags, fragmented IP fragments) that normal tools cannot produce, which is crucial for testing the robustness of the firewall configuration.

**Why it is appropriate for the lab**
- The lab requires *active* verification of firewall behavior (e.g., confirming that port 23 is blocked).  Scapy’s ability to send a single crafted packet and immediately observe the response makes it ideal for such point‑to‑point tests.
- It runs entirely in user space, needs only Python, and does not depend on external binaries, matching the lightweight environment typical of a teaching lab.

---

### Summary
Scapy is a Python library for constructing, sending, and sniffing arbitrary network packets.  In the lab it is employed to craft specific packets (such as a TCP SYN to port 23) and observe the firewall’s reaction, thereby allowing students to validate rule enforcement and perform controlled attacks.
