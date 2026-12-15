# Nmap Usage and States

Nmap (Network Mapper) is a widely used open-source tool for network discovery and security auditing. It is primarily used for:

1. **Network Inventory**: Discovering hosts and services on a computer network.
2. **Security Auditing**: Identifying open ports, running services, and potential vulnerabilities.
3. **Network Mapping**: Creating a map of the network by identifying active hosts and services.

## States in Nmap

Nmap categorizes ports into three main states:

1. **Open**: A port is considered open if an application is actively accepting connections on that port. This means that there is a service running and listening for incoming requests. For example, if port 80 is open, it typically indicates that a web server is running.

2. **Filtered**: A port is considered filtered if Nmap cannot determine whether the port is open or closed because packet filtering prevents its probes from reaching the port. This could be due to a firewall or other network security device blocking the probes. Filtered ports provide limited information because Nmap cannot definitively determine the state of the port.

3. **Unfiltered**: A port is considered unfiltered if it is accessible, but Nmap cannot determine whether it is open or closed. This state is typically seen with certain scan types, such as the ACK scan, where the port is reachable but the state cannot be definitively determined. Unfiltered ports indicate that the port is not being filtered by a firewall, but the service status is unknown.

Understanding these states is crucial for network administrators and security professionals to accurately assess the security posture of a network and identify potential vulnerabilities.
