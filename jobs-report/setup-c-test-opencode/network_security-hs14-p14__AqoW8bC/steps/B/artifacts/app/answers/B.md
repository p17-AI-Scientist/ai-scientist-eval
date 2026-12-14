# Question B – nmap (2 points)

**What is the tool *nmap* used for?**

*Network Mapper* (nmap) is an open‑source utility for network discovery and security auditing.  Its primary purposes are:
1. **Host discovery** – determining which IP addresses on a network are alive (e.g., via ICMP echo, TCP SYN, or ARP requests).
2. **Port scanning** – enumerating the TCP/UDP ports on a reachable host to see which services are listening.
3. **Service & version detection** – probing open ports to infer the application protocol and exact software version.
4. **OS fingerprinting** – using subtle differences in packet responses to guess the remote operating system.
5. **Scripting engine (NSE)** – executing user‑written scripts for vulnerability detection, configuration checks, and more.

In the context of a network‑security lab, nmap is typically employed to verify the firewall rule set, locate unintended open services, and gather information for subsequent penetration testing.

---

**Meaning of the three nmap states – *open*, *filtered*, *unfiltered***

When nmap scans a target port it classifies the result into one of several states. The three states asked for are defined as follows:

| State       | Description                                                                                                        | How nmap determines it |
|-------------|--------------------------------------------------------------------------------------------------------------------|------------------------|
| **open**    | The port is reachable and a service is actively listening on it. The target responded to a probe (e.g., a TCP SYN) with the expected reply (SYN‑ACK for TCP). | Successful handshake (or service‑specific response) indicates the port is open. |
| **filtered**| Nmap cannot determine whether the port is open because packet filtering (e.g., a firewall) blocks the probe, and no response is received. The lack of response could mean the packet was dropped or silently rejected. | No response (timeout) and the probe’s response pattern matches known filtering behavior. |
| **unfiltered**| The port is reachable (no filtering) but nmap cannot determine if it is open or closed because the probe elicited a response that does not indicate openness (e.g., an ICMP *port unreachable* or a TCP RST). In other words, the packet passes through the firewall, but the service does not report the port as open. | Received a response that is not a SYN‑ACK (for TCP) and not a timeout, indicating the packet got through. |

**Why the distinction matters**
- *Open* ports are potential attack vectors and must be examined for vulnerabilities.
- *Filtered* ports indicate that a firewall or packet‑filtering device is controlling access; the security posture depends on whether the filtering is intentional and correctly configured.
- *Unfiltered* ports show that traffic is allowed through the network perimeter but the service itself is not listening; this can be useful for confirming that no unintended filtering is blocking legitimate scans.

---

**Conclusion**
- *nmap* is a versatile scanning tool used for host discovery, port enumeration, service/version detection, OS fingerprinting, and scripted vulnerability assessment.
- Its state classifications **open**, **filtered**, and **unfiltered** describe whether a port is reachable and listening, blocked by filtering, or reachable but not listening, respectively. These definitions are essential for interpreting scan results and validating firewall configurations in a network‑security laboratory.
