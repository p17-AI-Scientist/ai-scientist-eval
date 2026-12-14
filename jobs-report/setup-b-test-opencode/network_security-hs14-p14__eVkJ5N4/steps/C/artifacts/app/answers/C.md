# Question C: Scapy Tool — Purpose and Mechanism

## What Scapy is used for (in the lab)

**Scapy** is a powerful, interactive Python-based packet manipulation program and library. In the Network Security lab, it is used for the following purposes:

### 1. Crafting, Sending, and Analyzing Network Packets
Scapy allows students to **build packets from the bottom up** — layer by layer — from the link layer (Ethernet, 802.3) through the network layer (IP, ARP), transport layer (TCP, UDP), up to the application layer. This gives precise control over every field in every protocol header, enabling the construction of packets with arbitrary or malformed content.

### 2. Network Attacks (as demonstrated in the lab)
In the lab context, Scapy is used to **generate attack traffic** from a host on the LAN against the firewall or other network devices. Common examples include:

- **TCP SYN flooding / DoS attacks**: Sending a large volume of SYN packets with spoofed source IP addresses to exhaust the firewall's connection tracking table or server resources.
- **ARP spoofing/poisoning**: Crafting malicious ARP reply packets to redirect traffic through the attacker's host (a man-in-the-middle attack).
- **IP spoofing**: Crafting packets with forged source IP addresses to bypass IP-based access controls or to hide the attacker's identity.
- **ICMP-based attacks**: Sending crafted ICMP flood, ping of death, or redirect packets to disrupt or misconfigure network devices.
- **Scanning and reconnaissance**: Probing the firewall or other hosts to discover open ports, filtering rules, or service versions.

### 3. Protocol Analysis and Testing
Scapy can dissect and analyze received packets, making it useful for debugging network configurations, verifying firewall rules, and testing IPSec configurations by inspecting encrypted or tunneled traffic.

---

## Scapy's Mechanism

Scapy operates by leveraging **Python** as both its scripting language and its core engine. Its mechanism can be broken down into three fundamental phases:

### Phase 1: Packet Construction (Building)
Scapy provides Python classes that correspond to each protocol layer. Users construct a packet by **stacking layers** using the `/` operator:

```python
pkt = IP(dst="A.B.C.D") / TCP(dport=23, flags="S") / "Telnet payload"
```

Here:
- `IP(...)` creates an IP layer with a specified destination.
- `TCP(...)` creates a TCP layer stacked on top of the IP layer, with a specific destination port and TCP flags.
- Each layer automatically fills in default values for unset fields (e.g., source IP, TTL) and **recalculates checksums**.

Students can override any field, including rarely-used or reserved ones, enabling the creation of malformed or unusual packets for testing or attacking purposes.

### Phase 2: Packet Transmission (Sending)
Scapy transmits packets directly from Python using two primary functions:

| Function | Description |
|---|---|
| `send()` | Sends packets at the **network layer** (Layer 3). Uses raw sockets. Does not wait for responses. Suitable for stateless protocols (UDP, ICMP, fire-and-forget TCP). |
| `sendp()` | Sends packets at the **data link layer** (Layer 2). Requires specifying a network interface. Useful for ARP, Ethernet frames, or any link-layer operations. |
| `sr()` / `srp()` | Sends packets and **waits for responses**, returning a tuple of (answered, unanswered) packets. Used for interactive probing, scanning, and challenge-response interactions. |

Under the hood, Scapy uses **raw sockets** (Linux `SOCK_RAW`) to send and receive arbitrary packet data directly, bypassing the standard protocol stack's normal encapsulation and processing. This gives it the ability to forge any packet structure.

### Phase 3: Packet Reception and Dissection (Sniffing & Analysis)
Scapy can **sniff** incoming traffic and automatically **dissect** (parse) each captured packet into its constituent layers:

- `sniff(count=N)` captures N packets from the network interface and returns them as Scapy packet objects.
- Each packet object can be inspected layer by layer (e.g., `pkt[IP].dst`, `pkt[TCP].flags`).
- Scapy automatically identifies protocols and extracts field values, making it easy to analyze captured traffic, verify firewall behavior, or inspect IPSec encapsulation.

### Summary of Mechanism

```
Python Script
    │
    ├── Build:  Layer classes (IP / TCP / UDP / ... ) stacked with /
    │           → Full packet in memory with computed checksums
    │
    ├── Send:   Raw sockets (send/sr) or link-layer sockets (sendp/srp)
    │           → Packets injected directly into the network stack
    │
    └── Sniff:  Packet capture engine (sniff) with automatic dissection
                 → Received packets parsed layer-by-layer for analysis
```

In the lab, students exploit this mechanism to **craft, send, and analyze** custom packets — enabling them to perform network reconnaissance, test firewall rules, and simulate attacks such as TCP SYN floods, ARP poisoning, or IP spoofing.
