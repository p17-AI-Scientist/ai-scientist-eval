## C – Use of **Scapy** in the lab and its underlying mechanism  

### 1. What Scapy is used for in the lab  

In the laboratory scenario the firewall sits between a LAN and a web server.  
The students employed **Scapy** to **craft and inject custom packets** in order to:

1. **Verify firewall rules** – by sending a packet that mimics a Telnet (TCP 23) request and confirming that it is dropped, or by sending a legitimate HTTP request to see that it passes.  
2. **Perform a basic port‑scan / service probe** – generate SYN packets to arbitrary ports and read the replies (SYN‑ACK, RST, or timeout) without using a full‑blown scanner.  
3. **Demonstrate a simple Denial‑of‑Service** – flood the firewall with a high rate of malformed packets to observe its behaviour.  

Thus, Scapy acts as a **low‑level packet generator and sniffer** that lets the learner test the firewall’s packet‑filtering logic with precise control over every header field.

### 2. Mechanism of Scapy  

Scapy is a Python‑based interactive library that operates on the **raw socket interface** of the operating system. Its workflow can be described in three steps:

| Step | Description | Reasoning |
|------|-------------|-----------|
| **Packet construction** | The user creates a packet by stacking protocol layers, e.g. `IP(dst="A.B.C.D")/TCP(dport=23, flags="S")`. Each layer is an object that knows how to encode its fields into a byte string. | Because each protocol is represented as a Python class, the student can set *any* header field (flags, sequence numbers, TTL, etc.) – something not possible with ordinary utilities like `telnet` or `nc`. |
| **Transmission** | The built packet is handed to the OS via a **raw socket** (`sr()`, `send()`, `sr1()`, …). The kernel places the exact byte sequence on the wire, bypassing the normal TCP/UDP stack. | Raw sockets allow **user‑space** programs to bypass the kernel’s automatic checksum and connection handling, giving the attacker full control over the packet’s content. |
| **Reception & analysis** | Scapy listens for replies on the same raw socket (or a separate sniffing socket) and automatically **dissects** the received bytes back into protocol layers. The returned object can be inspected (`pkt[TCP].flags`). | Automatic parsing turns raw bytes into a readable structure, enabling the student to programmatically decide whether the firewall responded with SYN‑ACK, RST, ICMP unreachable, or nothing at all. |

Because all of this is done within a **single Python script or interactive shell**, the lab can demonstrate:

- **Exact matching** of firewall rule criteria (source/destination IP, port, flags).  
- **Timing measurements** (e.g., RTT) to see if a packet was silently dropped.  
- **Iterative testing** (loop over ports, vary TTL) with minimal code.  

Consequently, Scapy provides the *flexible, programmable* packet‑crafting capability required to **prove** that the iptables rule from Question A works and to explore the behaviour of the firewall under atypical traffic.
