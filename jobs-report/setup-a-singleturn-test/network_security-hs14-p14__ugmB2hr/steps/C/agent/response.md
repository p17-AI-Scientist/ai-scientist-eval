

# Question C: Scapy Tool

**Usage in the lab:**
Scapy is a Python-based interactive program used for crafting, sending, and analyzing custom network packets. In the context of this lab, it is used to bypass the Linux firewall and test its security rules. By manually constructing specific packet headers, an attacker can craft packets with unusual flag combinations, specific TTL values, or malformed fields. This allows the student to probe the firewall's stateful inspection logic and bypass its filtering mechanisms to reach the web server.

**Mechanism:**
Scapy operates by representing each layer of the network protocol stack (e.g., Ethernet, IP, TCP, UDP) as a Python class. Users construct packets in a hierarchical manner using these objects (e.g., `IP() / TCP()`). The tool automatically handles low-level networking details that are normally managed by the OS kernel, such as calculating and setting correct layer checksums (e.g., IP header checksum, TCP/UDP checksums) and handling IP fragmentation. Once the packet is fully assembled in memory, it is transmitted directly to the network interface via raw sockets (typically `AF_PACKET` on Linux). This bypasses the standard application-layer protocols of the OS network stack, allowing the raw binary packet to be sent directly onto the network wire. For analysis, Scapy also has the inverse mechanism: it captures raw packets from the network interface and dissects them into their constituent protocol layers for inspection.