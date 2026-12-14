# Question D: IPSec Tools — racoon and setkey

## Overview

**racoon** and **setkey** are two complementary command-line tools used to configure and manage **IPSec** (Internet Protocol Security) on Linux systems. Both are part of the **KAME IPSec stack**, which was originally developed at the University of California, Berkeley, and later adopted and extended by various Unix-like operating systems. Together, they enable the establishment of secure IPSec tunnels for encrypted and/or authenticated IP communication.

---

## setkey — Security Policy and SA Configuration

**setkey** is a command-line utility used to **directly configure the kernel's IPSec subsystem**. It interacts with the kernel's **Security Policy Database (SPD)** and **Security Association Database (SAD)** — two of the three core components of the IPSec architecture (the third being the Cryptographic API).

### Use Cases

### 1. Configuring the Security Policy Database (SPD)

The SPD defines **which traffic** should be protected by IPSec and **how** it should be protected. The SPD determines:

- **What traffic** is subject to IPSec processing (source/destination IP addresses, protocols, ports)
- **What security level** is required: `bypass`, `use`, `require`
  - **`bypass`**: Do not apply IPSec — let the traffic pass unmodified.
  - **`use`**: Apply IPSec if a matching Security Association (SA) is available; otherwise, allow the traffic in clear text (no error).
  - **`require`**: Enforce IPSec protection — if no matching SA exists, the packet is dropped and an error is generated.

**Example SPD configuration:**
```bash
setkey -f /etc/setkey.conf <<EOF
# Block all traffic between 192.168.1.0/24 and 10.0.0.0/24 unless protected by IPSec
spdadd 192.168.1.0/24 10.0.0.0/24 any -P out ipsec
  /esp/tunnel/192.168.1.1-10.0.0.1/require;
spdadd 10.0.0.0/24 192.168.1.0/24 any -P in ipsec
  /esp/tunnel/10.0.0.1-192.168.1.1/require;
EOF
```

### 2. Manually Adding Security Associations (SAs)

An **SA** defines **how** traffic is protected — the cryptographic algorithm, keys, SPI (Security Parameter Index), and mode (transport or tunnel). The SAD stores these SAs, and setkey can be used to populate it, primarily for **manual keying** (static/pre-shared keys).

**Example SA configuration:**
```bash
# Add an outbound SA (ESP in tunnel mode)
setkey -f /etc/setkey.conf <<EOF
# Outbound SA
add 192.168.1.1 10.0.0.1 esp 100
  spi 0x12345678
  auth-hmac-sha1 0xdeadbeef01234567890abcdef1234567
  enc-aes-cbc 0xabcdef0123456789abcdef01234567890123456789abcdef0123456789abcdef01;
# Inbound SA
add 10.0.0.1 192.168.1.1 esp 200
  spi 0x87654321
  auth-hmac-sha1 0xdeadbeef01234567890abcdef1234567
  enc-aes-cbc 0xabcdef0123456789abcdef01234567890123456789abcdef0123456789abcdef01;
EOF
```

### 3. Removing and Flushing SAs and SPDs

setkey can remove individual SAs or flush entire SA and SPD databases:
```bash
setkey -D          # Dump the SPD
setkey -Dd         # Dump the SAD
flush              # Flush all SAs
spdflush           # Flush all SPD entries
```

### Summary of setkey

| Aspect | Role |
|---|---|
| **Component it configures** | SPD and SAD (kernel-level) |
| **Keying method** | Manual/static keys only |
| **Automation** | None — all configuration is static |
| **Use case in the lab** | Setting up manual-key IPSec tunnels between known endpoints for testing |

---

## racoon — IKE Key Management Daemon

**racoon** is a **key management daemon** that implements the **Internet Key Exchange (IKE)** protocol (RFC 2409, and later RFC 4306 for IKEv2 support). IKE is responsible for **automatically negotiating, establishing, and managing IPSec Security Associations** between peers, including authentication and key exchange.

### Use Cases

### 1. Automating IPSec SA Negotiation

Unlike setkey, which requires manual configuration of SAs, racoon **automatically negotiates** SAs through the IKE protocol. When a matching SPD policy is triggered (traffic that should be protected), racoon:

1. Identifies the appropriate peer (from the SPD)
2. Authenticates the peer
3. Negotiates encryption and authentication algorithms
4. Exchanges keys securely
5. Establishes the SA in the SAD
6. Tears down or re-keys the SA when the lifetime expires

