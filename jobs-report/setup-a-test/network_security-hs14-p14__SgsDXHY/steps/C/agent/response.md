

# Question C: Scapy Tool

## Purpose in the Lab
In a network security lab, **Scapy** is used for interactive packet manipulation, network discovery, and security testing. Its key applications include:
1. **Packet Crafting**: Creating custom network packets with specific headers and payloads to test protocol implementations or simulate traffic.
2. **Network Probing**: Sending crafted packets to gather information about network hosts, open ports, and running services.
3. **Attack Simulation**: Simulating various network attacks (e.g., ARP spoofing, SYN floods) to evaluate the effectiveness of firewalls and intrusion detection systems.
4. **Traffic Analysis**: Dissecting and inspecting captured packets to understand network protocol interactions and troubleshoot connectivity issues.

## Mechanism
Scapy operates through a Python-based mechanism that leverages raw sockets:
1. **Object-Oriented Packet Representation**: Packets are constructed as Python objects. Each packet consists of layered protocol headers (e.g., Ethernet, IP, TCP/UDP) that can be individually accessed and modified.
2. **Packet Crafting and Sending**: Users define packets by assigning values to specific fields (e.g., IP addresses, TCP flags). Scapy then uses Python's raw socket API to send these packets directly onto the network interface.
3. **Packet Dissection and Reception**: When a packet is received, Scapy automatically parses (dissects) it, reconstructing the protocol layers and fields. It returns the packet as a manipulatable Python object, allowing for immediate inspection or further modification.