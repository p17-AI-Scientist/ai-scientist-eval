# Question D: IPSec Tools (1 point)

**What are the use cases of the tools `racoon` and `setkey` in IPSec?**

---

## 1. `racoon`

- **Purpose** – `racoon` is the IKE (Internet Key Exchange) daemon that belongs to the *ipsec-tools* suite.  It implements **IKEv1** (and optionally IKEv2) and is responsible for negotiating the cryptographic parameters that will later be used by the kernel's IPSec stack.
- **Typical use‑cases**
  1. **Automatic SA establishment** – In a lab environment where two hosts (e.g., a client and the firewall, or the firewall and a remote IPSec gateway) need to set up security associations (SAs) dynamically, `racoon` runs in the background, listens on UDP/500 (and UDP/4500 for NAT‑Traversal), and performs the IKE handshake (phase 1 and phase 2).  The resulting SAs are installed in the kernel via the PF_KEY interface.
  2. **Key management with X.509 certificates or PSKs** – `racoon` can be configured to authenticate peers using pre‑shared keys, RSA/ECDSA certificates, or hybrid methods.  This is useful when the lab requires **mutual authentication** rather than static pre‑shared keys.
  3. **Re‑keying and lifetime control** – `racoon` automatically renews the SAs before they expire, which is important for long‑running tests (e.g., verifying that the firewall correctly tears down old SAs and creates new ones).
  4. **Integration with `ipsec-tools`** – The kernel‑mode part of IPSec (provided by the `klips` or `netkey` modules) does not perform the IKE exchange itself; it only handles the actual encapsulation/decapsulation.  `racoon` bridges the two, supplying the kernel with the necessary keys and SPI values.

> **Why `racoon` is needed in the lab** – The lab asks students to configure an IPSec tunnel between the firewall and a remote host.  Using `racoon` demonstrates the *standard* workflow of IKE‑based IPSec: start the daemon, let it negotiate, and then verify that traffic is encrypted/decrypted by the kernel.

---

## 2. `setkey`

- **Purpose** – `setkey` is a command‑line utility that manipulates the PF_KEY socket used by the kernel’s IPSec implementation.  It directly **adds, deletes, or lists** Security Associations (SAs) and Security Policy Database (SPD) entries.
- **Typical use‑cases**
  1. **Static (manual) keying** – When the lab wants to avoid the overhead of IKE, students can create SAs manually with a known PSK or pre‑shared key.  `setkey` is used to load those entries into the kernel, e.g.:
     ```
     setkey -c <<EOF
     add 10.0.0.1 192.168.0.2 esp 0x1001 -m transport -A hmac-md5 "0x0123456789abcdef"
     spdadd 10.0.0.0/24 192.168.0.0/24 any -P out ipsec esp/transport//require
     EOF
     ```
  2. **Testing and debugging** – By explicitly showing the current SA and SPD tables (`setkey -D`), students can verify that the kernel has accepted the parameters supplied by `racoon` or that a manual configuration is correct.
  3. **Policy experimentation** – `setkey` allows rapid changes to the security policy (e.g., switching from transport mode to tunnel mode, or changing the required authentication algorithm) without restarting a daemon.  This is valuable for lab tasks where the instructor asks to compare the behaviour of different policies.
  4. **Post‑mortem analysis** – After a failed IPSec connection, a student can dump the PF_KEY tables with `setkey -DP` to see why a packet was rejected (e.g., missing SA, mismatched SPI, or policy mismatch).

> **Why `setkey` is useful in the lab** – The lab may include a step where the student must **verify** that the firewall’s IPSec configuration matches the intended design, or must **manually establish** a tunnel for a short demonstration.  `setkey` provides a deterministic, scriptable way to do this without relying on the asynchronous IKE negotiation performed by `racoon`.

---

## 3. Relationship between the two tools

| Aspect               | `racoon`                              | `setkey`                                 |
|----------------------|---------------------------------------|------------------------------------------|
| **Automation**      | Automates IKE negotiation, re‑keying. | Manual, one‑shot insertion/deletion.    |
| **Scope**            | Handles whole IKE workflow (auth, DH, SA creation). | Directly edits kernel SA/SPD tables.   |
| **Typical usage**   | Long‑running daemon for dynamic tunnels. | Short‑term or debugging configurations. |
| **Interaction**      | Calls the PF_KEY socket internally to install SAs (the same interface `setkey` uses). | Uses the PF_KEY socket directly via the user.

In practice, a lab may start `racoon` to show the *standard* IKE‑based method, and later use `setkey` to confirm the resulting SAs or to create a static tunnel for comparison.

---

## Conclusion

- **`racoon`** – the IKE daemon used to negotiate IPSec SAs automatically, manage lifetimes, and authenticate peers.  It is employed when the lab requires a realistic, dynamic IPSec tunnel.
- **`setkey`** – a low‑level PF_KEY utility for manually configuring, inspecting, or debugging SAs and security policies.  It is used for static keying, troubleshooting, and policy experimentation.

Both tools serve complementary roles: `racoon` orchestrates the exchange of keys, while `setkey` provides direct control over the kernel’s IPSec tables.
