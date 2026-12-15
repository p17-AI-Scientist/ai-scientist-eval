# Question C – Scapy tool (1 point)

**What is the Scapy tool used for, in the lab?**

Scapy is an interactive Python‑based packet manipulation framework.  In the lab it is employed to **craft, inject, and analyze custom network packets** so that the student can:

1. Generate traffic that exercises specific firewall rules (e.g., SYN packets to forbidden ports, malformed packets, or IP‑spoofed probes).
2. Perform lightweight scans and reconnaissance without relying on external tools such as nmap.
3. Verify the behavior of the IPSec tunnel and the web‑application protection by sending packets that match or deliberately violate the security policies.
4. Capture the replies (or lack thereof) to demonstrate that the firewall or IPSec connection reacts as expected.

---

**Brief explanation of its mechanism**

Scapy works by representing each protocol layer as a Python class (e.g., `IP()`, `TCP()`, `ICMP()`).  A packet is built by *stacking* these objects:

```python
packet = IP(dst="A.B.C.D")/TCP(dport=80, flags="S")
```

When the user calls `send()`, `sr()`, or `sr1()` the framework:

1. **Serialises** the layered object into a raw byte string.
2. **Injects** the bytes onto the selected network interface using a raw socket (requires root privileges).
3. Optionally **listens** for responses on the same interface, matching them to the sent packet by fields such as IP identifiers, TCP sequence numbers, or timing.
4. Returns the received packets as the same layered objects, allowing the script to inspect fields, compute statistics, or display them in a human‑readable form.

Because Scapy is pure Python, the user can program loops, conditionals, and custom logic to automate traffic generation, making it ideal for the lab’s hands‑on exploration of firewall rules, packet filtering, and IPSec behavior.

---

*The answer therefore explains the role of Scapy in the lab (traffic generation and analysis) and outlines the underlying mechanism (layered packet construction, raw‑socket injection, and response handling).*