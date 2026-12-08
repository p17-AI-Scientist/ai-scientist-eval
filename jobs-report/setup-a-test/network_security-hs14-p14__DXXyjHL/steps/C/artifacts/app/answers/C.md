# C. Scapy

**What Scapy is used for in the lab.**  
Scapy is a Python-based packet manipulation library. In the lab it is used to craft, send, receive, sniff, and dissect network packets interactively or from scripts. This makes it useful for demonstrating and implementing network-security techniques such as custom port scans, ARP spoofing, packet sniffing, TCP/IP header manipulation, and protocol fuzzing.

**Mechanism.**  
Scapy represents a packet as a stack of layered Python objects, e.g. `Ether()/IP()/TCP()`. Each layer has fields with defaults; the user sets or overrides fields and Scapy computes checksums and lengths as needed. When sending, Scapy serializes the layered object into raw bytes and writes them through a raw socket (or a platform-specific packet-injection mechanism). When receiving or sniffing, it captures frames from the interface, parses the raw bytes back into the corresponding layered packet objects, and exposes each protocol field for inspection. Because it works at the raw-packet level rather than through the kernel’s normal TCP/IP socket API, it can generate arbitrary and malformed packets and observe replies directly.
