# Answer B – nmap and its port‑state classifications

## 1. What is *nmap*?
*Network Mapper* (shortened to **nmap**) is a widely‑used, open‑source security‑tool for discovering hosts and services on a computer network.  Its primary purposes are:

1. **Host discovery** – determining which IP addresses on a given network are alive (e.g., via ICMP echo, TCP SYN, ARP requests, etc.).
2. **Port scanning** – probing each reachable host to find which TCP/UDP ports are listening for connections.
3. **Service/version detection** – identifying the application protocol and version running on an open port (`-sV`).
4. **OS fingerprinting** – inferring the remote operating system based on subtle differences in packet handling (`-O`).
5. **Scriptable vulnerability probing** – the Nmap Scripting Engine (NSE) can run thousands of scripts to test for known weaknesses.

In a lab or exam context, nmap is employed to verify that the firewall rules you configured are enforcing the expected connectivity (e.g., that port 23 is blocked).

---

## 2. Meaning of the three port‑state results
When nmap reports the state of a probed port, it classifies the response according to the information it was able to gather.  The three states requested – **open**, **filtered**, and **unfiltered** – are defined as follows.

### 2.1 `open`
*Definition*: A service is actively listening on the target port and is willing to accept connections.

*How nmap infers this*:
- For a TCP SYN scan (`-sS`), the target replies with a **SYN‑ACK** packet.  This indicates the three‑way handshake would normally proceed, so the port is considered *open*.
- For a UDP scan, receiving a non‑ICMP‑Port‑Unreachable reply (or a valid application‑layer reply) is interpreted as open/filtered; however, the classic “open” term is mostly used for TCP.

*Implication*: The firewall or host is allowing traffic to that port, and an application is ready to serve requests.

### 2.2 `filtered`
*Definition*: Nmap cannot determine whether the port is open or closed because **packet filtering** (e.g., a firewall, ACL, or intrusion‑prevention system) prevents the probe from reaching the destination **or** blocks the response.

*How nmap infers this*:
- The scanner sends a probe (SYN, ACK, or UDP) and receives **no response** (timeout) or receives an **ICMP type 3, code 13 (Communication administratively prohibited)** message.
- Since the lack of response could be caused by either a firewall dropping the packet *or* the host silently dropping it, nmap classifies the state as *filtered*.

*Implication*: The port may be open, closed, or even nonexistent; the only certainty is that something in the network path is filtering the traffic.

### 2.3 `unfiltered`
*Definition*: The probe reached the target host, and the host **did not filter** the packet, but the response received does **not** indicate that the port is open.

*How nmap infers this*:
- For a TCP **ACK** scan (`-sA`), the host replies with a **RST** packet.  An RST means the host did not filter the packet (otherwise there would be no reply), yet the port is not open for new connections.
- For a UDP scan, receiving an **ICMP Port Unreachable** (type 3, code 3) indicates the host is reachable and the packet was **not filtered**, but the port is closed.

*Implication*: The network path permits the traffic, but the port is not in a state that would accept a connection (it is closed or the service is not listening).

---

## 3. Rigor of the classification
The three states are mutually exclusive in nmap’s logic:
- **Open** → a positive handshake response is observed.
- **Filtered** → no response (or administratively‑blocked ICMP) leaves the status ambiguous.
- **Unfiltered** → a response is observed that definitively shows the packet was *not* filtered, but the response pattern (RST, ICMP‑port‑unreachable) tells us the service is not open.

Understanding these distinctions is essential when interpreting scan results, especially in a security‑lab setting where the goal is to confirm that firewall rules (e.g., blocking Telnet on port 23) produce the expected *filtered* or *closed* outcome for prohibited traffic.
