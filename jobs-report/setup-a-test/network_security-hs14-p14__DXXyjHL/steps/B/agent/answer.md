# B. nmap

**What nmap is used for.**  
`nmap` (Network Mapper) is a network reconnaissance and security-scanning tool. It is used to discover hosts on a network and to determine which network services they expose. Typical uses include:

- **Host discovery:** finding live hosts (e.g., ICMP echo, TCP/UDP probes).
- **Port scanning:** determining which TCP/UDP ports are open, closed, filtered, etc.
- **Service/version detection:** identifying the application and version listening on a port.
- **Operating-system detection:** inferring the remote OS from TCP/IP stack behavior.
- **Scripting:** running NSE scripts for vulnerability checks, service enumeration, and other probes.

Thus nmap is mainly used for network inventory, security auditing, and reconnaissance.

**Meaning of the three port states.**

1. **open**  
   The target host is reachable and an application is accepting connections on that port.  
   *Reasoning:* in a TCP SYN scan, nmap sends a SYN. If the target replies with `SYN/ACK`, the port is open because the remote TCP stack is willing to establish a connection.

2. **filtered**  
   nmap cannot determine whether the port is open or closed because a packet filter, firewall, or other network obstacle is blocking the probes or their replies.  
   *Reasoning:* nmap typically receives no response, or receives an ICMP error such as “administratively prohibited.” This indicates that filtering is preventing the probe from reaching the port or preventing the reply from returning.

3. **unfiltered**  
   The port is reachable—packets can reach it and replies can return—but nmap cannot decide whether the port is open or closed.  
   *Reasoning:* this state commonly appears in an ACK scan. If nmap sends a TCP ACK and receives a TCP RST, the firewall is not filtering that port, but the RST does not reveal whether an application is listening. Hence the port is “unfiltered”: not blocked, but state unknown.
