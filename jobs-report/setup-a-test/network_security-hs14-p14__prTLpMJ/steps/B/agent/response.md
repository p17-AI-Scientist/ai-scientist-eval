

```markdown
# Usage of nmap

**nmap** (short for Network Mapper) is a free and open-source utility used for network discovery and security auditing. It is the industry-standard tool for understanding the attack surface of a network. Its primary uses include:

1.  **Host Discovery:** Identifying which hosts are up and reachable on a network.
2.  **Port Scanning:** Determining which ports on a target host are open and which protocols (TCP/UDP) are active.
3.  **Service and Version Detection:** Probing open ports to identify the specific application running on them (e.g., Apache 2.4) and its version number.
4.  **Operating System Detection:** Analyzing how the target's TCP/IP stack responds to nmap's probes to fingerprint the operating system.
5.  **Vulnerability Detection:** Utilizing the Nmap Scripting Engine (NSE) to perform advanced tasks such as detecting common vulnerabilities, checking for weak configurations, or automating security audits.

# Meaning of nmap Port States

When nmap scans a port, it categorizes the result into one of several states based on the packets received from the target. The rigorous definitions for the three requested states are as follows:

## 1. Open
A port is in the **open** state if an application on the target host is actively listening for connections or datagrams on this port.
*   **Technical Reasoning:** In a standard TCP SYN scan, nmap sends a packet with the SYN flag set. If the port is open, the target's network stack accepts the connection request and replies with a packet containing the SYN-ACK flags. This indicates that the service is available and ready to communicate.

## 2. Filtered
A port is **filtered** if nmap cannot determine whether it is open or closed because a firewall, packet filter, or other network obstacle is preventing the probe from reaching the port.
*   **Technical Reasoning:** In this scenario, nmap sends a probe packet but receives no response (neither a SYN-ACK nor a RST) within the timeout limit. The absence of a response implies that the packet was dropped by an intermediate security device (like a stateful firewall) before it could reach the target OS, leaving nmap unable to determine the actual state of the port.

## 3. Unfiltered
A port is **unfiltered** if nmap can reach the port via the firewall, but cannot determine whether the port is open or closed.
*   **Technical Reasoning:** This state is most commonly observed during an `ACK` scan. In an `ACK` scan, nmap sends a packet with only the ACK flag set to probe firewall rules. If the firewall allows the packet through (i.e., it is unfiltered), the target host usually responds with a TCP RST packet (if no service is listening) or an empty window. While the response confirms the firewall is not blocking the traffic, the `ACK` probe itself is insufficient to distinguish between an open port and a closed port. Therefore, nmap reports the state as "unfiltered" to indicate that the path is accessible, but the scan technique cannot definitively classify the port's availability.
```