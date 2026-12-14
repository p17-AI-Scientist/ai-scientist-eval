# Question B – nmap (2 points)

## What is *nmap* used for?
`nmap` (Network Mapper) is a widely‑used, open‑source security scanner that performs **active reconnaissance** of hosts and networks. Its primary purposes are:

1. **Host discovery** – determining which IP addresses in a given range are up and reachable.
2. **Port scanning** – enumerating which TCP/UDP ports on a host are listening, i.e. which services are potentially available.
3. **Service & version detection** – probing open ports to identify the application (e.g., Apache, MySQL) and its version.
4. **Operating‑system fingerprinting** – inferring the target’s OS based on subtle differences in TCP/IP stack behavior.
5. **Scripted vulnerability detection** – using the Nmap Scripting Engine (NSE) to run scripts that test for known weaknesses.

In a laboratory setting, `nmap` is typically employed to verify that the firewall rules you have configured behave as expected: you can scan the firewall from a LAN host and see which ports are reachable on the protected server.

---

## Meaning of the scan states *open*, *filtered* and *unfiltered*
When `nmap` performs a **TCP SYN scan** (the default `-sS`), each probed port is classified into one of several states. The three states requested in the question are defined as follows:

| State        | Definition & reasoning                                                                                                                   |
|--------------|-----------------------------------------------------------------------------------------------------------------------------------------------|
| **open**     | The target responded with a **SYN‑ACK** packet. This indicates that a process on the target is listening on the probed port and is willing to complete the TCP three‑way handshake. Therefore the port is considered *open*.
| **filtered** | `nmap` did **not receive any response** (no SYN‑ACK, no RST) or received an **ICMP error** that signals the packet was blocked by a firewall or packet‑filtering device. Because the lack of response can be caused by filtering, `nmap` cannot determine whether the port is open or closed; it therefore labels the state *filtered*.
| **unfiltered**| The target replied with a **RST** packet, meaning the port is reachable but there is no application listening on it. The packet reached the host, so the port is *not* being filtered, but it is closed; `nmap` reports this as *unfiltered* (i.e., reachable but not open). In some scan types (e.g., ACK scan) the terminology varies, but for a SYN scan the *unfiltered* label is used for reachable‑but‑closed ports.

### Why these distinctions matter
- **Open** ports are potential entry points for legitimate services or attackers.
- **Filtered** ports indicate that a firewall, ACL, or other security device is actively dropping or otherwise hiding the port, which is often a desired security posture.
- **Unfiltered** ports show that the firewall is allowing traffic through, but the service is not running; this can be useful for confirming that filtering rules are correctly applied while still exposing the fact that the host is reachable.

---

**Conclusion**: `nmap` is a reconnaissance and vulnerability‑assessment tool that classifies ports as *open* (service listening), *filtered* (blocked by a firewall, response hidden), or *unfiltered* (traffic reaches the host but no service is listening). These classifications help administrators evaluate the effectiveness of their firewall configurations, such as those set up in the lab.
