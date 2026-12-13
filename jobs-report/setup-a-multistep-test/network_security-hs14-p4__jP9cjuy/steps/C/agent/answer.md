**C. Why SSH from 129.132.254.12 fails**

---  

### 1.  The relevant iptables rule  

```
2: -A INPUT -i eth0 -p tcp -s 129.132.0.0/16 --dport 22 --state NEW -j ACCEPT
```

* **Interface** – `eth0` (the only external interface).  
* **Protocol** – TCP.  
* **Source address** – any host in the network `129.132.0.0/16`.  
* **Destination port** – 22 (SSH).  
* **Connection‑state match** – `NEW` only.  

The client IP  **129.132.254.12** belongs to `129.132.0.0/16`, therefore the **first** packet of the TCP three‑way handshake (the SYN) satisfies rule 2 and is accepted.

### 2.  What happens after the first packet  

After the SYN is accepted, the kernel’s connection‑tracking subsystem creates a state entry for this flow:

| direction | expected state   |
|-----------|-----------------|
| client → server (subsequent packets) | **ESTABLISHED** |
| server → client                     | **ESTABLISHED** (allowed by rule 9, which accepts all outbound traffic) |

The iptables chain now evaluates **every later inbound packet** against the same INPUT chain. The first rule that could match them would be rule 2 again, but rule 2 contains `--state NEW`. Packets that belong to an already‑created connection are **not** in state `NEW`; they are in state `ESTABLISHED` (or possibly `RELATED`). Consequently they **do not match rule 2**.

### 3.  The DROP rule catches the rest  

The next applicable rule for inbound traffic on `eth0` is:

```
8: -A INPUT -i eth0 -j DROP
```

Since no earlier rule (1‑7) matches the ESTABLISHED packets, rule 8 is hit and the packets are dropped. The TCP handshake therefore never completes and the SSH session cannot be established.

### 4.  Missing rule for ESTABLISHED/RELATED traffic  

A typical stateful firewall includes a rule such as:

```bash
-A INPUT -m conntrack --ctstate ESTABLISHED,RELATED -j ACCEPT
```

(or `-m state --state ESTABLISHED,RELATED`). This rule must appear **before** the final DROP in order to let the returning packets of legitimate connections (SSH, HTTP, HTTPS, etc.) pass through.

### 5.  Summary  

* The administrator *does* allow **new** SSH connections from the desired source network (rule 2).  
* However, **subsequent packets** of that connection are in state **ESTABLISHED**, and there is **no INPUT rule** that accepts ESTABLISHED/RELATED traffic.  
* Consequently those packets hit the catch‑all `DROP` rule (8) and the SSH session fails.

**Fix:** insert a rule like  

```bash
-A INPUT -m conntrack --ctstate ESTABLISHED,RELATED -j ACCEPT
```

above rule 8 (typically after the loopback rule). After adding it, the SSH login from 129.132.254.12 will succeed.
