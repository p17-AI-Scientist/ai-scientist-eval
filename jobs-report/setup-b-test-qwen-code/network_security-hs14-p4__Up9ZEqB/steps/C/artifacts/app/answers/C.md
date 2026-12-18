# Question C – Why SSH from 129.132.254.12 fails

## Overview of the rules
| # | Rule description |
|---|------------------|
|1|Accept all traffic on the loopback interface (`lo`).|
|2|Accept **new** TCP connections on port 22 **only** from the source network `129.132.0.0/16`. |
|3|Accept TCP traffic to port 80 (HTTP).|
|4|Accept TCP traffic to port 443 (HTTPS).|
|5|Accept UDP packets **from** source port 53 (DNS replies).|
|6|Accept UDP packets to destination port 123 (NTP).|
|7|Accept all ICMP traffic.|
|8|Drop **all** other inbound traffic on `eth0`. |
|9|Accept all outbound traffic on `eth0`. |

## What happens when the administrator tries to SSH
1. **SYN packet (client → server)**
   - Source: `129.132.254.12` (belongs to `129.132.0.0/16`).
   - Destination port: 22.
   - Connection state: `NEW`.
   - Rule 2 matches (`-s 129.132.0.0/16`, `--dport 22`, `--state NEW`) → **ACCEPT**.
2. **SYN‑ACK packet (server → client)**
   - Outbound direction, rule 9 (`-A OUTPUT -i eth0 -j ACCEPT`) allows it → **ACCEPT**.
3. **ACK packet (client → server)** – this is part of the already‑established TCP session.
   - Direction: inbound.
   - Connection state: `ESTABLISHED` (not `NEW`).
   - No rule in the INPUT chain matches `ESTABLISHED` packets (the only rule that mentions a state is rule 2, which is limited to `NEW`).
   - Consequently the packet reaches rule 8, which drops **all** other inbound traffic.
   - The ACK, and all subsequent packets belonging to the SSH session, are therefore discarded.

## Core problem
The firewall is **stateless for inbound traffic**: it only permits new SSH connections from the allowed source network but does **not** permit packets belonging to an already‑established connection. A typical state‑ful firewall includes a rule such as:
```
-A INPUT -i eth0 -m conntrack --ctstate ESTABLISHED,RELATED -j ACCEPT
```
or, using the older syntax, `--state ESTABLISHED,RELATED`. Without this rule, the handshake cannot finish, and the SSH session cannot be established.

## Conclusion
Even though the source address `129.132.254.12` falls inside the permitted `129.132.0.0/16` range, the lack of an **INPUT rule for ESTABLISHED/RELATED traffic** causes the inbound SSH packets after the initial SYN to be dropped. Therefore the administrator cannot log in via SSH.
