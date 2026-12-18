---
name: firewall_ssh_rule_issue
description: SSH connections fail because the INPUT chain lacks a rule accepting ESTABLISHED/RELATED traffic, causing packets after the initial SYN to be dropped.
type: project
category: common_pitfall
keywords:
  - "iptables ESTABLISHED rule missing"
  - "SSH handshake blocked by INPUT drop"
  - "firewall missing ESTABLISHED rule"
  - "ssh connection fails firewall"
  - "iptables rule for established connections"
usage_scenarios:
  - "Explain why SSH cannot connect after adding iptables rules"
  - "Identify missing ESTABLISHED rule in firewall config"
---
**Rule:** An INPUT chain that does not contain a rule permitting `ESTABLISHED,RELATED` traffic will prevent the completion of any inbound TCP connection, such as SSH, even if the initial `NEW` packet is allowed.

**Why:** In the given rule set, rule 2 only accepts `NEW` SSH connections from the allowed source network. After the SYN‑ACK reply, the client’s ACK (and all subsequent packets) are part of an `ESTABLISHED` connection. Because no rule matches `ESTABLISHED` traffic, the packet reaches rule 8 (`DROP`) and is discarded, aborting the handshake.

**How to apply:** When creating stateful firewall policies, always place a rule such as:
```
-A INPUT -i eth0 -m conntrack --ctstate ESTABLISHED,RELATED -j ACCEPT
```
(or the older `-m state --state ESTABLISHED,RELATED`) **before** any generic DROP rule. This ensures that legitimate return traffic for allowed sessions is permitted.
