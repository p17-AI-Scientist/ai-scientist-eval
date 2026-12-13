

### Answer to Question C: Scapy Tool

#### 1. Usage in the Lab
In the context of this lab, **Scapy** is used for **custom packet crafting and analysis** to test the robustness of the firewall configuration. While standard tools like `nmap` or `ping` use predefined packet structures, Scapy allows the user to manually define every bit of every protocol header. 

Specifically, in the lab scenario where students "attack the firewall from a host on the same LAN," Scapy is used to:
*   **Craft malicious or malformed packets** (e.g., packets with invalid TCP flags, fragmented packets, or spoofed source IPs) to attempt to bypass the `iptables` rules established in the previous step.
*   **Verify filtering rules** by sending specific packets to blocked ports and observing whether the firewall drops them silently or responds.
*   **Diagnose protocol anomalies** that might affect the firewall's stateful inspection capabilities.

#### 2. Mechanism
Scapy functions as a Python-based library that treats network packets as hierarchical objects. Its mechanism operates as follows:

*   **Hierarchical Construction:** Users define packets by layering protocol objects in Python. For example, a user defines a TCP packet destined for a specific IP by writing code like `pkt = IP(dst="target_ip") / TCP(dport=23)`. This creates an object graph representing the IP header, TCP header, and optional payload.
*   **Serialization and Raw Transmission:** When the user sends the packet (using the `send()` function), Scapy automatically calculates the necessary checksums (such as the IP header checksum or TCP checksum) and serializes the object hierarchy into a raw byte stream. This stream is then transmitted directly through the network interface using **raw sockets**, bypassing the standard OS socket stack that typically normalizes packet structures.
*   **Parsing and Inspection:** Conversely, when capturing packets (using `sniff()`), Scapy listens for raw bytes on the network interface, parses the bytes back into the hierarchical protocol objects, and makes the header fields accessible to the user for examination or modification.

This mechanism provides granular control over network traffic, enabling security professionals to perform low-level protocol fuzzing and firewall testing that is impossible with standard command-line tools.