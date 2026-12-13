## B – Purpose of **nmap** and the meaning of the states **open**, **filtered** and **unfiltered**

### 1. What is nmap used for?

**Nmap (Network Mapper)** is a free, open‑source security scanner that implements a collection of probing techniques to discover hosts and services on a TCP/IP network.  
Its primary uses in a security‑oriented context are:

| Use case | Reasoning |
|----------|-----------|
| **Host discovery** ( “ping sweep” ) | Determines which IP addresses on a network segment are active (respond to ICMP, TCP, or ARP probes). |
| **Port‑service enumeration** | Sends crafted packets to each TCP/UDP port of a target host and analyses the responses to infer whether a port is listening for a service. |
| **Version detection** | After a port is identified as **open**, nmap can send additional probes to fingerprint the exact application (e.g., `Apache 2.4.57`). |
| **OS fingerprinting** | By examining subtle differences in TCP/IP stack behaviour (TTL, window size, TCP options), nmap can guess the operating system of the remote host. |
| **Scriptable vulnerability scanning** (NSE – Nmap Scripting Engine) | A library of over 600 scripts enables automated checks for known vulnerabilities, misconfigurations, or policy violations. |
| **Network inventory / mapping** | Produces a concise map of which hosts provide which services, useful for network documentation and for planning penetration tests. |

In short, nmap is a **probing‑and‑analysis** tool that converts the *binary* behaviour of network stacks into human‑readable information about **reachability** and **service availability**.

---

### 2. Meaning of the port states **open**, **filtered** and **unfiltered**

When nmap scans a particular port, it records the *observable* response (or lack thereof) and classifies the port into one of several states. The three states asked for are defined as follows.

| State | Definition | Typical response(s) observed by nmap | What the state tells the analyst |
|-------|------------|---------------------------------------|---------------------------------|
| **open** | A process on the target host is **actively listening** on the probed port and is willing to accept connections. | The target replies with a **SYN‑ACK** (for a TCP SYN scan) or a **UDP reply / ICMP port‑unreachable** (for UDP scans) that indicates the port is reachable. | The service is reachable; further enumeration (version detection, NSE scripts) can be performed. |
| **filtered** | Nmap cannot determine whether the port is open because **packet filtering** (firewall, packet‑filtering router, IDS) blocks the probes. | The probe **receives no response** (timeout) **or** an **ICMP “Destination unreachable – communication administratively prohibited”** message. | The presence of a filtering device is inferred, but the actual status (open/closed) behind the filter remains unknown. |
| **unfiltered** | The probe reaches the target **without being blocked**, but the target **does not indicate** that an application is listening. | Nmap receives a **response that indicates reachability but not openness**, e.g., a **RST** for a TCP SYN scan (the host is reachable, but the port is closed) or an **ICMP port‑unreachable** for a UDP scan. | The port is **reachable** (no firewall in the way), but the service is **not listening**; the port is effectively closed but not filtered. |

#### How nmap derives these classifications (rigorous reasoning)

1. **Probe dispatch** – For a TCP SYN scan (`-sS`), nmap sends a single SYN packet to the target port.
2. **Observed reply** –  
   - **SYN‑ACK** → the three‑way handshake could proceed → **open**.  
   - **RST** → the host acknowledges the packet but indicates no listener → **closed** (not asked, but serves as a reference).  
   - **No reply** (timeout) → either the packet was dropped by a firewall or the host is silently ignoring the request → **filtered**.  
   - **ICMP “administratively prohibited”** → explicit firewall block → **filtered**.
3. For a **UDP scan** (`-sU`), the logic is analogous: an **ICMP port‑unreachable** → **closed**, **no reply** → **filtered**, **any other UDP reply** (or a **SYN‑ACK** when the service happens to be TCP‑based) → **open**.  
4. When a scan method deliberately bypasses the **SYN‑ACK / RST** distinction (e.g., a **NULL**, **FIN**, or **XMAS** scan), the same reasoning applies: if the host returns **no response**, nmap labels the port **filtered**; if it returns **RST**, the port is **closed**; if it returns **any other TCP packet**, the port is treated as **open|filtered** (a fourth state).  

Thus, **open**, **filtered** and **unfiltered** are mutually exclusive logical conclusions drawn from the *presence* or *absence* of responses that are characteristic of firewalls and of the TCP/IP stack of the target host.

### 3. Summary

- **nmap** is a versatile network discovery and security‑assessment tool that probes hosts, enumerates services, and can infer OS and vulnerability information.
- The **open** state indicates a reachable service that is listening on the port.
- The **filtered** state indicates that a firewall or similar device is preventing nmap from learning the true status of the port.
- The **unfiltered** state shows that the probe reached the host (no firewall interference) but the host replied that no service is listening on that port.

These definitions are essential for interpreting nmap scan output during a penetration test or a security audit.
