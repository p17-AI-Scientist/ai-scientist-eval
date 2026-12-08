The user wants me to answer Question B of a "Network Security" exam.
The question asks:
1.  What is the tool `nmap` used for?
2.  What is the meaning of its three states: `open`, `filtered`, and `unfiltered`?

I need to write the answer in Markdown format to `/app/answers/B.md`.
The answer needs rigorous reasoning and exam-style explanations.

**Part 1: What is nmap used for?**
*   Nmap stands for Network Mapper.
*   It's a security scanner.
*   Main uses:
    *   Host discovery (finding live hosts).
    *   Port scanning (determining open ports/services).
    *   Service version detection.
    *   OS fingerprinting.
    *   Vulnerability scanning (via NSE).
*   Context: It is the industry standard for network discovery and security auditing.

**Part 2: Meaning of states**
*   **Open**: The target is listening for connections on this port. A service application is ready to accept connections.
*   **Closed**: (Wait, the question asks for "filtered" and "unfiltered", not "closed" explicitly, though "closed" is a standard state. Let's double-check the prompt. Ah, the prompt asks for "open, filtered and unfiltered". I should focus on defining these three, but mentioning "closed" as the opposite of open provides context).
    *   *Correction*: Nmap states are typically Open, Closed, Filtered, Unfiltered, Open|Filtered, Closed|Filtered.
    *   The prompt specifically asks for the meaning of `open`, `filtered`, and `unfiltered`.
*   **Open**:
    *   Definition: The port is accepting connections.
    *   Mechanism: The port responded with a connection-accepted packet (TCP SYN-ACK) or a connection-refused packet (TCP RST) depending on the scan type.
*   **Filtered**:
    *   Definition: The port is filtered by a firewall, packet filter, or other network obstacle.
    *   Mechanism: Nmap cannot determine if the port is open or closed because it does not receive any response from the target. It drops packets or fails to get a reply within the timeout limit.
*   **Unfiltered**:
    *   Definition: The port is accessible, but Nmap does not know whether it is open or closed.
    *   Mechanism: This state is usually reached during a specific type of scan (like the `ACK` scan). The ACK probe is sent. If a RST is received, the port is unfiltered (meaning it's reachable, but the scan type can't distinguish open vs closed without further probing). If no response or an ICMP error is received, it's filtered.
    *   *Crucial distinction*: Filtered means the firewall blocks the probe. Unfiltered means the firewall allows the probe through, but the *result* of the probe doesn't tell us if a service is listening.

**Drafting the content:**

1.  **Introduction to Nmap**:
    *   Define it as a free, open-source utility for network discovery and security auditing.
    *   List capabilities: Host discovery, port scanning, service/version detection, OS detection, scriptable interaction (NSE).

2.  **Definitions of States**:
    *   **Open**: The target host has an application listening on this port and is accepting connections (or is configured to).
    *   **Filtered**: Nmap cannot conclusively determine the state because the packet is being dropped by a firewall or packet filter before it reaches the port. No response is received.
    *   **Unfiltered**: Nmap can reach the port via the firewall, but cannot determine if the port is open or closed with the current scan technique. It implies the firewall is not blocking the probe, but the probe technique itself doesn't verify the service status (often seen in `ACK` scans).

3.  **Rigorous Reasoning/Explanation**:
    *   Explain the interaction for "Open" (e.g., SYN scan receives SYN-ACK).
    *   Explain the interaction for "Filtered" (no response, timeout).
    *   Explain the interaction for "Unfiltered" (e.g., RST response in ACK scan proves reachability but not open/closed status).

**Formatting**:
*   Markdown file structure.
*   Clear headings or bold text for the answers.
*   Professional, academic tone.

**Refining the "Unfiltered" definition**:
Many people confuse "Unfiltered" and "Closed".
*   Closed: We know it's reachable, but no app is listening (usually RST received in a SYN scan).
*   Unfiltered: We know the *path* is open (firewall didn't block), but we don't know if an app is listening. This distinction is vital in exam questions. It usually occurs during an `ACK` scan.

Let's write the response.

**Content Check:**
*   Tool: Nmap (Network Mapper). Used for network discovery, security auditing, port scanning, service detection, OS fingerprinting.
*   Open: Port accepts connections.
*   Filtered: Firewall dropping packets; state unknown.
*   Unfiltered: Firewall allows packets; state unknown.

The prompt asks for "rigorous reasoning". I should explain *how* nmap determines these states to provide the reasoning.

**Plan:**
1.  Header: Usage of Nmap.
2.  Body: Detailed bullet points on usage (Host discovery, Port scanning, etc.).
3.  Header: Port States.
4.  Definitions for Open, Filtered, Unfiltered with technical context (packet interactions).

Let's generate the markdown.
```markdown
# Usage of nmap

**nmap** (short for Network Mapper) is a free and open-source utility for network discovery and security auditing. It is used by network administrators and security professionals to map out networks and identify potential vulnerabilities. Its primary functions include:

1.  **Host Discovery:** Identifying which hosts are up and reachable on a network.
2.  **Port Scanning:** Determining which ports on a target host are open, which services run on them, and their versions.
3.  **Service and Version Detection:** Probing open ports to identify the application service and version number running on them.
4.  **Operating System Detection:** Analyzing network stack fingerprints to determine the OS running on the target.
5.  **Vulnerability Scanning:** Utilizing the Nmap Scripting Engine (NSE) to automate tasks like detecting common vulnerabilities or performing advanced auditing.

# Meaning of nmap Port States

nmap classifies ports into different states based on the response (or lack thereof) received from the target host during a scan. The meanings of the three requested states are:

## 1. Open
A port is in the **open** state if an application on the target host is actively listening for connections or datagrams on this port. 
*   **Reasoning:** In a standard TCP SYN scan, nmap sends a TCP SYN packet. If the port is open, the target OS responds with a TCP SYN-ACK packet. This indicates that the service is available and ready to accept connections.

## 2. Filtered
A port is **filtered** if nmap cannot determine whether it is open or closed because a firewall, packet filter, or other network obstacle is dropping the packets before they reach the port.
*   **Reasoning:** In this scenario, nmap sends a probe packet, but receives no response (neither a SYN-ACK nor a RST) within the timeout period. This lack of response suggests that the packet was dropped by an intermediate security device (like a firewall) rather than being rejected by the host OS.

## 3. Unfiltered
A port is **unfiltered** if nmap can reach the port via a firewall, but cannot determine whether the port is open or closed.
*   **Reasoning:** This state is typically encountered during an `ACK` scan. In an `ACK` scan, nmap sends a packet with only the ACK flag set. If the firewall allows the packet through (unfiltered), the target host usually responds with a TCP RST packet (if no service is listening) or a window size of 0. While the RST response confirms that the path through the firewall is open, it does not prove that an application is listening. Therefore, nmap reports the state as "unfiltered" because the firewall rules allow the probe, but the scan technique cannot distinguish between an open port and a closed port.

(Note: While "Closed" is a distinct state where the port is reachable but no application is listening, "Unfiltered" specifically refers to the inability to make that distinction due to the constraints of the scan technique or firewall rules.)
```
This looks solid. I will output this content.
