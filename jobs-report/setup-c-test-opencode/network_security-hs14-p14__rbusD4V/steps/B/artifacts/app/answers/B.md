# Question B: nmap — Purpose and Port States

## What is nmap used for?

**nmap** (short for *Network Mapper*) is an open-source tool used for **network discovery** and **security auditing**. It was originally created by Gordon Lyon (Fyodor) and is widely regarded as the de facto standard in professional network reconnaissance. Its primary purposes include:

1. **Host discovery**: Identifying which hosts are up and reachable on a network, regardless of whether they respond to pings. This is achieved through various techniques such as ICMP echo requests, TCP SYN packets to port 443, TCP ACK packets, ICMP timestamp requests, and ARP requests on local networks.

2. **Port scanning**: Determining which TCP and UDP ports are open, closed, or filtered on target hosts. This reveals which network services are running and potentially exploitable.

3. **Service and version detection**: When combined with `-sV`, nmap sends carefully crafted probes to open ports to identify the application protocol, service name, and software version number — critical for identifying known vulnerabilities.

4. **Operating system detection**: Using `-O`, nmap analyses TCP/IP stack fingerprinting (e.g., initial TTL values, TCP window sizes, flag combinations, and options) to infer the target's operating system.

5. **Vulnerability scanning**: Through its scripting engine (NSE — *Nmap Scripting Engine*), nmap can run hundreds of scripts for tasks ranging from basic service enumeration to detecting known CVEs, performing default credential checks, and uncovering misconfigurations.

6. **Network auditing and mapping**: Generating network topology maps, tracking host and service changes over time, and supporting compliance and penetration-testing workflows.

In the context of the lab, students used nmap to scan hosts on the network — identifying live systems, open ports, and running services — which is a foundational reconnaissance step before any further security assessment or attack.

---

## Meaning of the three port states

When nmap scans a port, it classifies each port into one of three states:

### 1. Open

An **open** port is one where an application on the target host is actively listening and accepting connections (or, for UDP, responding to the probe). This means the port is reachable, and a service is available on it. For example, if nmap reports port 80 as open on a web server, it means the HTTP daemon is running and ready to serve requests.

**How nmap determines this**: During a SYN scan (`-sS`, the default), nmap sends a TCP SYN packet to the target port. If the target responds with a SYN-ACK, the port is classified as open. (nmap then sends a RST to complete the teardown without establishing a full connection, making the scan stealthier.)

### 2. Filtered

A **filtered** port is one where nmap cannot determine whether it is open or closed because a firewall, packet filter, or other network device is dropping the probe packets before they reach the target port. Nmap receives no response (or a specific rejection such as an ICMP "destination unreachable" or ICMP "administratively prohibited" message, which is treated as filtering).

This state means the port is **obscured from external view** — the attacker cannot confirm the existence or nature of any service behind the filter. Filtered ports are significant from a security standpoint: they indicate that network-level access controls are in place, but they also reveal that the scanner's probes are being intercepted.

**How nmap determines this**: nmap sends probes (SYN, ACK, or other) and, after multiple retransmission attempts, records no usable response. The port is marked filtered.

### 3. Unfiltered

An **unfiltered** port is one where nmap has determined that the port is *accessible* — i.e., a firewall or filter exists and can reach the port — but nmap does **not yet know** whether the port is open or closed. This means the firewall is not blocking the probe, but nmap has not received enough information to classify the port as open or closed.

The unfiltered state is most commonly encountered during an **ACK scan** (`-sA`). In an ACK scan, nmap sends a TCP ACK packet rather than a SYN. A port that responds with a SYN-ACK is open (the service is listening), but a port that responds with a RST is *unfiltered* — nmap knows the port is reachable (unlike the filtered case where no response is received), but it cannot tell whether a service is listening without performing a connect scan or SYN scan.

**How nmap determines this**: After an ACK scan, nmap classifies ports as:
- **open** — if a SYN-ACK is received (the port is open *and* unfiltered)
- **unfiltered** — if a RST is received (the port is reachable but open/closed status is unknown)
- **filtered** — if no response is received (the port is behind a filter)

---

### Summary table

| State | Meaning | Firewall blocking? | Open/closed known? |
|-------|---------|--------------------|---------------------|
| **Open** | Service is listening and accepting connections | No | Yes — open |
| **Filtered** | Packets dropped by firewall/filter; no response received | Yes | No |
| **Unfiltered** | Port is reachable (no blocking firewall), but service status unknown | No | No |
