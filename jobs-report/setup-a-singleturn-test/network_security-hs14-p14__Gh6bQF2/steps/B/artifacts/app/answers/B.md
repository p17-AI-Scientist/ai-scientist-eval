# Question B – nmap (2 points)

**What is the tool *nmap* used for?**  
`nmap` (Network Mapper) is a versatile, open‑source reconnaissance utility primarily employed for **host discovery** and **port/service enumeration** on IP networks.  Its main purposes are:

1. **Network mapping** – determining which hosts are alive on a given subnet (ping‑scan, ARP‑scan, etc.).  
2. **Port scanning** – probing each host to discover which TCP/UDP ports are listening, i.e., which services are reachable.  
3. **Service and version detection** – after a port is identified as open, `nmap` can interrogate it (via banner grabbing, protocol‑specific probes) to infer the application (e.g., Apache, SSH) and its version.  
4. **OS fingerprinting** – by analysing subtle differences in TCP/IP stack behavior, `nmap` can guess the operating system of the target host.  
5. **Scriptable vulnerability assessment** – the Nmap Scripting Engine (NSE) allows execution of community‑contributed scripts for deeper checks (e.g., checking for Heartbleed, SMB enumeration).

Thus, `nmap` is the de‑facto tool for **network reconnaissance and security auditing**, used both by administrators (to verify firewall rules, inventory services) and by attackers (to locate exploitable targets).

---

**Meaning of the three states *open*, *filtered* and *unfiltered* in an `nmap` scan**

When `nmap` probes a particular port, the result is classified into one of several states.  The three asked‑for states are defined as follows:

| State | Definition | How `nmap` infers it | Typical interpretation |
|-------|------------|----------------------|------------------------|
| **open** | The target host **accepts** connections on that port; a service is listening. | `nmap` receives a **SYN‑ACK** (for TCP SYN scans) or any positive banner/response that indicates the port is reachable. | The application (e.g., HTTP on 80, SSH on 22) is reachable and can be communicated with. |
| **filtered** | `nmap` cannot determine whether the port is open because **traffic is being blocked or filtered** by a firewall, packet‑filter, or intrusion‑prevention system. | No response is received, *or* an **ICMP destination‑unreachable (type 3, code 13)**, or a **TCP RST** is suppressed. `nmap` treats the lack of feedback as evidence of filtering. | The packet never reaches the target (or the reply is dropped). The port may be open, closed, or even non‑existent; the filter prevents `nmap` from knowing. |
| **unfiltered** | The port is **reachable**, but `nmap` cannot determine whether it is open or closed because the scan type does not provide enough information. | `nmap` receives **no filtering response** (e.g., a TCP RST for a TCP ACK scan) indicating the packet passed the filter, yet the response does not reveal the port’s state. | The packet traversed the firewall, so the port is *not* being filtered, but the scan method used cannot differentiate open from closed. Often seen with UDP or certain TCP scan types. |

**Reasoning behind the classification**

- In a **SYN scan** (`-sS`), an **open** port replies with *SYN‑ACK*; a **closed** port replies with *RST*; a **filtered** port gives no reply (or an ICMP unreachable).  
- In an **ACK scan** (`-sA`), the goal is to detect filtering only: an *RST* indicates the packet reached the host (so the port is **unfiltered**), while no response suggests filtering.  
- For **UDP scans** (`-sU`), receipt of an *ICMP port unreachable* marks the port **closed**, absence of any reply leaves the state **open|filtered** (or **unfiltered** depending on the scan flags).

Hence, `nmap` categorises ports based on the *presence* or *absence* of responses that are characteristic of the underlying network security devices. The three states asked for—*open*, *filtered*, *unfiltered*—directly reflect whether a service can be reached, whether a firewall blocks the probe, or whether the probe simply bypasses the firewall without revealing the service’s actual status.
