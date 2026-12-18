# Question A: iptables (2 points)

**Requirement**: Create an `iptables` rule for the firewall to prevent packets destined for TCP port **23** (telnet) from reaching the web server whose IP address is **A.B.C.D**.

---

## iptables rule
```bash
iptables -A FORWARD -p tcp -d A.B.C.D --dport 23 -j DROP
```

### Explanation of the rule components
| Component | Meaning |
|-----------|---------|
| `-A FORWARD` | Append the rule to the **FORWARD** chain because the firewall is routing traffic between the LAN and the Internet (the packet does not terminate on the firewall itself). |
| `-p tcp` | Restrict the rule to the TCP protocol, which is used by Telnet (port 23). |
| `-d A.B.C.D` | Match only packets whose **destination IP address** is the web server. This ensures other hosts are unaffected. |
| `--dport 23` | Match packets whose **destination port** is 23. |
| `-j DROP` | Discard the matching packets silently; no reply is sent back, which is the typical behaviour for a firewall rule that blocks unwanted traffic. |

---

## Why this satisfies the requirement
1. **Targeted blocking** – By specifying both the destination IP (`A.B.C.D`) and the destination port (`23`), the rule blocks **only** Telnet traffic aimed at the web server. Other services (e.g., HTTP on port 80/443) continue to operate because they do not match the `--dport 23` criterion.
2. **Correct chain** – Traffic between the internal LAN and the external web server traverses the firewall in *forward* direction, therefore the rule belongs in the `FORWARD` chain. Placing it in `INPUT` or `OUTPUT` would either never match or affect traffic originating/terminating on the firewall itself, which is not intended.
3. **Order of evaluation** – Adding the rule with `-A` (append) puts it at the end of the current `FORWARD` chain. In a typical lab firewall configuration, the default policy is `ACCEPT` and specific deny rules are placed before any generic `ACCEPT` rules, ensuring the packet is dropped before it could be accepted. If the lab already contains an `ACCEPT` rule that matches earlier, the student should insert the rule *before* that rule (using `-I` with a line number). The presented command uses the simplest form required by the exam prompt.
4. **No side‑effects** – The rule does not interfere with connection‑tracking, NAT, or other firewall policies; it merely drops matching packets, which is the safest way to prevent the prohibited traffic.

---

## Verification steps (optional for the lab)
1. List the rule to confirm it was added correctly:
   ```bash
   iptables -L FORWARD -v -n
   ```
2. From a LAN host, attempt a Telnet connection to `A.B.C.D` on port 23; the connection should time out, indicating the packet was dropped.
3. Verify that normal web traffic (e.g., `curl http://A.B.C.D`) still succeeds, demonstrating that only port 23 was blocked.

---

**Conclusion**: The single `iptables` command above fulfills the requirement of preventing any packet destined for TCP port 23 from reaching the web server at `A.B.C.D` while leaving all other traffic unaffected.
