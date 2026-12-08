

# Question B: nmap

## Purpose of nmap
Nmap (Network Mapper) is a free and open-source utility primarily used for **network discovery and security auditing**. Its core functions include:
1. **Host Discovery**: Determining which hosts are online and reachable on a network.
2. **Port Scanning**: Identifying which network ports on a target are open, closed, or filtered.
3. **Service & Version Detection**: Interacting with open ports to determine what applications are running, including their specific version numbers.
4. **Operating System Detection**: Analyzing TCP/IP stack fingerprints to identify the target's OS.
5. **Security Auditing**: Mapping out network topology, identifying potential vulnerabilities, and testing firewall rules.

## Meaning of the nmap states
During a scan, Nmap classifies port status based on the responses received from the target. The three requested states are defined rigorously below:

1. **Open**
   A port is marked as **open** when an application on the target host is actively listening for and accepting connections (TCP) or datagrams (UDP) on that port. Nmap determines this state by successfully completing a handshake (e.g., receiving a `SYN-ACK` in a TCP SYN scan) or receiving a direct application response. This indicates the port is fully functional and ready to process traffic.

2. **Filtered**
   A port is marked as **filtered** when Nmap cannot reach the port due to a firewall, packet filter, router rule, or other network obstruction that is silently dropping the scan probes. Because Nmap receives no response (no `SYN-ACK`, no RST, and no ICMP error), it concludes that the path is blocked and cannot determine if the port would be open or closed if the block were removed.

3. **Unfiltered**
   A port is marked as **unfiltered** when Nmap has verified that the port is accessible (i.e., no firewall or filter is blocking the probes), but the scan method used provides insufficient information to determine whether the port is actually open or closed. This state is most frequently returned during **UDP scans**. Since closed UDP ports typically respond with an ICMP Port Unreachable message while open ports may respond with nothing at all, a long timeout combined with no ICMP error indicates the port is unfiltered, but its exact open/closed status remains ambiguous.