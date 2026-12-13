

### Answer to Question B: nmap

#### 1. Purpose of the Tool
Nmap (Network Mapper) is a widely used, free, and open-source utility designed for **network discovery** and **security auditing**. Its primary functions include:
- **Host Discovery:** Identifying which hosts are up and reachable on a network.
- **Port Scanning:** Determining which ports on a target system are open and what services are listening on them.
- **Service and Version Detection:** Interacting with open services to identify the specific application software and version numbers.
- **OS Detection:** Analyzing TCP/IP stack fingerprints to infer the operating system of remote hosts.
- **Vulnerability Detection:** Utilizing scripting engines (NSE) or known mappings to identify security weaknesses.

#### 2. Meaning of Nmap States
During a scan, Nmap categorizes the state of each port based on the packets received (or not received) from the target:

*   **Open**:
    The port is actively accepting connections. An application (such as a web server, SSH daemon, or database) is listening on this port and is ready to communicate. In a standard TCP SYN scan, Nmap sends a SYN packet and receives a SYN-ACK response, confirming the port is open.

*   **Filtered**:
    Nmap cannot determine if the port is open or closed because a firewall, packet filter, or other network obstacle is preventing the probe from reaching the port. The firewall silently drops or discards the probing packets, meaning Nmap receives no response and times out. This state indicates that the port is hidden by network security devices.

*   **Unfiltered**:
    Nmap determines that the port is accessible (i.e., packets can get through to the target), but it does not know whether the port is actually open or closed. This state is specific to certain scan techniques. It most commonly appears in **UDP scans** and **IP protocol scans**, or when using TCP scans that send non-standard flags (such as FIN, NULL, or Xmas scans) through a firewall that allows those specific packet types to pass. Because the firewall permits the probe through but the resulting response does not definitively indicate the application's state, Nmap labels it as "unfiltered."