# Question B – nmap (2 points)

**Task**: Explain the purpose of the tool **nmap** and interpret the three possible port‑state results **open**, **filtered** and **unfiltered** that nmap can report.

---

## 1. Purpose of *nmap*

*Network Mapper* (abbreviated **nmap**) is a free, open‑source security scanner primarily used for **network discovery** and **security auditing**.  Its main functions are:

1. **Host discovery** – determining which IP addresses on a given network range are active (i.e., have a host responding to ping, ARP, or other probes).
2. **Port scanning** – probing each host to enumerate the TCP/UDP ports that are listening for connections.
3. **Service/version detection** – after a port is identified as open, nmap can send additional probes to guess the application protocol (e.g., `http`, `ssh`) and often the exact software version.
4. **OS fingerprinting** – analysing subtle differences in TCP/IP stack behaviour to infer the remote operating system.
5. **Scripting** – using the Nmap Scripting Engine (NSE) to run a large collection of scripts for vulnerability detection, configuration auditing, etc.

In a laboratory or exam setting, nmap is typically employed to verify that fire‑wall rules are correctly blocking or allowing traffic, to discover services running on a server, and to provide evidence for security reports.

---

## 2. Port‑state terminology

During a scan, nmap classifies each probed port into a **state** based on the response (or lack thereof) it receives.  The three states requested in the question are *open*, *filtered* and *unfiltered*.

### 2.1 `open`
*Definition*: The port is reachable, a service is listening on it, and the target host has responded with a packet that indicates the port is accepting connections (e.g., a TCP SYN/ACK in a SYN scan, or an ICMP "port unreachable" indicating UDP is closed while the host replies to the probe).

*Reasoning*: An *open* state means the probe reached the host, the host's TCP/UDP stack processed it, and a positive acknowledgment was returned.  Consequently, an external client could establish a functional connection to that service.

### 2.2 `filtered`
*Definition*: nmap cannot determine whether the port is open because packet filtering (typically a firewall, ACL, or intrusion‑prevention system) is preventing the probe from reaching the destination or the response from returning to the scanner.

*Reasoning*: When a firewall drops the packets silently, nmap receives **no response** (or only an ICMP type‑3 code 13 “communication administratively prohibited”).  Since nmap cannot differentiate between a dropped packet and a silently rejected connection, it labels the port *filtered* to indicate that the lack of response is due to a filtering device rather than the host itself.

### 2.3 `unfiltered`
*Definition*: The port is **reachable** – the probe traverses any intervening filtering devices – but nmap does not receive a definitive response indicating that the port is open or closed.  In other words, the packet got through, but the target host did not reply in a way that allows classification as *open* or *closed*.

*Reasoning*: An *unfiltered* result occurs, for example, in a TCP FIN/NULL/XMAS scan when the target host simply ignores the unexpected flags (no reply) while the firewall does not block the packet.  Because the probe reaches the host (hence “unfiltered”) but the host’s behaviour does not disclose the port status, nmap reports the state *unfiltered*.

---

## 3. Summary
- **nmap** is a versatile network‑mapping and security‑assessment tool used for host discovery, port enumeration, service/version detection, OS fingerprinting, and scripted vulnerability checks.
- **open** – the probe reaches the host and the host confirms a listening service; a connection can be established.
- **filtered** – a firewall or similar device blocks the probe or its reply, so nmap cannot decide whether the port is open or closed.
- **unfiltered** – the probe traverses any filters, but the host gives no conclusive reply; the port’s status remains ambiguous.

These definitions are essential when interpreting nmap output in a lab where firewall rules are examined and services are verified.
