# Question C: Scapy — Purpose and Mechanism

## What is Scapy Used For in the Lab?

**Scapy** is an interactive, Python-based packet manipulation program that allows users to **forge, decode, send, and capture network packets**. In the context of this lab — where students configure a firewall, scan hosts, attack the firewall, set up IPSec, and secure a web application — Scapy is primarily used for **crafting and sending custom packets** to interact with or attack the firewall and other network services.

Specifically, in the lab, Scapy is likely used for:

1. **Attacking the firewall from a host on the same LAN** — crafting malicious or anomalous packets (e.g., fragmented packets, malformed TCP flags, oversized IP headers) to exploit weaknesses in the firewall's packet-filtering rules.
2. **Manual packet crafting** — sending custom-crafted packets (e.g., raw IP packets with specific flags) that cannot be easily generated with standard tools like `ping` or `curl`.
3. **Network reconnaissance and analysis** — sniffing and inspecting packets traversing the network, including examining IPSec-encrypted traffic or debugging connection setups.
4. **Testing firewall rules** — verifying whether specific iptables rules are working as intended by sending targeted packets and observing whether they are accepted or dropped.

## Mechanism of Scapy

Scapy operates through a **Python programming interface** that provides a high-level abstraction over raw socket programming. Its mechanism can be described at three levels:

### 1. Packet Construction (Layer-by-Layer)

Scapy allows users to build packets by stacking **layers** from the OSI model, one on top of another. Each layer in Scapy corresponds to a protocol class (e.g., `IP`, `TCP`, `UDP`, `ICMP`, `Ether`).

**Example:**
```python
from scapy.all import IP, TCP, Raw
packet = IP(dst="A.B.C.D") / TCP(dport=80, flags="S") / Raw(load="GET / HTTP/1.1\r\n\r\n")
```
Here, the `IP()` layer is stacked with the `TCP()` layer, which is stacked with the `Raw()` payload layer using the `/` (layer concatenation) operator. Scapy automatically:
- Calculates **header lengths**
- Computes and fills in **checksums** (IP, TCP, UDP, etc.)
- Assigns default values to unspecified fields (e.g., random source IP, sequential sequence numbers)

### 2. Packet Transmission

Once a packet is constructed, it can be sent using:

- **`send(packet)`** — sends the packet at the **network layer** (Layer 3). The operating system handles the Ethernet framing. This works for protocols like TCP, UDP, and ICMP.
- **`sendp(packet)`** — sends the packet at the **data link layer** (Layer 2). The user provides the full frame including Ethernet headers. This is necessary for raw Ethernet frames (e.g., ARP, VLAN-tagged packets).
- **`sr()` / `sr1()` / `srp()`** — sends packets and **waits for responses**, returning a tuple of (answered, unanswered) packets. This is the primary mechanism for scanning and probing.

### 3. Packet Sniffing / Capture

Scapy can capture and display packets using:

- **`sniff(count=N, filter="BPF expression")`** — captures `N` packets matching the **Berkeley Packet Filter (BPF)** expression (e.g., `tcp port 22`, `ip host A.B.C.D`) and returns a list of packet objects.
- **`sniff(prn=callback)`** — applies a callback function to each captured packet for real-time processing.

Sniffing requires **root privileges** (or appropriate `CAP_NET_RAW` capabilities) because it opens **raw sockets** at the packet level.

### Key Technical Underpinnings

| Aspect | Detail |
|---|---|
| **Raw sockets** | Scapy uses raw sockets (`socket.SOCK_RAW`) to construct and send packets at the lowest network levels, bypassing the normal TCP/IP stack processing. |
| **BPF filters** | For sniffing, Scapy leverages the kernel's built-in Berkeley Packet Filter, allowing efficient filtering directly at the OS level before packets reach the user space. |
| **Packet dissecting** | Scapy can automatically parse and dissect raw bytes into protocol layers, making captured packets easily inspectable. |
| **Python integration** | Being Python-native, Scapy scripts can be fully programmatic — enabling loops, conditionals, and complex logic for automated testing and attack simulation. |

## Summary

In the lab, Scapy serves as the students' primary tool for **directly manipulating network packets at a granular level**. Its mechanism — constructing layered protocol objects, sending them via raw sockets, and capturing responses — allows students to go beyond standard tools and craft precisely controlled packets to test, probe, and attack network services and the firewall.
