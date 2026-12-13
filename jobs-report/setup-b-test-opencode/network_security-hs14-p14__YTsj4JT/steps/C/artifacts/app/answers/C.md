# Question C: Scapy Tool

## What Scapy is Used For in the Lab

In the context of this lab, **Scapy** was used to **craft and send custom network packets** to attack the firewall from a host on the same LAN. While tools like nmap perform passive or standard active scanning, Scapy goes further by allowing students to **manipulate packets at the bit level** — crafting packets with arbitrary header fields, payloads, and protocol combinations that would not be possible with conventional tools.

Typical lab tasks involving Scapy include:

- **Firewall attacks:** Crafting malformed or specially crafted packets (e.g., fragmented IP packets, packets with unusual flag combinations, oversized payloads) to test whether the firewall's iptables rules are bypassed.
- **ARP spoofing/poisoning:** Sending forged ARP replies to perform a Man-in-the-Middle attack on the LAN, redirecting traffic through the attacker's host.
- **Packet sniffing and analysis:** Capturing live traffic and inspecting individual packets to understand protocol behavior and diagnose network issues.
- **Generating specific attack traffic:** For example, crafting raw SYN or ICMP packets at controlled rates to test firewall rate-limiting or logging mechanisms.

## Mechanism of Scapy

Scapy operates through the following core mechanisms:

1. **Layer-by-layer packet construction:** Scapy represents each network protocol layer as a Python object. Users build packets by stacking layers — for example:

   ```python
   pkt = IP(src="192.168.1.100", dst="A.B.C.D") / TCP(dport=22, flags="S")
   ```

   This creates an IP packet with custom source and destination addresses, encapsulating a TCP segment with the SYN flag set. Users can modify individual fields (headers, options, payload) freely.

2. **Raw socket communication:** Scapy uses Linux **raw sockets** (AF_PACKET on Linux) to send and receive packets at the link layer (Layer 2). This bypasses the operating system's TCP/IP stack, giving the user complete control over every byte in the packet — including the ability to craft packets with invalid checksums, unusual flag combinations, or fragmented payloads.

3. **Send and receive cycle:**
   - **Sending:** The `sr()`, `sr1()`, or `send()` functions transmit crafted packets. `sr1()` sends a packet and waits for exactly one response, returning the answer.
   - **Receiving:** Scapy captures raw frames from the network interface, automatically dissects them into protocol layers, and matches responses to sent packets by examining sequence numbers, identifiers, and other distinguishing fields.

4. **Packet dissection and analysis:** Incoming packets are automatically parsed layer by layer. Each field is accessible as a Python attribute, enabling programmatic inspection and manipulation of protocol headers and payload data.

5. **Interactive and scriptable:** Scapy can be used interactively from a Python shell for ad-hoc packet crafting and experimentation, or embedded in Python scripts for automated, reproducible tests — making it ideal for both learning and security assessment.

## Why Scapy in a Lab Context

Unlike nmap, which uses predefined scan techniques, Scapy provides **unrestricted packet-level control**. This makes it uniquely suited for studying and demonstrating:

- How low-level packet features (fragmentation, TCP flags, TTL, options) interact with firewall rules.
- The mechanics of attacks such as ARP spoofing, SYN floods, or IP fragmentation-based evasion.
- How protocol compliance (or lack thereof) affects filtering decisions.

In essence, Scapy turns the network interface card into a programmable packet generator and analyzer, giving students deep insight into how network protocols work — and how they can be exploited.
