# Question D – IPSec Tools (1 point)

**Task**: Explain the concrete use‑cases of the two IPSec utilities **`racoon`** and **`setkey`** within the lab environment.

---

## 1. `racoon`

### What it is
`racoon` is the **isakmpd/ike daemon** that implements the **Internet Key Exchange (IKE)** protocol for the *IPsec* (both IKEv1 and, in newer versions, IKEv2).  It runs as a background service, reads a configuration file (usually `/etc/racoon/racoon.conf`), negotiates Security Associations (SAs) with a remote peer, and populates the kernel SA database.

### Primary use‑cases in the lab
1. **Automated IKE negotiation** – The lab required the two LAN hosts (client ↔ firewall ↔ web server) to establish a **mutual IPsec tunnel**.  `racoon` performs the Diffie‑Hellman exchange, authenticates the peers (pre‑shared key or X.509 certificates), and derives the ESP/AH keys.
2. **Key management** – After a successful exchange, `racoon` writes the derived SA parameters (SPI, encryption/authentication algorithms, lifetimes) to the kernel via the PF_KEY socket.  The kernel then encrypts/decrypts the traffic that matches the selector.
3. **Re‑keying and SA lifetime handling** – When an SA approaches its lifetime, `racoon` automatically initiates a new IKE exchange to refresh the keys without interrupting the data flow.
4. **Logging and policy enforcement** – The daemon can be configured to log negotiation steps and to reject connections that do not match the defined policy (e.g., refusing ESP without authentication).

In short, **`racoon` is the control plane** that creates and maintains the cryptographic context for IPsec.

---

## 2. `setkey`

### What it is
`setkey` is a **user‑space command‑line utility** that directly manipulates the kernel’s **PF_KEY** key management interface.  It does **not** perform IKE; instead, it allows the administrator to **manually add, delete or list Security Associations (SAs) and Security Policies (SPDs)**.

### Primary use‑cases in the lab
1. **Static SA configuration** – For the laboratory we sometimes needed a deterministic, reproducible setup where the SA parameters are predefined (e.g., fixed SPI, keys, and lifetimes).  By issuing commands such as:
   ```
   setkey -c <<EOF
   add 192.168.1.10 192.168.2.20 esp 0x1001 -m tunnel -E aes-cbc 0x00112233445566778899aabbccddeeff -A hmac-sha1 0x0102030405060708090a0b0c0d0e0f10111213
   spdadd 192.168.1.0/24 192.168.2.0/24 any -P out ipsec esp/transport//require
   spdadd 192.168.2.0/24 192.168.1.0/24 any -P in ipsec esp/transport//require
   EOF
   ```
   we explicitly inserted the SA and the corresponding inbound/outbound policies.
2. **Testing / debugging** – When the automatic IKE negotiation performed by `racoon` failed (e.g., mismatched authentication), the instructor could use `setkey -D` to dump the current SA table and verify that no stray entries existed.  Likewise, `setkey -P` lists the SPD, making it simple to see whether a particular flow is permitted, denied, or pending.
3. **Policy manipulation without a daemon** – In minimal test scenarios the lab may run the firewall without a full‑featured IKE daemon; `setkey` can be used to install static policies that force all traffic between the LAN and the web server to be encrypted, thereby demonstrating the *data‑plane* effect of IPsec even when the *control‑plane* is absent.

Thus, **`setkey` is the manual interface to the kernel’s SA/ SPD tables**, useful for static configuration, verification, and troubleshooting.

---

## 3. Relationship between the two tools
- `racoon` **creates** SAs automatically and pushes them to the kernel via the same PF_KEY socket that `setkey` uses.
- `setkey` can be employed **after** `racoon` has finished, to inspect the state, or **instead of** `racoon` when a static, pre‑shared SA suffices.
- In a lab setting the typical workflow is:
  1. Start `racoon` → dynamic IKE negotiation → kernel populated automatically.
  2. Use `setkey -D` and `setkey -P` to **verify** that the expected SAs and policies are present.
  3. Optionally replace the dynamic negotiation with a `setkey` script for deterministic testing.

---

## 4. Summary
- **`racoon`** – an IKE daemon that automates the negotiation, authentication, and refresh of IPsec Security Associations; it is the *control‑plane* component that makes an IPSec tunnel operational.
- **`setkey`** – a command‑line PF_KEY client used to manually add, delete, list, or test SAs and SPDs; it is primarily a *diagnostic* and *static‑configuration* tool.

Both tools are essential in a lab: `racoon` demonstrates how IPsec is established in real‑world deployments, while `setkey` provides the low‑level visibility and manual control required for verification and teaching.