### 2. Implementing IKE Phase 1 — ISAKMP/IKE SA Establishment

IKE operates in two phases. **Phase 1** establishes an **ISAKMP SA** (a secure control channel for IKE itself):

- **Main Mode**: Six-message exchange providing authenticated key exchange with implicit identity protection.
- **Aggressive Mode**: Three-message exchange (faster but without identity protection; used when pre-shared keys or certificates are needed and performance is a concern).

**Negotiated parameters include:**
- Authentication method (pre-shared key, RSA signatures, or RSA encryption)
- Diffie-Hellman group (e.g., Group 2: 1024-bit MODP)
- Encryption algorithm (e.g., AES-CBC)
- Hash algorithm (e.g., SHA-1 or SHA-256)

### 3. Implementing IKE Phase 2 — IPSec SA Establishment

Once the ISAKMP SA exists, **Phase 2** (Quick Mode) negotiates the actual **IPSec SAs**:

- Selects encryption and authentication algorithms
- Establishes the **SA lifetime** (bytes or time-based re-keying)
- Can establish multiple SAs for the same connection (for different traffic selectors)
- Supports **PFS (Perfect Forward Secrecy)** — re-generating DH keys for each Phase 2 exchange

### 4. Dynamic Key Management

racoon handles the full lifecycle of keys:
- **Key renewal**: Automatically re-negotiates SAs before they expire
- **SA deletion**: Sends delete notifications when an SA is no longer needed
- **Keep-alive**: Maintains SA liveness through periodic exchanges
- **NAT traversal**: Can be configured for NAT-T (NAT-Traversal, RFC 3947/4306)

### 5. Configuration

racoon uses a configuration file (`/etc/racoon/racoon.conf`) that defines:

- **SABDB entries**: Static SAs for manual keying (can coexist with automatic negotiation)
- **sainfo blocks**: Templates for Phase 2 SA negotiation parameters
- **peer blocks**: Information about each IPSec peer (addresses, certificates, pre-shared keys)
- **my identifiers and remote identifiers**: How peers identify themselves

**Example racoon configuration:**
```bash
remote A.B.C.D {
    exchange_mode main, agressive;
    mine_identifier ip_address "192.168.1.1";
    their_identifier ip_address "A.B.C.D";

    proposal {
        encryption_algorithm 3des;
        hash_algorithm sha1;
        authentication_method pre_shared_key;
        dh_group 2;
    }
}

sainfo anonymous {
    pfs_group 2;
    encryption_algorithm 3des;
    authentication_algorithm hmac_sha1_96;
    compression_algorithm deflate;
}
```

### Summary of racoon

| Aspect | Role |
|---|---|
| **Component it configures** | Automatically populates and maintains SAs in the SAD |
| **Keying method** | Automatic (IKE — Diffie-Hellman key exchange) |
| **Automation** | Full — authentication, key exchange, SA lifecycle |
| **Protocol implemented** | IKE (Internet Key Exchange, RFC 2409) |
| **Use case in the lab** | Setting up automatic IPSec tunnels with negotiated keys between firewall endpoints |

---

## Comparison and Synergy

| Aspect | setkey | racoon |
|---|---|---|
| **Purpose** | Manually configure SPD and SAD | Automatically negotiate and manage SAs via IKE |
| **Key management** | Manual (static/pre-shared keys written to config) | Automatic (dynamic IKE key exchange) |
| **Policy definition** | Defines **what traffic** needs protection (SPD) | Does **not** define policies (relies on SPD set by setkey) |
| **SA management** | Manually adds/removes SAs | Automatically creates, maintains, and expires SAs |
| **Authentication** | Not built in | Built in (pre-shared keys, certificates) |
| **Layer** | Direct kernel configuration | User-space daemon that talks to the kernel |

### How They Work Together

In a typical IPSec setup:

1. **setkey** configures the **SPD** to define security policies (which traffic needs IPSec protection) and may add static SAs for manual keying.
2. **racoon** monitors the SPD. When traffic matches an SPD policy requiring IPSec, racoon initiates IKE negotiation with the remote peer.
3. Once IKE negotiation completes, racoon adds the negotiated **SA to the SAD** (which setkey also manages).
4. Subsequent matching traffic is processed by the kernel using the SA from the SAD — encrypted/decrypted/authenticated automatically.

In essence, **setkey handles the "what" (policy)** and **racoon handles the "how" (key management)**, working together to provide a complete IPSec solution on Linux.
