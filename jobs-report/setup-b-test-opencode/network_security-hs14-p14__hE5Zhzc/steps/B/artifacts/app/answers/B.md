# Question B: nmap (2 points)

**What is Nmap?**

Nmap (Network Mapper) is a free, open‑source security scanner primarily used for:
1. **Host discovery** – determining which IP addresses on a network are live.
2. **Port scanning** – enumerating open, closed, or filtered TCP/UDP ports on a host.
3. **Service and version detection** – probing open ports to identify the application and its version.
4. **OS fingerprinting** – inferring the operating system and device type.
5. **Scriptable testing** – using the Nmap Scripting Engine (NSE) to automate vulnerability checks.

In a lab or penetration‑testing context, Nmap provides the attacker (or the administrator) with a *map* of reachable services, which is essential for planning subsequent exploits or for verifying firewall policies.

---

**Interpretation of the three probe states**

When Nmap sends a probe to a target port, the packet can elicit one of several responses. The most common high‑level classifications are **open**, **filtered**, and **unfiltered**. Their meanings are:

| State      | Definition | Typical cause of this state |
|------------|------------|------------------------------|
| **open**   | The target port is reachable **and** an application is actively listening on it. Nmap receives a response that unequivocally indicates the service is accepting connections (e.g., a TCP SYN‑ACK for a SYN scan). | The service is running and the firewall permits traffic to the port. |
| **filtered** | Nmap cannot determine whether the port is open because the probe is *blocked* by a firewall, packet‑filtering device, or intrusion‑prevention system. No response (or an ICMP *destination unreachable* message) is received, so the state remains ambiguous. | A packet‑filter rule drops the probe, or rate‑limits it, or an upstream device silently discards the traffic. |
| **unfiltered** | Nmap can reach the port, but it cannot determine whether the port is open or closed because the response received does not match the expected signatures for either state. The probe was **not** blocked, but the service did not give a clear open/closed reply. | The port is reachable (no firewall). The service may be using a non‑standard protocol, or the probe type (e.g., UDP) elicited no meaningful reply. |

**Reasoning behind the classifications**
- Nmap bases the *open* state on a *positive* acknowledgement (e.g., SYN‑ACK, banner data, etc.) that proves a listening daemon exists.
- *Filtered* relies on the **absence** of any reply that matches a known open/closed pattern; the lack of a reply is interpreted as interference by a filtering device.
- *Unfiltered* indicates that a reply was received, but it does not fit the known signatures for *open* or *closed*. Therefore the port is reachable, yet its exact status remains indeterminate.

These three categories allow analysts to infer the presence and configuration of firewalls and to prioritize further investigation of services that are reachable (*open* or *unfiltered*) versus those that are likely blocked (*filtered*).

---

### Summary
- **Nmap** is a versatile network discovery and security‑assessment tool.
- **Open** – service listening, reachable.
- **Filtered** – probe blocked by a firewall; status ambiguous.
- **Unfiltered** – probe reaches the host, but the response does not clearly indicate open or closed.

The above definitions are derived from the way Nmap interprets packet‑level feedback during its scanning process.
