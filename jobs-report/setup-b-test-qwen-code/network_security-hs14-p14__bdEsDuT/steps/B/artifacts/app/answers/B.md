# Question B: nmap (2 points)

**What is `nmap` used for?**

`nmap` (Network Mapper) is a widely‑used security‑assessment utility that performs **network discovery** and **port/service enumeration**.  Its primary purposes are:

1. **Host discovery** – determining which IP addresses in a given range are alive (e.g., via ICMP echo, TCP SYN, ARP requests).
2. **Port scanning** – probing each host to find which TCP/UDP ports are listening, closed, or filtered.
3. **Service/version detection** – interrogating open ports to identify the application protocol and version (e.g., `-sV`).
4. **OS fingerprinting** – inferring the remote host’s operating system and hardware characteristics (`-O`).
5. **Scripting engine** – running NSE scripts to enumerate vulnerabilities, configurations, or perform brute‑force attacks.

In the context of a firewall lab, `nmap` is typically used by the student (or an attacker) to verify that the firewall rules are correctly permitting or denying traffic, and to discover which services the protected web server is exposing.

---

**Meaning of the three scan states**

When `nmap` reports the state of a port, it categorises the result into one of several well‑defined states. The three states asked for are **open**, **filtered**, and **unfiltered**:

| State      | Definition | How `nmap` reaches this conclusion |
|------------|------------|-------------------------------------|
| **open**   | The target host is actively accepting **TCP** connections (or UDP packets) on the probed port. A successful handshake (e.g., SYN/ACK for TCP) was received, indicating that a service is listening. | For a TCP SYN scan (`-sS`), `nmap` sends a SYN packet; receiving a SYN‑ACK (or a full ACK in a connect scan) tells `nmap` the port is open. For a UDP scan, a response such as a UDP reply or an ICMP "port unreachable" *absence* can lead to an *open|filtered* classification, but a clear positive response is reported as *open*. |
| **filtered** | `nmap` cannot determine whether the port is open or closed because packet filtering (typically a firewall or packet‑filtering device) is preventing its probes from reaching the target or preventing responses from returning. | The probe elicits **no reply** at all, or an ICMP type 3 code 13 ("Communication administratively prohibited") is received. Since the lack of response could be due to either a drop or a block, `nmap` labels the state *filtered*. |
| **unfiltered** | The port is **reachable** – the probe got through the firewall – but `nmap` received a response that does **not** indicate the port is open nor closed. This state is only reported for certain scan types (e.g., TCP ACK, TCP Window, or UDP scans) where the response tells the scanner that the packet was not filtered, yet the response does not map to an *open* or *closed* condition. | For a TCP ACK scan (`-sA`), the target replies with **RST** regardless of the port’s actual state (unless it is filtered). Receiving an RST means the packet was not filtered, so the state is *unfiltered*. In a UDP scan, receiving an ICMP port‑unreachable tells `nmap` the port is **closed**; receiving *no* ICMP message indicates the port is *open|filtered*. If an ICMP message other than "port unreachable" arrives, the port may be classified as *unfiltered*. |

### Rationale for the definitions
- **Open** is an affirmative statement: the service is reachable and will respond to normal traffic.
- **Filtered** reflects uncertainty caused by a firewall; the lack of any observable response means `nmap` cannot safely infer openness or closedness.
- **Unfiltered** conveys that the packet traversed any filtering device, but the reply pattern does not convey the typical *open*/*closed* semantics. It is therefore a neutral indication that the port is reachable but the exact listening state is unknown.

---

## Conclusion
`nmap` is a comprehensive reconnaissance tool for mapping networks, scanning ports, and fingerprinting services/OSes.  Its port‑state taxonomy—*open*, *filtered*, and *unfiltered*—encapsulates the relationship between the scanned host, the probe packet, and any intervening filtering mechanisms, providing the examiner with precise information about what traffic is allowed through the firewall and what services are exposed.
