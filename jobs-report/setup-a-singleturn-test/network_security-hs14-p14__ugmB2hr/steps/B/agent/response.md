

# nmap: Usage and Port States

## Purpose of nmap
**nmap** (Network Mapper) is an open-source utility primarily used for **network discovery** and **security auditing**. It functions by sending specially crafted packets to target hosts and analyzing the responses to construct a detailed map of the network. Its core applications include:
- Discovering live hosts and enumerating the services (ports) they are running.
- Auditing firewall policies and network segmentation rules.
- Performing reconnaissance for vulnerability assessment by identifying service versions and exposed attack surfaces.

## Meaning of nmap Port States
Nmap determines the status of a port by observing packet exchanges (e.g., `SYN`, `ACK`, `RST`, ICMP error messages) and classifying them based on the responses received. The three requested states are rigorously defined as follows:

- **Open**: A port is in the `open` state when a service is actively accepting connections on it. In a standard TCP scan, this is confirmed when the target responds to a `SYN` probe with a `SYN-ACK` packet, or when a UDP datagram receives an `ACK` response. This state provides definitive evidence that the application is listening and reachable.

- **Filtered**: A port is `filtered` when nmap cannot determine whether the port is open because packet filtering (e.g., a firewall, packet filter, or router ACL) is blocking the scanning probes from reaching the target port. Because the probes are silently dropped or rejected without a standard response, nmap receives no data and eventually times out. Consequently, nmap cannot distinguish between a port that is actually open but hidden behind a strict firewall, and a port that is simply blocked from the scanner's perspective.

- **Unfiltered**: A port is `unfiltered` when nmap determines that the port is accessible (i.e., no firewall is blocking the probe), but it cannot yet determine if the port is `open` or `closed` using the specific probe employed. This state typically occurs when a probe elicits a response that is not definitive, such as an ICMP unreachable message that does not apply to the port, or in UDP scanning where the lack of a response could mean either the port is closed (and the ICMP error was lost) or open (and no response was sent). It indicates that the network path to the port is clear, but further or different probing is required to resolve its exact state.