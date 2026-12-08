# Question B: nmap

**nmap** (Network Mapper) is an open-source network scanning and security-auditing tool. It sends specially crafted packets to targets and interprets the responses to discover hosts and services. Typical uses include:

- host discovery: determining which hosts are up;
- port scanning: determining which TCP/UDP ports are listening;
- service and version detection (`-sV`);
- operating-system fingerprinting (`-O`);
- mapping firewall/ACL behavior;
- vulnerability and configuration auditing through the Nmap Scripting Engine (NSE).

It is used both by administrators for network inventory and troubleshooting and by attackers for reconnaissance; this dual use is why it is also a standard security-auditing tool.

In nmap, a port **state** describes what nmap can conclude from the probe responses. The interpretation depends on the scan type, but the three requested states mean:

- **open**: Nmap has determined that an application is actively accepting connections or datagrams on that port. For a TCP SYN scan this is typically indicated by a `SYN/ACK` response; for UDP it is indicated by a response from the service. An open port means a service is listening and is therefore reachable attack surface, though it does not by itself mean the service is vulnerable.

- **filtered**: Nmap cannot determine whether the port is open because packet filtering—such as a firewall, router ACL, or host firewall—or another network obstruction prevents the probes from reaching the port or prevents the responses from returning. Nmap may receive no response, or it may receive an ICMP error such as “administratively prohibited.” The state means filtering is likely present; it is not proof that the port is closed.

- **unfiltered**: The port is reachable and is not blocked by a filter, but Nmap cannot determine whether it is open or closed. This state appears mainly in ACK scans (`-sA`), which are used to map firewall rules rather than to find listening services. In an ACK scan, a `RST` response indicates that the probe was not filtered, but the ACK scan does not distinguish open from closed ports, so Nmap reports the port as **unfiltered**. Thus **unfiltered is not the same as open**.

Other nmap states exist—such as **closed**, **open|filtered**, and **closed|filtered**—but the three above are defined by what Nmap can infer: `open` means a listener was detected, `filtered` means filtering prevented a determination, and `unfiltered` means the port is reachable but open/closed status could not be determined by that scan type.
