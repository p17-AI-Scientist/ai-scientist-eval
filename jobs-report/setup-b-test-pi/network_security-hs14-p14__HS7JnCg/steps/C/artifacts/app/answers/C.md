# Question C: Scapy Tool

## Purpose in the Lab

**Scapy** is a powerful, Python-based interactive **packet manipulation program and library**. In the lab, it is used to **craft, send, and analyze custom network packets** for security testing — specifically, to **attack the firewall** from a host on the same LAN.

Students use Scapy to:
- Generate malicious or crafted packets to test firewall rules (e.g., firewall bypass attempts).
- Perform reconnaissance by manually constructing packets (e.g., TCP SYN scans, SYN-ACK spoofing).
- Exploit firewall misconfigurations through techniques such as IP address spoofing, TCP sequence prediction, or sending malformed packets to trigger crashes.

## Mechanism

Scapy operates by building network packets at multiple layers of the OSI model, then transmitting or capturing them using raw sockets. Its mechanism works as follows:

### 1. Packet Construction (Layer-by-Layer)

A packet in Scapy is built by **stacking protocol layers**. The programmer starts from the desired layer and adds higher layers using the `/` operator or keyword arguments:

```python
# Example: crafting a custom TCP SYN packet
packet = IP(src="192.168.1.100", dst="A.B.C.D") / \
         TCP(sport=12345, dport=80, flags="S", seq=1000)
```

Scapy automatically handles the construction of:
- **Layer 3 (IP):** Source/destination IP addresses, TTL, identification, etc.
- **Layer 4 (TCP/UDP):** Source/destination ports, flags, sequence numbers, checksums.
- **Data layers (HTTP, DNS, etc.):** Payload content at the application layer.

Scapy **automatically computes** most lower-level fields such as IP headers, TCP/UDP checksums, and Ethernet frame headers, which simplifies the process significantly compared to manually constructing packets from scratch.

### 2. Packet Transmission

The crafted packets are sent using raw socket operations:

```python
send(packet, verbose=0)   # Send at Layer 3
sendp(packet, verbose=0)  # Send at Layer 2 (includes Ethernet)
```

- `send()` operates at **Layer 3** (IP layer) and relies on the operating system's network stack for Layer 2 framing.
- `sendp()` operates at **Layer 2** (data link layer), giving full control over Ethernet headers.

### 3. Packet Capture and Analysis

Scapy can also **sniff and decode** incoming packets:

```python
sniff(count=10)           # Capture 10 packets
sniff(prn=lambda x: x.show())  # Print each packet's details
```

Captured packets are parsed layer by layer, and each field can be inspected or modified. This allows students to verify how their crafted packets are received and to analyze the firewall's or server's responses.

### Summary

| Step | Function | Description |
|---|---|---|
| Construct | `IP() / TCP()` / `UDP()` | Build packets layer-by-layer from the OSI model |
| Transmit | `send()` / `sendp()` | Inject crafted packets onto the network via raw sockets |
| Capture | `sniff()` / `sr()` / `sr1()` | Listen for and analyze packets on the wire |