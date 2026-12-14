# Answer C – Scapy in the lab

## Purpose of Scapy
Scapy is a powerful Python‑based packet‑crafting and sniffing library.  In the lab it is used to **generate custom network packets** (e.g., TCP SYN, ICMP echo, malformed packets) and to **capture the replies** in order to:
1. Test the firewall rules that were configured (such as confirming that a Telnet SYN packet is dropped).
2. Perform simple active attacks or probes (e.g., a SYN‑flood, port‑scan, or IPSec SA setup) without requiring external tools.
3. Verify that IPSec tunnels correctly encrypt/de‑encrypt traffic by sending payloads that can be inspected on both ends.

## Mechanism
1. **Packet construction** – Scapy provides Python classes for each protocol layer (e.g., `IP()`, `TCP()`, `ICMP()`).  By stacking these objects (`IP()/TCP()/Raw()`), the user builds a complete packet with arbitrary header fields and payload.
2. **Packet transmission** – The `send()` or `sr()` (send‑and‑receive) functions hand the raw packet to the operating system’s networking stack, which places it on the chosen interface.  Scapy can set fields such as source/destination IP, ports, flags, and even incorrect checksum values, allowing precise control over what reaches the firewall.
3. **Response handling** – Functions like `sr()` automatically listen for replies that match the sent packet’s parameters (e.g., matching TCP sequence numbers).  The returned tuple contains the sent packet and any received packet, enabling the script to decide whether the packet was **blocked**, **filtered**, or **accepted**.
4. **Analysis** – The script can inspect the reply’s flags (`SYN‑ACK`, `RST`, `ICMP unreachable`, etc.) and derive the firewall’s behavior, which is then documented as part of the lab report.

Because Scapy operates at the raw‑socket level, it bypasses the normal OS TCP/IP stack, making it ideal for crafting packets that would otherwise be rejected by the host OS.  This low‑level control is essential for the lab’s verification of security policies.
