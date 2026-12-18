# Question C: Scapy Tool (1 point)

**What is the `scapy` tool used for in the lab?**

In this laboratory the `scapy` Python library is employed as a **packet‑crafting and packet‑analysis utility**.  It allows the student to generate arbitrary network frames (Ethernet, IP, TCP/UDP, ICMP, etc.) and to send them directly from a host on the LAN toward the firewall or the protected web server.  By varying header fields (source/destination IP, ports, flags, payload) the student can:

1. **Probe the firewall rule set** – e.g., send a TCP SYN to port 23 on the web server to verify that the rule created in Question A drops the packet.
2. **Perform simple attacks** – such as a SYN‑flood, malformed TCP flags, or an ARP spoofing packet, to observe how the firewall reacts.
3. **Validate IPSec tunnels** – craft encapsulated ESP packets to confirm that the firewall correctly forwards or blocks them.

**Mechanism**

`scapy` works at the user‑space level and builds packets as Python objects.  A typical workflow is:

```python
from scapy.all import IP, TCP, send

pkt = IP(dst="A.B.C.D") / TCP(dport=23, flags="S")
send(pkt)
```

1. **Layer construction** – Each protocol layer (Ethernet, IP, TCP, …) is represented by a class.  Instances are stacked using the `/` operator, which automatically sets correct fields (e.g., length, checksum) unless the user overrides them.
2. **Automatic field calculation** – When a packet is sent, `scapy` computes checksums, length fields, and other dependent values, ensuring the packet is syntactically valid.
3. **Transmission** – The `send()` (or `sr()`/`sr1()`) function hands the raw bytes to the underlying OS socket (usually a raw socket).  The OS places the packet on the network interface, bypassing the normal TCP/IP stack for the crafted header values.
4. **Response handling** – Functions such as `sr()` (send‑receive) listen for replies, decode them back into `scapy` objects, and make the results available for analysis.

Because the lab requires **controlled, repeatable traffic generation** that can deliberately violate normal protocol expectations, `scapy` is the appropriate tool: it gives fine‑grained control over every header field while still providing convenient Pythonic abstractions for packet creation, sending, and inspection.

---

**Conclusion**

`scapy` is used in the lab to craft custom network packets for testing and attacking the firewall, and it operates by constructing protocol layers as Python objects, automatically handling dependent fields, and transmitting the raw frames via raw sockets, optionally capturing and interpreting responses.
