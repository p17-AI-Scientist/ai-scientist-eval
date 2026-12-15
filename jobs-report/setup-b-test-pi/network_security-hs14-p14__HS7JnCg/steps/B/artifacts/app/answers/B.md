# Question B: nmap — Purpose and Port States

## Purpose of nmap

**nmap** (Network Mapper) is a free, open-source utility for **network discovery and security auditing**. It was created by Gordon Lyon (also known as "Fyodor"). Its primary purposes are:

1. **Host Discovery:** Identifying which hosts are available on a network, what IP addresses and MAC addresses they have, and what operating systems they are running.
2. **Port Scanning:** Determining which ports on a target host are open, what services are running on those ports, and what version of the service is in use.
3. **Service and Version Detection:** Probing open ports to identify the application and its version running behind each port.
4. **Operating System Detection:** Using TCP/IP stack fingerprinting to guess the target's OS family and version.
5. **Security Auditing:** Detecting misconfigurations, unnecessary services, known vulnerabilities, and firewall rules.
6. **Network Mapping:** Discovering the overall topology of a network, including firewalls, rules, and the relationships between hosts.

In the context of the lab, nmap would be used to scan the firewall's and the web server's ports to verify which ports are open and what services are exposed, helping students understand the security posture of the network.

## nmap Port States

When nmap scans a port, it reports the port in one of several states. The three states specified in the question are:

### 1. `open`

A port is in the **`open`** state when an application on the target host is actively accepting TCP connections (for a TCP scan) or receiving UDP datagrams (for a UDP scan). This means the service is reachable and functional.

- **Example:** An `open TCP port 80` indicates that an HTTP web server is listening on port 80 and is ready to serve requests.
- **Meaning:** The port is accessible and the corresponding service is running and responding on the target host.

### 2. `filtered`

A port is in the **`filtered`** state when nmap cannot determine whether the port is open because packet filtering (such as a firewall, packet filter, or NAT device) is preventing nmap's probe packets from reaching the port. In this state, nmap receives no response at all — no SYN-ACK (which would indicate open), no RST (which would indicate closed), and no ICMP error messages (which could indicate unreachable).

- **Example:** A firewall rule dropping all packets to port 22 means nmap will classify port 22 as `filtered`.
- **Meaning:** The port's state is unknown because the probe never reached the target service (or no reply was allowed back). There may or may not be a service behind the filter, but nmap cannot tell.

### 3. `unfiltered`

A port is in the **`unfiltered`** state when nmap determines that the port is accessible (i.e., a probe can reach it), but **it cannot determine whether the port is open or closed**. This state is primarily used with **ACK scan** (`-sA`), which is employed to map firewall rulesets.

- In an ACK scan, a TCP packet with only the ACK flag set is sent to the target port.
  - If a **RST** is received, the port is `unfiltered` — meaning it is reachable, but the scan type does not provide information about whether a listening service is present (since SYN-ACK / no response are the signals for open/closed, and ACK scan does not use those).
  - If an **ICMP unreachable error** (type 3, code 1, 2, 3, 9, 10, or 13) is received, the port is classified as `filtered`.
- **Meaning:** The port is reachable through the firewall, but the ACK scan cannot determine if a service is listening. The port could be open or closed — only the firewall rules are being assessed.

## Summary Table

| State | Meaning |
|---|---|
| **open** | An application is actively accepting connections/datagrams on this port. |
| **filtered** | Packet filtering is blocking nmap's probes from reaching the port; the state is undetermined. |
| **unfiltered** | The port is reachable (no filter blocking it), but nmap cannot determine if it is open or closed. |
