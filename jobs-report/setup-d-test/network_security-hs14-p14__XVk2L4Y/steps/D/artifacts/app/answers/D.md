# Question D: IPSec Tools — racoon and setkey

## Overview

In Linux IPsec implementations, **racoon** and **setkey** are two complementary command-line tools that operate at different layers of the IPsec stack: **racoon** handles dynamic key management (the control plane), while **setkey** provides direct manipulation of the kernel's IPsec data structures (the data plane / policy store).

---

## racoon (IKE Daemon)

### What it is

`racoon` is an **Internet Key Exchange (IKE)** daemon implementing the IKE protocol (RFC 2409 for IKEv1, with later forks supporting IKEv2 via `racoon2`). It is the **key management agent** for IPsec on Linux systems that do not use strongSwan or LibreSwan.

### Primary use case: automated SA negotiation

The main purpose of `racoon` is to **automate the establishment, update, and teardown of Security Associations (SAs)** without requiring manual intervention. It does this by running the IKE protocol with remote peers to negotiate:

1. **Phase 1 (ISAKMP SA / IKE SA):** Establishes an authenticated, encrypted control channel between two IPsec peers. racoon supports multiple authentication methods:
   - Pre-shared keys (PSK)
   - RSA signatures
   - RSA-encrypted random numbers (XAUTH)
   - EAP (in racoon2)

2. **Phase 2 (IPsec SA):** Negotiates the actual IPsec security parameters for the traffic to be protected, including:
   - Protocol (ESP or AH)
   - Encryption algorithm and key length (e.g., AES-256)
   - Authentication algorithm (e.g., SHA-256)
   - Mode (transport or tunnel)
   - PFS (Perfect Forward Secrecy) via Diffie-Hellman key exchange

### Configuration

racoon reads configuration from `/etc/racoon/racoon.conf` (or `/etc/racoon2/racoon.conf`), which defines:
- Remote peers and their addresses
- Authentication credentials
- IKE proposal parameters (encryption, hash, DH groups)
- Proposal lifetimes and replay protection settings

It also supports remote peer discovery via the **remote_peers** directory for dynamic configurations.

### Lifecycle management

Once running, racoon:
- Responds to incoming IKE negotiation requests from peers
- Initiates outbound IKE negotiations when triggered by policy changes (via the `sendkey` notification)
- Periodically rekeys SAs before they expire
- Handles MOBIKE-like mobility in newer versions

---

## setkey (Policy and SA Manager)

### What it is

`setkey` is a **command-line utility** from the KAME IPsec project that **directly configures the kernel's IPsec subsystem** via the `PF_KEY v2` socket interface. It manipulates two kernel data structures:

1. **Security Association Database (SAD):** Stores individual SA entries — each entry specifies a peer, protocol (ESP/AH), encryption/authentication parameters, keys, SPI, and expiration timers.
2. **Security Policy Database (SPD):** Stores policies that define which traffic flows must be protected (or bypassed), and how — by protocol, direction, and SA selection mode (unique, require protection, bypass, etc.).

### Primary use case A: manual SA and policy configuration

`setkey` is most commonly used in **manual keying** scenarios, where administrators explicitly specify all encryption and authentication keys. Typical commands include:

```bash
# Add a manual ESP SA in tunnel mode
setkey -D -f <<EOF
add <src_ip> <dst_ip> esp 0x100 -m tunnel -E aes-cbc 0x<key1> -A hmac-sha1 0x<key2>;
EOF

# Add a security policy
setkey -D -f <<EOF
add policy <src_ip> <dst_ip>
    ipsec
    esp/tunnel/<src_ip>/<dst_ip>/require;
EOF
```

This is useful for:
- **Lab/educational environments** where students need to understand exactly what each SA parameter means
- **Quick testing** or debugging of IPsec connectivity
- **Static point-to-point tunnels** where keys rarely or never change

### Primary use case B: SPD management regardless of keying method

Even when racoon is handling automatic key exchange, `setkey` can still be used to **add or modify security policies** in the SPD. Racoon itself also manages SPD entries (via its own `spdadd`/`spddelete` commands), but `setkey` provides a manual, explicit way to inspect and modify the kernel's policy store.

### Inspection and debugging

`setkey` is indispensable for **troubleshooting IPsec**:
- `setkey -D` — dump all SAD entries with full details
- `setkey -spd` — dump the Security Policy Database
- `setkey -x` — extended display with algorithm details

---

## How the Two Tools Work Together

The two tools complement each other in an automated IPsec setup:

| Layer | Tool | Role |
|-------|------|------|
| **Control Plane** | `racoon` | Negotiates SAs with peers via IKE |
| **Data Plane** | `setkey` | Manages the kernel's SAD and SPD |

In a typical configuration:
1. **Admin configures policies** — Either via `setkey` manually, or via racoon's configuration which automatically adds SPD entries.
2. **Racoon detects needed SAs** — When policy changes occur, racoon (via `notify(3)`) is notified and initiates IKE negotiation.
3. **Racoon negotiates with peer** — After IKE Phase 1 and Phase 2 complete, racoon receives the negotiated SA parameters.
4. **Racoon installs the SA** — Racoon uses the PF_KEY socket to add the negotiated SA entry into the kernel's SAD (the same data structure that `setkey` manages).
5. **Traffic flows** — The kernel consults the SPD for matching traffic, finds the associated SA in the SAD, and performs IPsec encapsulation or decapsulation.

Alternatively, in a **manual keying** setup, `setkey` alone suffices: the admin manually adds both the SAD entries (with explicit keys) and SPD entries, and no IKE daemon is needed. However, this approach does not scale and provides no automatic rekeying or PFS.

---

## Summary

- **racoon** — An IKE daemon for **automated key exchange** and SA lifecycle management between IPsec peers. It handles the cryptographic handshake (Phase 1 and Phase 2 of IKE) so that administrators do not need to manually manage keys.

- **setkey** — A command-line utility for **directly managing the kernel's Security Association Database (SAD) and Security Policy Database (SPD)**. It is used for manual keying, policy definition, and IPsec troubleshooting. It operates at a lower level than racoon, working directly with the kernel's IPsec subsystem via the PF_KEY socket interface.
