# Question D: IPSec Tools — racoon and setkey

## Overview

In the Linux IPSec stack, **setkey** and **racoon** are two complementary user-space tools that operate at different layers of the IPSec key management and policy framework. They work together: **setkey** handles security policy and direct Security Association (SA) installation, while **racoon** handles the dynamic key exchange and SA negotiation protocols.

---

## 1. setkey — Security Policy and SA Management

### Purpose

**setkey** is a command-line utility that configures the **Security Policy Database (SPD)** and can directly install **Security Associations (SAs)** into the Linux kernel's key management infrastructure (via the `NETLINK_XFRM` socket interface).

### Use Cases

#### (a) Configuring Security Policies (SPD)
`setkey` defines **which traffic** must be protected (or bypassed) by IPSec. Each policy entry specifies:

- A **selector** (source/destination IP addresses, protocol, and optionally port ranges).
- An **action** — what to do with matching traffic:
  - `bypass` — Send the traffic without IPSec protection.
  - `discard` — Drop the traffic (blackhole).
  - `ipsec` — Process the traffic through IPSec. When this action is chosen, further parameters specify the required security protocol (ESP or AH), mode (tunnel or transport), and optional security requirements (e.g., `require encrypted`, `require authenticated`).

**Example:**
```bash
# Require ESP in tunnel mode for all traffic from 10.0.0.0/24 to 192.168.1.0/24
setkey -f rules.conf
```

```
policy src 10.0.0.0/24 dst 192.168.1.0/24
    proto esp mode tunnel
    require encrypted authenticated;
```

#### (b) Installing Static (Manually Configured) SAs
`setkey` can **manually** add, modify, or delete Security Associations directly in the kernel's **Security Association Database (SAD)**. Each SA specifies:

- Source and destination IP addresses.
- Security protocol (ESP or AH).
- Mode (transport or tunnel).
- Encryption and authentication algorithms.
- Security Parameter Index (SPI).
- Encryption and authentication keys.
- Replay protection window size.

**Example:**
```bash
# Install a manual ESP SA in tunnel mode
setkey -D
add 10.0.0.1 10.0.0.2 esp 100
    spi 0xdeadbeef
    encrypt aes 0x0102030405060708090a0b0c0d0e0f10
    auth hmac-sha1 0x0102030405060708090a0b0c0d0e0f1011121314
    replay-window 32;
```

#### (c) Viewing and Debugging
`setkey` can display current policies and SAs for debugging:

```bash
setkey -spd        # Show the Security Policy Database
setkey -sad        # Show the Security Association Database
```

### Key Point

`setkey` is the **user-space configuration tool** for the kernel's IPSec subsystem. It does **not** implement any key exchange protocol — manual SAs require pre-shared keys or out-of-band key distribution. Dynamic key exchange is delegated to a key management daemon like **racoon**.

---

## 2. racoon — Key Management and IKE Daemon

### Purpose

**racoon** is a **key management daemon** that implements the **ISAKMP** (Internet Security Association and Key Management Protocol) along with the **Oakley** and **ISAKM** (IKE — Internet Key Exchange) key exchange protocols. Its role is to **dynamically negotiate and establish Security Associations** between IPSec peers, handling authentication, key derivation, and SA lifecycle management.

### Use Cases

#### (a) Dynamic SA Negotiation via IKE
Racoon implements the **Internet Key Exchange (IKE)** protocol (both IKEv1 and IKEv2, depending on the version). When two IPSec peers need to communicate securely but do not share pre-configured SAs:

1. Racoon on one peer initiates (or responds to) an IKE negotiation with racoon on the remote peer.
2. The two daemons authenticate each other using a **pre-shared key**, **RSA signatures**, or another authentication method.
3. They negotiate encryption and authentication algorithms (via ISAKMP/IKE exchange).
4. They establish a secure **ISAKMP SA** (also called the Phase 1 SA) that protects subsequent key exchanges.
5. They derive and install child SAs (ESP or AH SAs — Phase 2) for the actual data protection.

**Example configuration excerpt** (`racoon.conf`):
```
remote A.B.C.D {
    exchange_mode main, hybrid_mode;
    proposal {
        encryption_algorithm 3des;
        hash_algorithm sha1;
        authentication_method pre_shared_key;
        dh_group 14;
    }
}
```

#### (b) Certificate-Based Authentication
Racoon supports X.509 certificate-based authentication, allowing:
- Peers to authenticate using digital certificates.
- Automatic certificate validation (chain verification, expiry checking).
- Use in PKI-based environments where pre-shared keys are impractical.

#### (c) Dead Peer Detection (DPD)
Racoon can periodically send **ISAKMP Lifetime** or **NAT-Keepalive** messages to verify that the remote IPSec peer is still alive. If the peer fails to respond within a timeout, racoon tears down the SA and can trigger re-establishment.

#### (d) Rekeying and SA Lifetime Management
IPSec SAs have finite lifetimes (by time or by volume of data). Racoon:
- Monitors SA lifetime counters.
- Initiates **rekeying** (negotiation of a new SA) before the current SA expires.
- Can optionally support perfect forward secrecy (PFS) by using a fresh Diffie-Hellman exchange during rekeying.

#### (e) NAT Traversal (NAT-T)
Racoon supports **NAT Traversal** (RFC 3947/RFC 4306), enabling IPSec through NAT devices:
- Detects NAT by checking for NAT discovery payloads in IKE exchanges.
- Encapsulates ESP packets in UDP port 4500 to traverse NAT firewalls.

### Communication with setkey

Racoon does **not** install SAs itself. Instead, it communicates with `setkey` through the **kernel key management socket interface** (`AF_KEY` / `NETLINK_XFRM`). After successfully negotiating an SA:

1. Racoon sends an `SADB_ADD` or `SADB_UPDATE` message to the kernel via the key management socket.
2. The kernel installs the new SA into the SAD.
3. `setkey -sad` will then show the dynamically established SA.

---

## Summary Table

| Tool | Layer | Primary Role | Key Function |
|---|---|---|---|
| **setkey** | Policy / SA installation | Configure the Security Policy Database (SPD) and install SAs into the kernel | Define which traffic must be protected; manually install SAs; view/debug policies and SAs |
| **racoon** | Key management (IKE/ISAKMP) | Dynamically negotiate SAs between peers | Authenticate peers; negotiate algorithms; derive keys; handle rekeying, DPD, and NAT-T |

## How They Work Together

```
Traffic flow:
  Host A ──→ [SPD lookup via setkey] ──→ "This traffic needs IPSec" ──→ Check SAD
  SAD has SA? ──No──→ Racoon initiates IKE negotiation ──→ SA established ──→ setkey installs SA in SAD
  ──Yes──→ IPSec processes the packet (ESP/AH encryption/authentication)
```

1. **setkey** defines the policies (what to protect) and holds both static policies and manually installed SAs.
2. **racoon** dynamically negotiates SAs when no suitable SA exists, then communicates with the kernel (via `setkey`'s socket interface) to install them.
3. The kernel then uses both the SPD (from setkey) and SAD (populated by setkey or racoon) to process all IPSec-protected traffic.
