# Question B: nmap — Purpose and Port States

## What is nmap Used For?

**nmap** (**N**etwork **Map**) is an open-source, cross-platform tool used for **network discovery** and **security auditing**. It was originally designed by Gordon "Ly0n" Lyon and is widely used by network administrators, security professionals, and penetration testers. Its primary purposes include:

### 1. Host Discovery
Determining which hosts are available on a network, their hostnames, and their operating systems. This can be done through various techniques:
- **ICMP echo requests** (pings)
- **TCP SYN** packets to common ports
- **TCP ACK** packets
- **ARP requests** (on local networks)
- **ICMP timestamp and address mask requests**

### 2. Port Scanning
Identifying which **TCP and UDP ports** are open, closed, or filtered on a target host. nmap supports several scanning methods, including:
- **TCP SYN scan** (`-sS`, stealthy half-open scan — default)
- **TCP connect scan** (`-sT`)
- **UDP scan** (`-sU`)
- **ACK scan** (`-sA`) — used to map firewall rulesets
- **FIN, Xmas, and NULL scans** — used to detect non-RFC-compliant firewalls

### 3. Service and Version Detection
Once ports are found to be open, nmap can attempt to identify **what service** is running on those ports and its **version number** (e.g., Apache 2.4.49, OpenSSH 8.2p1). This is critical for assessing whether known vulnerabilities exist.

### 4. Operating System Detection
By analyzing TCP/IP stack fingerprinting — differences in TCP window size, TTL values, flag combinations, and other packet characteristics — nmap can guess the target's operating system.

### 5. Vulnerability Detection (NSE)
The **Nmap Scripting Engine (NSE)** allows users to write and execute scripts for advanced tasks such as detecting common vulnerabilities (e.g., heartbleed, MS17-010), automating attacks, gathering extra information, and performing more sophisticated security audits.

### Summary of Use Cases
- **Asset inventory**: What devices and services exist on the network?
- **Security auditing**: Are there unnecessary open ports or outdated software?
- **Penetration testing**: Identifying entry points for authorized attack simulations.
- **Network monitoring**: Regular scans to detect changes, unauthorized services, or new hosts.

---

## Meaning of the Three Port States

When nmap scans a port, it classifies it into one of several states. The three states asked about — **open**, **filtered**, and **unfiltered** — represent fundamentally different conditions:

### 1. `open`

A port is classified as **open** when an application on the target machine is actively **accepting connections** (or, for UDP, **accepting datagrams**) on that port.

- **For TCP**: nmap sends a probe (e.g., a TCP SYN packet). If the target responds with a **SYN-ACK**, the port is open. nmap then completes or aborts the handshake (a RST is sent to avoid completing the connection, in stealth scans).
- **For UDP**: If the target responds with a UDP packet (or an ICMP port unreachable message is *not* received), the port is considered open or potentially open.

**Implication**: A useful service is reachable. This is the most significant finding from a security perspective, as it indicates an actual running service that could be a target.

### 2. `filtered`

A port is classified as **filtered** when nmap **cannot determine whether the port is open** because **packet probes are being dropped** without any response. This typically indicates the presence of a **firewall, packet filter, or other network obstruction** that is silently discarding the probe.

- **Mechanism**: nmap sends a probe (e.g., TCP SYN) and receives **no response at all** — no SYN-ACK and no RST. After retransmissions and timeouts, the port is classified as filtered.
- **Typical causes**:
  - A stateless firewall rule that drops packets matching certain criteria.
  - An intrusion prevention system (IPS) blocking the scan.
  - A host-based firewall silently dropping traffic.

**Implication**: Something is blocking nmap's view of the port. The port *might* be open behind the filter, or it might be closed — but nmap cannot tell. This state provides information about **defensive infrastructure** (firewalls) in place.

### 3. `unfiltered`

A port is classified as **unfiltered** when nmap determines that the port is **accessible** — i.e., no firewall is blocking it — but **cannot determine whether the port is actually open or closed**.

- **Mechanism**: This state is primarily returned by an **ACK scan** (`-sA`). An ACK scan does not send a SYN to establish a connection; instead, it sends an ACK packet to see if a firewall blocks it. If the probe elicits a response (a RST, indicating the port is not blocked, or an ICMP error indicating the host is unreachable), the port is deemed **unfiltered** — reachable but its open/closed status is not determined.
- **Key distinction from `filtered`**: Unfiltered means the firewall is *not* blocking probes to this port. Filtered means the firewall *is* blocking them.
- **Key distinction from `open`**: Unfiltered means nmap could not determine the port's actual state. An open port has an application actively accepting connections. An unfiltered port's state is **undetermined** — it could be open or closed, but the path is not blocked.

**Implication**: This state is used primarily to **map firewall rulesets**. By scanning a range of ports with an ACK scan, an administrator can determine which ports a firewall permits through (unfiltered) versus which it blocks (filtered).

---

## Comparative Summary

| State | Meaning | Probe Response | Firewall? |
|---|---|---|---|
| **open** | Application is accepting connections | SYN-ACK (TCP) or UDP response | No / bypassed |
| **filtered** | Probes are being blocked | No response (dropped) | Yes, actively filtering |
| **unfiltered** | Probes are not blocked, but state is undetermined | RST or ICMP error reached nmap | No filtering on this port |

## How These States Relate in Practice

During a typical security assessment, these states work together to build a picture of the target:

1. **`open`** ports identify running services — the primary targets for exploitation or hardening.
2. **`filtered`** ports reveal the presence and configuration of firewalls, helping to identify potential bypass opportunities or overly restrictive (or overly permissive) rules.
3. **`unfiltered`** ports (from ACK scans) help map the firewall's rule set, complementing filtered results to understand which ports the firewall permits traffic to.

This triad of states is fundamental to understanding network security posture: open ports define the attack surface, while filtered and unfiltered states define the protective controls around it.
