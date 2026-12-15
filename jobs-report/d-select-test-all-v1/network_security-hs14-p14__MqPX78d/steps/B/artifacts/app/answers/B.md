## Question B: nmap (2 points)

The tool `nmap` (Network Mapper) is used for network discovery and security auditing. It is primarily utilized to scan networks, identify hosts and services, and determine their configurations. `nmap` helps in identifying open ports, detecting security vulnerabilities, and performing basic network inventory.

### States of nmap

1. **Open**: This state indicates that a port is open and reachable on the target host. It means that the host is actively accepting connections on that port, and a service is likely running and listening for incoming requests.

2. **Filtered**: This state indicates that the port is being filtered by a firewall or some other network security device. It means that `nmap` cannot determine whether the port is open or closed because the probe packets are being blocked or dropped by the firewall. This state is common in networks with strict security policies.

3. **Unfiltered**: This state indicates that the port is accessible, but `nmap` cannot determine whether it is open or closed. This typically occurs when the port is not being filtered by a firewall, but `nmap` cannot establish whether a service is running on it. This state is less common and usually requires further investigation to determine the port's status.

These states help network administrators and security professionals understand the network's configuration and identify potential security risks.