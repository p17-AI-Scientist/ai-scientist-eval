# Question D: IPSec Tools

## Use Cases of `setkey` and `racoon` in IPSec

In the Linux IPSec stack (particularly the older X.509 / KLIPS-based implementation), **`setkey`** and **`racoon`** are two complementary tools that handle different layers of IPSec configuration and operation.

---

### 1. `setkey` — Static Configuration of the Kernel's IPSec Database

**`setkey`** is a command-line utility used to **manually configure** the two core databases maintained by the Linux kernel's IPSec subsystem:

#### a) **Security Policy Database (SPD)**

The SPD defines *which* traffic is subject to IPSec protection and *how* it should be treated. Each policy entry (rule) specifies:

- The **selector** — source and destination IP addresses, protocol, and port ranges.
- The **action** — what to do with matching traffic:
  - `bypass` — do not apply IPSec to this traffic.
  - `discard` — drop matching packets.
  - `protect` — require IPSec protection (encrypt and/or authenticate).
- The **direction** — `in`, `out`, or `forward`.

**Example:** A `setkey` policy that requires all traffic between two LANs to be ESP-encrypted:

```bash
spdadd A.B.C.D/E.F.G.H any -P out ipsec
  esp/transport//require;
```

#### b) **Security Association Database (SAD)**

The SAD holds the **actual Security Associations** — the cryptographic parameters that govern each individual IPSec tunnel or transport connection. Each SAD entry (SA) contains:

- The **Security Parameter Index (SPI)** — a unique 32-bit identifier for the SA.
- The **destination IP address** of the peer.
- The **IPSec protocol** — AH (Authentication Header) or ESP (Encapsulating Security Payload).
- The **mode** — `transport` or `tunnel`.
- **Cryptographic parameters** — encryption algorithm (e.g., AES-CBC), authentication algorithm (e.g., HMAC-SHA1), and the actual keys.
- **Lifetime** — byte or time limits after which the SA must be rekeyed.

**Example:** A `setkey` command that manually adds an ESP SA:

```bash
add A.B.C.D 0x12345678 esp
  -m tunnel -E aes-cbc 0xabcdef1234567890 -A hmac-sha1 0x9876543210fedcba;
```

#### When `setkey` is Used

- **Manual keying** — in environments where automated key exchange is not desired or possible.
- **Testing and debugging** — administrators can manually inject SAs and policies to verify the kernel's IPSec behavior.
- **Static tunnels** — for point-to-point links between fixed IPs where keys do not change frequently.
- **Complementing racoon** — `setkey` can add or dump SAD entries created by `racoon`, allowing inspection and manual overrides.

---

### 2. `racoon` — Dynamic IKE Key Exchange Daemon

**`racoon`** is the **IKE (Internet Key Exchange) daemon**. It automates the negotiation of IPSec Security Associations between peers, handling:

#### a) **IKE Negotiation (Phase 1 — ISAKMP/IKE SA establishment)**

- Authenticated key agreement using **Pre-Shared Keys (PSK)**, **RSA signatures**, or **certificate-based authentication**.
- Selection of the IKE encryption and hash algorithms (e.g., AES for encryption, SHA-1 for hashing).
- Establishment of a secure control channel (the **IKE SA**) that protects subsequent negotiations.
- Supports **Main Mode** (more secure, six messages) and **Aggressive Mode** (fewer messages, less secure).

#### b) **Quick Mode (Phase 2 — IPSec SA negotiation)**

- Negotiates the parameters of the actual data-bearing **IPSec SAs** — encryption algorithm, authentication algorithm, mode (tunnel/transport).
- Can use **PFS (Perfect Forward Secrecy)** by performing a new Diffie-Hellman key exchange to derive fresh encryption keys per SA.
- Determines the **lifetime** and other properties of the IPSec SA.

#### c) **Key Management and Maintenance**

- Automatically **rekeys** SAs before they expire, based on the lifetimes configured in the policy or negotiated between peers.
- Monitors SA status and can trigger re-connection if a peer goes unreachable.
- Maintains its own internal database of active SAs.

#### d) **Configuration**

- `racoon` reads its configuration from **`racoon.conf`**, which specifies:
  - Peer definitions (`remote` blocks with addresses and authentication methods).
  - Proposal definitions (acceptable DH groups, encryption algorithms, hash algorithms).
  - Log settings.

**Example snippet from `racoon.conf`:**

```bash
remote A.B.C.D {
    exchange_mode main, agressive;
    my_identifier address;
    peers_address E.F.G.H;
    initial_contact on;
    proposall {
        lifetime time 28800 seconds;
        encryption_algorithm aes;
        hash_algorithm sha1;
        authentication_method rsasig;
        dh_group modp1024;
    }
}
```

#### When `racoon` is Used

- **Dynamic environments** where peers frequently connect and disconnect (e.g., VPN clients).
- **Large-scale deployments** where manually configuring SAs on every peer would be impractical.
- **Scenarios requiring PFS and automatic rekeying** for enhanced security.
- **The lab context** — students used `racoon` to automatically negotiate IPSec tunnels between the LAN and the web server, simplifying what would otherwise require manual `setkey` commands on every connection.

---

## Summary: How They Work Together

| Aspect               | `setkey`                                        | `racoon`                                              |
|----------------------|--------------------------------------------------|--------------------------------------------------------|
| **Role**             | Static configuration of kernel IPSec databases  | Dynamic IKE key exchange daemon                        |
| **SPD**              | Creates and manages security policies           | Reads policies; triggers SA creation per policy        |
| **SAD**              | Manually adds/edits/deletes SAD entries         | Automatically creates and maintains SAD entries        |
| **Key exchange**     | Manual key entry only                            | Automated IKE negotiation (Phase 1 + Phase 2)          |
| **Rekeying**         | No (manual only)                                 | Automatic, based on SA lifetimes                       |
| **Configuration**    | CLI commands (scripted)                          | Configuration file (`racoon.conf`)                     |

In the lab, the typical workflow is:

1. **`setkey`** is used to install SPD policies that declare which traffic must be protected.
2. **`racoon`** detects policy matches, negotiates SAs with the peer via IKE, and creates the corresponding SAD entries in the kernel.
3. The kernel then automatically applies IPSec encryption/authentication to matching traffic, using the SAs maintained by both `setkey` (manually) and `racoon` (dynamically).
