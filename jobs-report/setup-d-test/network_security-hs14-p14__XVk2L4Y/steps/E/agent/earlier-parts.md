# Earlier parts of this exam question

This question has earlier parts, already answered. The parts below were judged relevant to the part you are answering now. Each gives that part's question and the answer that was submitted for it. The problem setup they establish applies to your part too. Earlier parts not shown were judged irrelevant; do not assume they did not exist.

## Earlier part 1

You are taking a written university "Network Security" exam.

# Topic: Lab (8 points)

## Problem context

The questions of this task are about the lab of the course. In the lab, a Linux firewall connects a LAN with client hosts to a web server. The students configured the firewall, scanned hosts, attacked the firewall from a host on the same LAN, set up IPSec connections and secured a web application.

## Question A: iptables (2 points)

Create an iptables rule for the firewall to prevent packets to port 23 from reaching the web server with IP: A.B.C.D.

## How to submit

Write your complete answer to `/app/answers/A.md` in Markdown (LaTeX or Unicode math is fine). Give rigorous reasoning for each claim, as in a written exam. Only this file is graded.


### Answer submitted for part 1

# Question A: iptables Rule

## Answer

```bash
iptables -A FORWARD -d A.B.C.D -p tcp --dport 23 -j DROP
```

## Reasoning

The firewall connects a LAN to a web server. Packets originating from client hosts on the LAN and destined for the web server at IP `A.B.C.D` pass through the firewall and are **forwarded** between the two network segments. Such packets traverse the `FORWARD` chain of the `filter` table in iptables, not the `INPUT` chain (which only applies to packets locally destined for the firewall itself).

To block Telnet traffic (port 23) from reaching the web server, the rule must:

1. **Chain:** `FORWARD` — because packets are being routed through the firewall.
2. **Destination IP:** `-d A.B.C.D` — to target only traffic destined for the web server.
3. **Protocol:** `-p tcp` — port 23 is the standard TCP port for Telnet.
4. **Destination port:** `--dport 23` — matches packets destined for port 23.
5. **Target:** `-j DROP` — silently discards matching packets, preventing them from ever reaching the web server.

### Why not other chains?

- **`INPUT`**: This chain processes packets whose destination is the firewall host itself. Since the web server is a separate host behind the firewall, these packets are forwarded, not locally delivered.
- **`OUTPUT`**: This chain is for packets generated locally by the firewall host.

### Alternative variants

- **`REJECT`** instead of `DROP` would send an ICMP port-unreachable message back to the sender. While this would also prevent the packets from reaching the web server, `DROP` is more standard for firewall hardening as it avoids leaking information about the blocked port.
