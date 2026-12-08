

## Utility of nmap

**nmap** (Network Mapper) is a widely used, open-source utility for **network discovery** and **security auditing**. Its primary functions include:

1.  **Host Discovery:** Identifying which hosts are up and reachable on a network.
2.  **Port Scanning:** Enumerating open ports on a target to identify available communication endpoints.
3.  **Service and Version Detection:** Determining the specific application running on an open port and its version number, which is critical for identifying known vulnerabilities.
4.  **OS Fingerprinting:** Analyzing TCP/IP stack characteristics to identify the operating system of the target.
5.  **Firewall Rule Verification:** Testing the network infrastructure to ensure security policies are correctly implemented.

## Meaning of Port States

When nmap scans a target, it categorizes ports based on the network responses received. The rigorous definitions for the requested states are as follows:

### 1. Open
A port is in the **open** state when the target host has an application listening on that port and is ready to accept connections.
*   **Reasoning:** In a standard TCP scan, this state is confirmed when the target responds to a probe (such as a SYN packet) with a `SYN-ACK` response. This indicates that the three-way handshake can be completed, meaning a service is actively waiting for communication on that specific port.

### 2. Filtered
A port is in the **filtered** state when nmap receives no response from the target because packets are being dropped by a firewall, packet filter, or router rule.
*   **Reasoning:** In this scenario, the firewall intercepts the probe before it reaches the target port and either silently drops it or returns an ICMP error (e.g., "Destination Unreachable"). Because the probe never reaches the service, nmap cannot determine if the port is open or closed; it only establishes that the path is blocked.

### 3. Unfiltered
A port is in the **unfiltered** state when it is accessible (i.e., probes can reach it), but nmap cannot determine whether the port is open or closed.
*   **Reasoning:** This state is most commonly observed during an ACK scan (`-sA`). In this scan, nmap sends an ACK packet to determine if a stateful firewall is blocking the port. If the port is not blocked, the host responds with a `RST` (Reset) packet. However, because an ACK packet does not initiate a connection, the host does not update its connection tracking state in a way that allows nmap to distinguish between a port with a listening service and a closed port. Therefore, the port is known to be unfiltered, but its specific status remains ambiguous without further scanning.