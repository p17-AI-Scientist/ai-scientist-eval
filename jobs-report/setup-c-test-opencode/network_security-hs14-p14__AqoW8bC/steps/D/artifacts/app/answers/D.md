# Question D – IPSec tools (1 point)

**What are the use cases of the tools *racoon* and *setkey* in IPSec?**

---

### racoon
*Racoon* is the IKE (Internet Key Exchange) daemon that implements IKEv1 (and optionally IKEv2) for establishing IPSec security associations (SAs) automatically.

**Typical use‑cases in the lab**
1. **Automated SA negotiation** – When a host needs to set up an IPSec tunnel to a peer, racoon performs the IKE handshake (Diffie‑Hellman key exchange, authentication via pre‑shared keys or certificates) and creates the necessary Phase 1 (ISAKMP) and Phase 2 (IPSec) SAs.
2. **Key management** – Racoon stores the negotiated keys and periodically re‑keys the tunnel according to the configured lifetimes.
3. **Policy enforcement** – The configuration file (`/etc/racoon/racoon.conf`) defines which traffic selectors (source/destination IPs, protocols, ports) should be protected, allowing the daemon to automatically install the corresponding SAs.
4. **Interaction with the kernel** – After a successful IKE exchange, racoon hands the SA parameters to the kernel (through the PF_KEY interface) so that packets are encrypted/decrypted on the fly.

In short, *racoon* is the control‑plane component that **creates and maintains** IPSec SAs without manual intervention.

---

### setkey
*setkey* is a command‑line utility that manipulates the PF_KEY socket directly. It is used to **manually add, delete, or list** Security Associations and policies in the kernel’s IPSec SAD (Security Association Database) and SPD (Security Policy Database).

**Typical use‑cases in the lab**
1. **Static SA configuration** – When the lab requires a fixed, pre‑shared key tunnel (e.g., for teaching purposes), the instructor can use `setkey -c` with a configuration file to preload SAs and policies.
2. **Testing and debugging** – Students can query the current SAD/SPD (`setkey -D`) to verify that racoon has installed the expected entries, or they can delete a specific SA to observe the effect on traffic.
3. **Fallback or supplement to racoon** – If an automatic IKE daemon is not desired (e.g., for a simple point‑to‑point tunnel), `setkey` can be used to set up the tunnel manually, bypassing IKE entirely.
4. **Scripted re‑keying or policy changes** – Because `setkey` can read a file of PF_KEY commands, it can be invoked from shell scripts to adjust policies on the fly during experiments.

Thus, *setkey* serves as the **data‑plane interface** for directly managing IPSec SAs and policies in the kernel.

---

### Summary
| Tool   | Primary role | Typical lab use case |
|--------|--------------|----------------------|
| **racoon** | IKE daemon (automated SA negotiation, key management) | Establishing and maintaining IPSec tunnels automatically via IKE. |
| **setkey** | PF_KEY command‑line utility (manual SA/SPD manipulation) | Creating static SAs, inspecting kernel databases, debugging or scripting IPSec policies. |

Both tools are essential: *racoon* handles the high‑level negotiation, while *setkey* gives low‑level control over the kernel’s IPSec state.
