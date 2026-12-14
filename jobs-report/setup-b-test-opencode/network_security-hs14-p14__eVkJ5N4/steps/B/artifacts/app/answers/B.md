# Question B: nmap — Purpose and Port States

## 1. What is nmap used for?

**nmap** (short for **Network Mapper**) is a free and open-source utility for **network discovery and security auditing**. It is widely used by system administrators, security professionals, and penetration testers for the following purposes:

### Network Discovery
- **Host discovery**: Identifying which hosts are up and reachable on a network, regardless of whether they respond to common probes (TCP, ICMP, ARP).
- **Service enumeration**: Determining what services (daemon names and version numbers) are listening on network hosts, by probing common ports and interpreting the responses.
- **Operating system detection**: Using TCP/IP stack fingerprinting (analyzing subtle differences in how different OS implementations handle TCP options, ICMP responses, etc.) to guess the remote OS.
- **Network mapping**: Discovering the topology of a network, including gateways, routers, and the relationships between hosts.

### Security Auditing
- **Port scanning**: Systematically probing a host or network to identify all open ports and their associated services.
- **Vulnerability scanning**: nmap includes a scripting engine (NSE — Nmap Scripting Engine) with thousands of scripts that can detect common vulnerabilities, misconfigurations, and extract additional information (e.g., SSL certificates, DNS zone transfers, HTTP headers).
- **Compliance checking**: Verifying that firewalls and security policies are correctly applied by checking whether only intended ports are open.
- **Penetration testing**: Serving as a reconnaissance phase tool to identify attack surfaces before exploiting vulnerabilities.

### Other Uses
- **Inventory management**: Keeping track of which devices and services exist on a network.
- **Monitoring**: Detecting changes in the network, such as new services appearing or existing services closing.

In summary, nmap is primarily a **network reconnaissance and scanning tool** that uses raw IP packets to determine available hosts, services, operating systems, and firewalls on a network.

---

## 2. Meaning of nmap Port States

When nmap scans a port, it classifies each port into one of several states. The three states specifically asked about are:

### (a) **open**

A port is in the **open** state when an application on the target host is actively **accepting TCP connections or UDP datagrams** on that port.

- **TCP**: nmap sends a probe (e.g., a SYN packet for a SYN scan). If it receives a **SYN-ACK** response, the port is open. The scan may then send a RST to tear down the connection (in a SYN scan) or complete the full TCP handshake.
- **UDP**: If nmap receives a UDP response (e.g., an application-level reply or an ICMP port unreachable with severity 0), the port is open.

**Implication**: An open port means a service is listening and reachable. It represents a potential **attack surface**. For example, an open port 80 indicates an HTTP server, and an open port 22 indicates an SSH server.

### (b) **filtered**

A port is in the **filtered** state when nmap **cannot determine whether the port is open or closed** because **packet probes are being dropped** before they reach the port.

- This typically indicates the presence of a **firewall, packet filter, or access control list (ACL)** that is blocking the probe packets (or their responses) from reaching the target port.
- nmap may receive no response at all, or an ICMP error (such as "destination unreachable" or "administratively prohibited") that does not conclusively indicate the port state.
- nmap may also retransmit probes several times before concluding the port is filtered.

**Implication**: A filtered port tells the scanner that **network-level access controls are in place**, but it does not reveal whether a service would be reachable if the firewall allowed traffic through. The port **might** be open behind the filter, or it might be closed; nmap simply cannot tell.

**Example**: A stateful firewall dropping incoming SYN packets to port 443 on a web server would cause nmap to report the port as filtered.

### (c) **unfiltered**

A port is in the **unfiltered** state when nmap determines that the port is **accessible** (i.e., packets can reach it), but **it cannot determine whether the port is actually open or closed**.

- This state is primarily used in specific scan types, most notably the **ACK scan** (`-sA`). An ACK scan sends a TCP ACK packet to the port and observes the response:
  - If a **RST** is received, the port is unfiltered (it is reachable but not necessarily open — an open port would also send a RST in response to an unsolicited ACK if no connection was initiated).
  - If a **stateful firewall** is present, it may drop the ACK packet, in which case the port is reported as **filtered**.
- An ACK scan does not elicit the same response as a SYN scan because it does not initiate a TCP handshake. Therefore, nmap cannot distinguish between open and closed ports using only ACK probes on systems that do not implement a stateful firewall that interferes.

**Implication**: An unfiltered port means the port is **not blocked by a firewall** (packets can reach it and responses can come back), but nmap needs an additional scan type (such as a SYN scan or connect scan) to determine whether the port is truly open or closed.

**Key distinction from filtered**:
- **unfiltered** → nmap knows the port is reachable (firewall does not block it), but does not know the service state.
- **filtered** → nmap cannot reach the port at all due to blocking.

---

## Summary Table

| State | Firewall status | Port accessibility | Service state known? |
|---|---|---|---|
| **open** | No blocking | Fully reachable | Yes — service is listening |
| **filtered** | Blocking present | Blocked — probes are dropped | No — port may be open or closed behind filter |
| **unfiltered** | Not blocking | Reachable, responses come back | No — need further scanning to determine open/closed |
