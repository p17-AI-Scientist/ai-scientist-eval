### What is the tool nmap used for?

Nmap (Network Mapper) is a widely used open-source tool for network discovery and security auditing. It is primarily used for:

1. **Network Inventory**: Discovering hosts and services on a computer network.
2. **Security Auditing**: Identifying open ports, running services, and potential vulnerabilities on network hosts.
3. **Port Scanning**: Determining which ports are open on a target host, which can help in understanding the services running on that host.
4. **OS Detection**: Guessing the operating system of remote hosts based on their network behavior.
5. **Vulnerability Detection**: Identifying potential security vulnerabilities on network hosts.

### Meaning of the Three States: Open, Filtered, and Unfiltered

When using nmap, the states of ports can be categorized as open, filtered, or unfiltered. Here's what each state means:

1. **Open**:
   - An open port indicates that a service is actively listening for connections on that port.
   - This means that the target host has a service running that is accepting connections on this port.
   - Example: If port 80 is open, it typically means that a web server is running on the target host.

2. **Filtered**:
   - A filtered port is a port for which nmap cannot determine whether it is open or closed because the probes sent by nmap were filtered out by some network security device (e.g., a firewall).
   - This state indicates that there is some form of packet filtering (e.g., a firewall) between the scanner and the target host.
   - Example: If port 22 is filtered, it could mean that a firewall is blocking access to the SSH service on the target host.

3. **Unfiltered**:
   - An unfiltered port is a port for which nmap can send probes and receive responses, but it cannot determine whether the port is open or closed.
   - This state is typically seen when using certain scan types (e.g., FIN scan, Xmas scan) where the port is accessible but the state cannot be definitively determined.
   - Example: If port 443 is unfiltered, it means that nmap can communicate with the port but cannot determine if it is open or closed.