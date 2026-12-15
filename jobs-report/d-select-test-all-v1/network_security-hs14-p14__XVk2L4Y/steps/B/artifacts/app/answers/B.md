# Question B: nmap

## What is nmap used for?

**nmap** (**Network Mapper**) is an open-source utility for **network discovery** and **security auditing**. It was originally written by Gordon "Fyodor" Lyon and is maintained by the nmap community.

Its primary uses include:

1. **Host discovery** — Identifying which hosts are available on a network, whether they are online or offline.
2. **Port scanning** — Determining which ports on a target host are open, closed, or blocked, along with the services (and their version numbers) listening on those ports.
3. **OS fingerprinting** — Inferring the operating system of a target host based on TCP/IP stack fingerprinting (analyzing how the host responds to specially crafted probe packets).
4. **Service/version detection** — Determining what applications are running on the open ports, including their software version.
5. **Network security auditing** — Identifying potential vulnerabilities, misconfigurations, or unauthorized services on a network.
6. **Inventory and compliance** — Documenting the network topology, installed services, and verifying that security policies are correctly enforced.

Under the hood, nmap works by sending **crafted packets** (e.g., TCP SYN, TCP ACK, TCP FIN, ICMP Echo Request, etc.) to the target and analyzing the **response packets** (or the lack thereof). The analysis of response types, flags, and timing allows nmap to infer the state of each port.

---

## Meaning of the three states: open, filtered, and unfiltered

When nmap scans a port, it classifies it into one of the following states. These are defined in the **nmap documentation** (nmap.org/book/man-Port-State-Definitions.html):

### 1. Open

A port is in the **open** state when an application or service is **actively accepting connections** on that port.

- **How nmap determines this:** For a typical TCP SYN scan, nmap sends a SYN packet to the port. If the target responds with a **SYN-ACK**, nmap concludes the port is open (and immediately sends a RST to tear down the connection, making the scan "stealthy").
- **Meaning:** A remote service is reachable and ready to accept traffic. For example, a web server's port 80 or 443 being open means HTTP/HTTPS traffic can reach the server.

### 2. Filtered

A port is in the **filtered** state when nmap **cannot determine whether the port is open** because **packets are being dropped** by a firewall, packet filter, or other network obstacle.

- **How nmap determines this:** nmap sends a probe (e.g., a SYN packet) and receives **no response at all** — no SYN-ACK, no RST, and no ICMP error. The absence of any reply suggests the probe was silently dropped.
- **Meaning:** A security device (firewall, ACL, IPS) is blocking the probe. nmap **cannot tell** if the port would be open if the filter were not present. From a security perspective, this often means the service is not directly reachable from the scanner's location.

### 3. Unfiltered

A port is in the **unfiltered** state when nmap determines that the port is **accessible** (i.e., packets can reach it), but **cannot determine whether the port is open or closed**.

- **How nmap determines this:** The unfiltered state is primarily used in **ACK scans** (`-sA`). In an ACK scan, nmap sends an ACK packet and examines the response:
  - If a RST is received, the port is **unfiltered** (the port is reachable and the firewall allows the ACK through, but the port may or may not have a listening service).
  - If no response or an ICMP error is received, the port is **filtered**.
- **Meaning:** A firewall allows the probe packet through to the port, but an ACK scan alone cannot distinguish between open and closed ports. A follow-up scan (e.g., a SYN scan) is needed to determine the actual state. This state is useful for **mapping firewall rules** — determining whether a firewall is stateful and which ports it permits ACK traffic to reach.

---

### Summary table

| State | Meaning | How determined |
|-------|---------|----------------|
| **Open** | A service is actively accepting connections on this port. | Target responds with SYN-ACK (in a SYN scan). |
| **Filtered** | Packets are being dropped by a firewall/filter; nmap cannot tell if the port is open. | No response to probe packets (silently dropped). |
| **Unfiltered** | The port is reachable (packets get through), but nmap cannot determine if it is open or closed. | RST received in an ACK scan; the port is accessible but further scanning is needed. |
