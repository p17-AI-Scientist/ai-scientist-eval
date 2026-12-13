# Question D: IPSec Tools (1 point)

**racoon**

- **Role**: `racoon` is the IKE (Internet Key Exchange) daemon supplied by the **IPsec-Tools** suite.  It implements the IKEv1 and (optionally) IKEv2 protocols that negotiate Security Associations (SAs) between two IPSec peers.
- **Use‑case in the lab**: The lab required the establishment of an IPSec tunnel between the LAN firewall and the remote web server.  `racoon` runs on each side, listens on UDP 500 (and optionally UDP 4500 for NAT‑Traversal), and performs the following steps:
  1. **Authentication exchange** – using pre‑shared keys or X.509 certificates as configured in `/etc/racoon/racoon.conf`.
  2. **Diffie‑Hellman key exchange** – generates a shared secret without transmitting it in the clear.
  3. **SA negotiation** – agrees on the encryption (e.g., AES‑256) and integrity algorithms (e.g., HMAC‑SHA1) and the lifetime of the SA.
  4. **Key material delivery** – after successful IKE negotiation, `racoon` passes the derived keys to the kernel via the **PF_KEY** interface.
- **Why it is needed**: Without `racoon`, the two endpoints would have no automated mechanism to create and refresh the cryptographic parameters required for ESP/AH traffic.  Manual key entry is error‑prone and does not provide re‑keying, so `racoon` is the standard daemon for dynamic, secure key management.

**setkey**

- **Role**: `setkey` is a user‑space command‑line utility that directly manipulates the kernel’s **PF_KEY** database.  It can add, delete, or display Security Associations (SAs) and Security Policies (SPs) that control how the IP stack processes inbound and outbound packets.
- **Use‑case in the lab**: After `racoon` negotiates an SA, it invokes `setkey` (usually implicitly via the PF_KEY socket) to install the SA into the kernel.  In a teaching environment the instructor may also call `setkey` manually to:
  1. **Pre‑load static SAs** – for demonstration of manual key configuration without IKE.
  2. **Inspect the current SA table** – using `setkey -D` to dump the kernel state and verify that the tunnel parameters match the expected values.
  3. **Flush or modify policies** – e.g., `setkey -F` to remove all entries before a new test, ensuring a clean start.
- **Why it is needed**: The Linux kernel does not expose the PF_KEY database directly to ordinary programs; `setkey` provides a controlled interface for administrators and daemons (such as `racoon`) to populate the kernel with the cryptographic keys and policy rules that enforce traffic flow through the IPSec tunnel.

---

### Summary
- **`racoon`** = IKE daemon; automates authentication, key exchange, and SA establishment between IPSec peers.
- **`setkey`** = PF_KEY manipulation tool; inserts, removes, and displays the SAs/SPs that the kernel uses to encrypt/decrypt traffic.  It is invoked by `racoon` or manually for testing/validation.

Both tools are complementary: `racoon` handles the high‑level protocol negotiation, while `setkey` effects the low‑level kernel configuration that actually secures the packets.
