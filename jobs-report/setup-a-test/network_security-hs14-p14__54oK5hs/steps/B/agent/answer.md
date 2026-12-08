# Question B

**What nmap is used for.** `nmap` ("Network Mapper") is a network discovery and security-auditing tool. It is used to determine which hosts are reachable on a network, which TCP/UDP ports are open on those hosts, which services and service versions are listening, and often which operating system is running. It also supports the Nmap Scripting Engine (NSE) for additional checks. In a security context it is commonly used for asset inventory, attack-surface assessment, and verifying firewall/filtering configuration.

**The three port states.** Nmap's port states describe what Nmap can conclude from the probes it sends, not necessarily the final truth about the application:

- **Open:** The port is accepting connections or packets. For TCP this typically means Nmap received a SYN/ACK in response to a SYN probe, i.e. a service is listening on that port. For UDP it means a UDP response was received (or the port is otherwise confirmed reachable and listening).

- **Filtered:** Nmap cannot determine whether the port is open or closed because packet filtering, a firewall, or a router is blocking the probes or the replies. Typical causes are dropped SYN packets (no response) or ICMP error messages such as administratively prohibited. The port may actually be open or closed behind the filter; Nmap simply cannot tell.

- **Unfiltered:** The port is reachable and responds to Nmap's probes, but Nmap cannot determine whether it is open or closed. This state arises in scans such as the TCP ACK scan (`-sA`), where a response (typically a RST) shows that the port is not filtered, but the ACK scan technique deliberately does not distinguish open from closed ports. Thus "unfiltered" means "not blocked by a filter," not "open."

In short: **open** = a service is reachable; **filtered** = filtering prevents Nmap from deciding; **unfiltered** = filtering is not blocking the probe, but the scan method cannot decide open versus closed.
