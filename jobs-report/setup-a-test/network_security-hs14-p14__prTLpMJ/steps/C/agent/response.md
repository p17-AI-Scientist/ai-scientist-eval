

```markdown
# Usage of Scapy in the Lab

**Scapy** is an interactive packet manipulation program and library written in Python. In the context of a Network Security lab, it is used for:

1.  **Packet Crafting:** creating arbitrary packets with custom headers and payloads to test protocol implementations.
2.  **Security Verification:** sending packets to a target to verify that security policies (such as `iptables` rules) are functioning correctly (e.g., ensuring a dropped packet never reaches the application layer).
3.  **Network Probing:** analyzing how specific services or firewalls respond to crafted inputs.
4.  **Traffic Analysis:** sniffing network interfaces to capture and inspect raw traffic for debugging or attack analysis.

# Mechanism of Scapy

Scapy operates by manipulating packets at the network layer through the following mechanism:

1.  **Packet Construction (Abstraction):**
    Scapy provides a high-level API where network protocols are represented as classes (e.g., `Ether`, `IP`, `TCP`). The user constructs a packet by instantiating these classes and combining them into a single object (e.g., `packet = IP(dst="A.B.C.D")/TCP(dport=23)`). Scapy automatically handles the encapsulation and header generation based on the provided arguments.

2.  **Raw Sockets (Transmission):**
    To transmit packets, Scapy utilizes **raw sockets** (specifically the `AF_PACKET` family on Linux). This requires root privileges and allows the program to send bytes directly to the network interface card (NIC). This mechanism bypasses the standard host TCP/IP stack, enabling the user to inject packets with unusual flags or structures that normal applications cannot create.

3.  **Dissection (Parsing):**
    Scapy can simultaneously listen on a network interface to capture raw Ethernet frames. When a frame is received, Scapy automatically parses ("dissects") the raw bytes, identifying protocol headers and payloads, and reconstructs them into the corresponding Python objects for inspection and analysis.
```