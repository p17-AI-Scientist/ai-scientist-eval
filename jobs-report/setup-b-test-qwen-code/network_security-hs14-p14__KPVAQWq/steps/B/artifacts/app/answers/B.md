# Question B: nmap

## What is nmap used for?

**nmap** (Network Mapper) is a free, open-source tool used for **network discovery** and **security auditing**. Its primary purposes include:

1. **Host discovery** — identifying which hosts are available on a network, their IP addresses, and whether they are online or offline. This is done using techniques such as ICMP echo requests (ping), TCP SYN packets to common ports, TCP ACK packets, and ICMP timestamp requests.

2. **Port scanning** — determining which ports on a target host are open, which services are running on those ports, and gathering version information about those services. Common scan types include TCP SYN scan (`-sS`), TCP connect scan (`-sT`), UDP scan (`-sU`), and scan of commonly used ports (`-F`).

3. **Service and version detection** — analyzing the responses from open ports to determine the application protocol (e.g., HTTP, SSH, FTP) and often the exact software version running on the target.

4. **Operating system detection** — using TCP/IP stack fingerprinting (analyzing differences in how different operating systems handle TCP handshake, TTL values, window sizes, and other IP header fields) to infer the target's operating system.

5. **Vulnerability detection** — through its NSE (Nmap Scripting Engine), nmap can run scripts that probe for specific vulnerabilities, perform brute-force attacks, or gather additional information.

6. **Network mapping and auditing** — documenting the layout of a network, verifying firewall rules, and auditing security configurations.

## Meaning of the three states: open, filtered, and unfiltered

When nmap scans a port, each port is classified into one of several states. The three states in question are:

### 1. `open`

A port is in the **open** state when an application on the target host is actively **accepting connections or datagrams** on that port.

- For a **TCP** scan: the host responded with a **SYN-ACK** (for a TCP SYN scan) or a **full TCP connection was established** (for a connect scan). This confirms that a service is listening and ready to communicate.
- For a **UDP** scan: the host responded with a **UDP packet** (e.g., an ICMP port unreachable message is *not* returned, or a valid UDP response is received).

An open port means a service is reachable and functional. It represents a potential entry point for both legitimate users and attackers.

### 2. `filtered`

A port is in the **filtered** state when nmap **cannot determine whether the port is open** because **packets are being dropped** without any response. This typically indicates the presence of a **firewall, packet filter, or router** that is silently discarding the probe packets.

- No response is received: the SYN probe receives no SYN-ACK, no RST, and no ICMP unreachable message (for TCP scans).
- The probe may be retransmitted multiple times before nmap gives up and concludes the port is filtered.

A filtered state means nmap cannot determine if a service exists behind the filter. It reflects the presence of security controls (firewall rules) that block probing traffic. This state is common when scanning hosts protected by firewalls or when traversing untrusted network segments.

### 3. `unfiltered`

A port is in the **unfiltered** state when nmap determines that the port is **accessible** (i.e., it can be reached), but **cannot determine whether the port is open or closed**.

- This state is primarily returned by **TCP ACK scans** (`-sA`). An ACK scan does not establish a connection; it sends an ACK probe to gauge whether a firewall is stateful or stateless.
- If the probe receives **no response**, the port is considered filtered (a firewall is dropping it).
- If the probe receives a **RST** response, the port is **unfiltered** (the firewall allows the probe through).
- If the probe receives a **SYN-ACK**, the port is also unfiltered (indicating a stateless firewall that does not track connection state).

The unfiltered state does **not** tell us whether a service is listening. It only tells us that the port is not blocked by a firewall and that further scans (e.g., a SYN scan from a trusted perspective) would be needed to determine if it is actually open.

## Summary table

| State       | Meaning                                                                 | How it is determined                              |
|-------------|-------------------------------------------------------------------------|---------------------------------------------------|
| **open**    | A service is accepting connections on this port.                        | SYN-ACK received (TCP) or valid response (UDP).   |
| **filtered**| Packets are being dropped; state cannot be determined.                  | No response to probes (firewall blocking).        |
| **unfiltered**| The port is accessible but its open/closed status is undetermined.     | RST or SYN-ACK received in an ACK scan.           |
