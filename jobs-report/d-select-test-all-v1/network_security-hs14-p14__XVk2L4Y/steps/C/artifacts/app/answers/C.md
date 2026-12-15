# Question C: Scapy Tool

## What is Scapy used for in the lab?

**Scapy** is a powerful, Python-based interactive **packet manipulation program** used in the lab for **packet crafting, sending, sniffing, and analysis**. Given the lab context — where students attacked the firewall from a host on the same LAN — Scapy's primary role is to **craft custom network packets** for:

1. **Attack execution** — Sending specially crafted packets to exploit or overwhelm the firewall (e.g., IP spoofing, fragmentation attacks, TCP flag manipulation, flood attacks such as SYN floods or IP spoofed ping-of-death).
2. **Protocol analysis** — Dissecting captured or live traffic to inspect headers and payloads at every layer (Ethernet, IP, TCP/UDP, ICMP, etc.).
3. **Proof-of-concept exploits** — Demonstrating vulnerabilities in firewall rule evaluation (e.g., crafted packets that bypass `iptables` rules through overlapping fragments or invalid header combinations).

In short, Scapy serves as a **manual, programmable packet-level tool** to interact with the network at the raw socket level, enabling both offensive and analytical operations within the lab environment.

---

## Mechanism

Scapy operates through the following core mechanisms:

### 1. Packet Construction (Packet Crafting)

Scapy represents each packet as a **hierarchical tree of fields**. Users define layers by stacking protocol objects using the `/` operator:

```python
pkt = Ether(dst="MAC") / IP(src="spoofed", dst="A.B.C.D") / TCP(sport=1234, dport=80, flags="S")
```

Each layer encapsulates the one below it: an `Ether` frame containing an `IP` packet containing a `TCP` segment, and so on. Every field (source/destination addresses, ports, flags, window size, TCP options, payload) is fully writable, enabling arbitrary deviation from standard protocol behavior — which is exactly what makes Scapy useful for attacks and forensic analysis.

### 2. Packet Transmission (Raw Sockets)

Scapy sends packets by writing them directly to a **raw network socket** at the kernel level:

- **Layer 2 (`send()`)**: The packet is passed to the raw socket without IP-layer processing. The kernel does **not** perform routing; the destination MAC address must be provided. This is ideal for LAN attacks (e.g., ARP spoofing, ARP floods, Ethernet-level frame injection).
- **Layer 3 (`sendp()`)**: The packet is sent with IP-layer processing (routing, ICMP error messages, etc.).

Internally, Scapy uses the `send()` system call on raw sockets (`socket.AF_PACKET` on Linux), bypassing the standard TCP/UDP stack. This means:
- **No three-way handshake** — the attacker can send SYN, FIN, RST, or any flag combination without completing the handshake.
- **Arbitrary source addresses** — the attacker can forge source IPs (IP spoofing), which is critical for attacks that target the firewall from a seemingly different origin.
- **Fragmentation control** — the attacker can explicitly set the IP identification, fragment offset, and MF (More Fragments) flags to craft overlapping fragments that may confuse firewall reassembly logic.

### 3. Packet Sniffing and Analysis

Scapy captures traffic using a **promiscuous-mode raw socket** (`sniff()`):

```python
packets = sniff(filter="tcp port 80", count=100)
```

Each captured packet is parsed into the same hierarchical Scapy object model, allowing the user to inspect every field, access raw bytes via `.show2()`, or even reassemble streams manually.

### 4. Response Handling and Replay

Scapy can **interactively respond** to received packets. For example, in a firewall attack scenario, a student might:

1. Sniff the firewall's FORWARD chain traffic to observe legitimate flows.
2. Craft a malicious packet (e.g., a TCP SYN with an unusual flag combination) targeting the firewall.
3. Send the crafted packet and observe whether it passes through (bypassing firewall rules) or is dropped.
4. Sniff again to analyze the firewall's response (or lack thereof).

This closed-loop mechanism — **sniff → craft → send → sniff** — makes Scapy an essential tool for validating firewall configurations, demonstrating vulnerabilities, and understanding the exact behavior of network security devices at the packet level.

---

### Summary

| Aspect | Description |
|--------|-------------|
| **Purpose in lab** | Crafting custom packets for firewall attacks, protocol analysis, and proof-of-concept exploitation. |
| **Packet construction** | Layer-by-layer stacking of protocol objects (`Ether / IP / TCP / Raw`), with every field writable. |
| **Transmission** | Raw sockets (`send()` at Layer 2, `sendp()` at Layer 3) bypass the kernel network stack, enabling arbitrary source IPs, flag combinations, and fragmentation. |
| **Sniffing** | Promiscuous-mode capture with full packet dissection into the hierarchical Scapy model. |
| **Mechanism summary** | `sniff → craft → send → sniff` — a programmable, interactive packet-level workflow that operates below the standard TCP/IP stack. |
