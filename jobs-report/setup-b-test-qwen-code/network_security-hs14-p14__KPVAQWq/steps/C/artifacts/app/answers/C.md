# Question C: Scapy Tool

## What is Scapy used for?

**Scapy** is a Python-based interactive **packet manipulation program** used for packet crafting, sending, sniffing, and analysis. In the context of the lab (which covers Linux firewall configuration with iptables, host scanning, IPSec, and web application security), Scapy is primarily used for:

1. **Packet crafting and injection** — manually constructing custom packets with arbitrary headers at layers 2 through 4 (and beyond), then sending them onto the network. This allows students to create packets that no standard tool produces, such as malformed TCP segments or packets with custom IP options.

2. **Network security testing** — crafting attack traffic to test the effectiveness of firewall rules. For example, students can generate IP spoofing attacks, fragmented packets, or malformed packets and verify whether the iptables firewall correctly filters or allows them. This directly relates to the lab scenario where students must configure firewall rules to block malicious traffic from LAN clients.

3. **Protocol analysis and troubleshooting** — dissecting captured packets to understand the structure of network traffic, including IPSec encapsulation, TCP handshake sequences, and application-layer payloads.

4. **Demonstrating attacks** — generating the actual attack traffic described in the lab, such as TCP connection attempts to restricted ports or malformed packets designed to bypass firewall rules.

## Mechanism

Scapy's mechanism revolves around **packet-level manipulation** and **raw socket I/O**:

1. **Packet construction** — Scapy represents network protocols as layered objects in Python. A packet is built by stacking protocol layers:

   ```python
   pkt = IP(src="10.0.0.1", dst="192.168.1.1") / TCP(sport=1234, dport=80, flags="S")
   ```

   Each layer (IP, TCP, UDP, Ethernet, etc.) is a class whose attributes correspond to the fields of that protocol's header. Scapy automatically calculates and fills in computed fields such as checksums, lengths, and identifiers.

2. **Packet sending** — Scapy transmits packets using raw sockets (typically at Layer 2 or Layer 3):
   - `send()` — sends packets at Layer 3 (IP) without waiting for a response. Fast but fire-and-forget.
   - `sr()` / `sr1()` — sends packets at Layer 3 and waits for responses, returning a tuple of (answered, unanswered) packets. This is the core mechanism for interactive probing.
   - `sendp()` / `srp()` — sends and receives at Layer 2 (data link), useful for ARP, Ethernet-level operations, or when the destination is on the same subnet.

3. **Packet receiving and sniffing** — Scapy can capture live traffic from the network using `sniff()`, which reads raw packets from a raw socket filter (based on BPF — Berkeley Packet Filter syntax). Captured packets are parsed and represented as Scapy protocol objects, allowing field-level access and manipulation.

4. **Packet dissection** — When a packet is received (either via sniffing or as a response in `sr()`), Scapy automatically parses the raw bytes into layered protocol objects. Each layer's fields become accessible as Python attributes, e.g., `pkt[TCP].dport` retrieves the destination port.

5. **Auto-calculated fields** — Scapy automatically computes checksums (TCP/UDP/IP), IP identification, TCP sequence numbers, and other fields that are derived from the packet contents. This ensures that crafted packets are well-formed and would be accepted by real network stacks.

## Connection to the Lab

In the lab, Scapy complements nmap and iptables:
- **nmap** is a high-level scanning tool that automates host and port discovery using well-defined scan techniques.
- **Scapy** gives students low-level control to craft arbitrary packets, enabling them to **understand and demonstrate** the underlying protocols that nmap uses internally.
- Students use Scapy to craft attack packets and verify whether the iptables firewall rules they configured correctly filter the intended traffic — bridging the gap between theory (protocol specifications) and practice (real packet behavior against a real firewall).
