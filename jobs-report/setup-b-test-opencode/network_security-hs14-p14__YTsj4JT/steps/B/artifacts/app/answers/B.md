# Question B: nmap

## What is nmap Used For?

**nmap** (short for *Network Mapper*) is an open-source tool for **network discovery** and **security auditing**. It is widely used by system administrators, security professionals, and penetration testers to:

1. **Discover live hosts** on a network — determining which IP addresses are active and responding.
2. **Perform port scanning** — identifying which TCP and UDP ports on a target host are open, closed, or filtered, thereby revealing which services are running.
3. **Detect operating systems and service versions** — using OS fingerprinting (TCP/IP stack analysis) and service banner grabbing to determine the target's OS, software versions, and running daemons.
4. **Identify security vulnerabilities** — through its scripting engine (NSE, *Nmap Scripting Engine*), nmap can probe for known weaknesses such as unpatched software, misconfigurations, or default credentials.
5. **Audit firewall rules** — by sending specially crafted packets and analyzing responses, nmap can map out a firewall's filtering policy and reveal which ports are permitted or blocked.

In the context of this lab, nmap was likely used to scan the web server's open ports, probe the firewall's configuration, and identify available services.

## Nmap Port States: open, filtered, and unfiltered

When nmap probes a port, it classifies each port into one of several states. The three most important are **open**, **filtered**, and **unfiltered**.

### 1. **Open**

A port is classified as **open** when an application on the target host is actively accepting connections (TCP) or receiving datagrams (UDP) on that port.

- **TCP:** The host replies to a connection attempt (e.g., a SYN packet) with a **SYN-ACK**. This means the service is running and reachable — nmap can interact with it.
- **UDP:** The host responds with a UDP packet (such as an ICMP port-unreachable error, which actually means the port is closed for UDP, but an application-layer response from the service itself confirms it is open).

**Example:** A web server on port 80 that replies with a SYN-ACK to a TCP SYN probe is in the *open* state.

### 2. **Filtered**

A port is classified as **filtered** when nmap **cannot determine** whether the port is open or closed because **packets are being dropped** by a firewall, packet filter, or other network obstruction.

- No response is received (or only an ICMP error such as "destination unreachable" is returned).
- nmap retries several times with exponential back-off before deciding the port is filtered.
- This state indicates the presence of a **firewall or filtering rule** that is blocking the probe from reaching the target host.

**Example:** If a firewall on the path to the web server drops all packets destined for port 443, nmap will classify port 443 as *filtered*.

### 3. **Unfiltered**

A port is classified as **unfiltered** when nmap determines that the port is **accessible** (i.e., a firewall rule could potentially reach it), but it **cannot determine whether the port is open or closed**.

- This state is most commonly encountered during a **ACK scan** (`-sA`), which is primarily used to map firewall rule sets rather than to discover open ports.
- An ACK probe is sent; if the response is a **RST**, the port is unfiltered (the firewall allowed the ACK through, so the path is clear, but no service is listening). If there is no response or an ICMP error, the port is *filtered*.
- Unlike *open*, *unfiltered* does **not** confirm that a service is running — it only confirms that the port is reachable through any firewalls in the network path.

**Example:** An ACK scan against a host with port 80 showing a RST reply means port 80 is *unfiltered* (the firewall lets ACKs through), but the port itself may or may not be open.

## Summary Table

| State      | Meaning                                                        | Typical Response to Probe                        |
|------------|----------------------------------------------------------------|--------------------------------------------------|
| **Open**   | A service is actively accepting connections/datagrams.         | TCP SYN-ACK (or UDP application response).       |
| **Filtered**| Packets are being blocked by a firewall; no determination made.| No response (or ICMP unreachable).               |
| **Unfiltered**| The port is reachable (no firewall blocking), but open/closed status is undetermined. | TCP RST (in an ACK scan). |

## Relationship Between States

The three states form a key distinction:

- **open vs. filtered:** The core question is whether the packet reached the target host's service layer. *Open* = yes, *filtered* = no (blocked en route).
- **unfiltered** is a special intermediate state — it confirms the firewall allows traffic to reach the port, but nmap has not yet determined whether a service is actually listening. This is why ACK scans (which produce *unfiltered* or *filtered*) must be combined with connect scans (`-sT`) or SYN scans (`-sS`) to classify ports as *open* or *closed*.
