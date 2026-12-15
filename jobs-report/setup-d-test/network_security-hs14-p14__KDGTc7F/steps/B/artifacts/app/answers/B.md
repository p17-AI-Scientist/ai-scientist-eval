# Answer to Question B

**Tool:** `nmap` (Network Mapper)

**Purpose**

`nmap` is a widely‑used open‑source utility for network discovery and security auditing.  It allows a user to:
1. **Enumerate hosts** on a network (determine which IP addresses are alive).
2. **Probe ports** on those hosts to discover which services are listening.
3. **Identify the operating system** and other characteristics of the target devices.
4. **Detect security‑relevant information** such as firewall rules and packet‑filtering behaviour.

In short, `nmap` is used to map a network’s topology and to assess the security posture of the hosts it discovers.

---

## Port‑state semantics

When `nmap` scans a TCP or UDP port, it classifies the result into one of several *states*.  The three states asked about are **open**, **filtered**, and **unfiltered**.  Their meanings are derived from the way the target host (or any intervening firewall) responds to the probe packets.

| State | Definition | How `nmap` infers the state |
|-------|------------|-----------------------------|
| **open** | The port is reachable and an application on the target is listening for connections on that port. | `nmap` receives a **SYN‑ACK** (for a TCP SYN scan) or a **response packet** indicating that the service accepted the probe. |
| **filtered** | The port is protected by a firewall, packet‑filter, or other network device that blocks the probe, and `nmap` cannot determine whether the port is actually open or closed. | No response is received, *or* an **ICMP "destination unreachable – communication administratively prohibited"** message is returned. The lack of a definitive reply leads `nmap` to label the port *filtered*. |
| **unfiltered** | The port is reachable (i.e., not blocked by a firewall), but `nmap` cannot determine whether it is open or closed because the target does not respond in a way that reveals the state. | `nmap` receives **no response** (as with a TCP ACK or UDP scan) *and* the packet is **not** being dropped by a firewall; the absence of a filtering indication tells `nmap` the port is *unfiltered*. |

### Reasoning behind the classifications

* **Open** – A positive acknowledgment from the service (e.g., TCP SYN‑ACK) proves the service is listening. This is the most reliable indicator.
* **Filtered** – When a firewall silently drops packets, the scanner sees a timeout. If an ICMP *administratively prohibited* message is received, the firewall explicitly informs the scanner that it is filtering, hence the *filtered* label.
* **Unfiltered** – The probe reaches the host (the firewall does not block it), but the host does not reply in a way that differentiates *open* from *closed*. For example, a TCP ACK scan sends an ACK packet; a closed port will reply with RST, while a filtered port yields no reply. If the reply is RST, the port would be *closed*; if there is no reply, `nmap` can only state that the packet was **not filtered**, thus *unfiltered*.

---

**Summary**

- `nmap` is a network scanning tool used for host discovery, port enumeration, service detection, OS fingerprinting, and security auditing.
- **Open** → service listening; probe receives a positive response.
- **Filtered** → firewall or filter blocks the probe; no definitive answer about the service.
- **Unfiltered** → probe passes through the network, but the target does not give enough information to classify the port as open or closed.

These definitions allow security analysts to infer the presence and configuration of firewalls as well as which services are exposed on a target network.
