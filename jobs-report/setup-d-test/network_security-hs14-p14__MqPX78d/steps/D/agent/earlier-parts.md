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

```bash
iptables -A FORWARD -p tcp --dport 23 -d A.B.C.D -j DROP
```

### Explanation:
- `-A FORWARD`: Appends the rule to the `FORWARD` chain, which is used for packets being routed through the firewall.
- `-p tcp`: Specifies the protocol as TCP.
- `--dport 23`: Specifies the destination port as 23 (Telnet).
- `-d A.B.C.D`: Specifies the destination IP address as `A.B.C.D`.
- `-j DROP`: Specifies the target action as `DROP`, which discards the packets matching the rule.

This rule ensures that any TCP packets destined for port 23 on the web server with IP `A.B.C.D` are dropped by the firewall, preventing them from reaching the web server.
