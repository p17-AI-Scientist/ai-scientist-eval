# Question D: IPSec Tools — racoon and setkey

## Overview

In a Linux IPSec implementation, **setkey** and **racoon** are two complementary daemons/utilities that work together to establish and manage IPSec security associations (SAs). They correspond to two distinct phases of the IPSec protocol suite:

1. **setkey** — Security Policy Database (SPD) and static SA configuration.
2. **racoon** — Internet Key Exchange (IKE) daemon for dynamic SA negotiation.

Together, they enable encrypted and/or authenticated communication between two network endpoints (e.g., between a LAN and the web server in the lab scenario).

---

## setkey

### Use Case

**`setkey`** is a **command-line utility** used to configure the **kernel-level IPSec subsystem**. It interacts with the kernel's Security Policy Database (SPD) and Security Associations (SA) tables through the `NETLINK_XFRM` socket interface.

Its main tasks are:

1. **Adding Security Associations (SAs) to the kernel:**
   - `setkey -F` flushes existing SAs.
   - `setkey -D` adds a dynamic SA entry.
   - An SA defines *how* traffic should be protected (e.g., ESP in tunnel mode, with which encryption and authentication algorithms, with which keys, and an SPI — Security Parameter Index).
   ```bash
   spdadd A.B.C.D E.F.G.H/32 any -P out ipsec
       esp/tunnel/A.B.C.D-E.F.G.H/require;
   ```

2. **Adding Security Policies to the SPD:**
   - `setkey -F` flushes existing policies.
   - `setkey -P` adds a security policy.
   - A policy defines *which traffic* should be protected and in *which direction* (in/out), and whether it is mandatory (`require`) or permissive (`use`).

### Summary

`setkey` provides the **policy configuration** and can also be used to manually insert static SAs. However, in most deployments, SAs are created dynamically by racoon, and setkey is only used to set policies.

---

## racoon

### Use Case

**`racoon`** is an **Internet Key Exchange (IKE) daemon** (implementing IKEv1, with some IKEv2 extensions in later forks such as `racoon2`). It handles the **dynamic negotiation of security associations** between two IPSec endpoints.

Its main tasks are:

1. **IKE/ISAKMP handshake:** racoon communicates with the remote peer using the ISAKMP protocol (typically on UDP port 500) to authenticate each other and agree on cryptographic parameters.

2. **Key exchange:** Using the Oakley key determination method (e.g., Diffie-Hellman key exchange), racoon computes shared secrets and derives the encryption and authentication keys for ESP (Encapsulating Security Payload) or AH (Authentication Header).

3. **SA management:** racoon creates SAs in the kernel (via the `setkey` or `NETLINK_XFRM` interface) and manages their lifecycle:
   - Establishing new SAs.
   - Rekeying when the current SA is nearing expiration.
   - Deleting expired or unused SAs.

### Configuration

racoon is configured via the file `/etc/racoon/racoon.conf`, which specifies:
- Peer addresses and authentication methods (pre-shared keys, certificates).
- Proposals for encryption and hash algorithms.
- Diffie-Hellman group numbers.

### Summary

`racoon` handles the **dynamic key exchange and SA negotiation**, allowing IPSec tunnels to be established and maintained without manually configuring every SA.

---

## How They Work Together

```
┌─────────────────────────────────────────────────────────┐
│  Endpoint A                              Endpoint B      │
│                                                          │
│  Traffic → SPD Policy → setkey (kernel)                 │
│    │                                                         │
│    ▼                                                         │
│  racoon (IKE) ←─────────── IKE negotiation ────────────→ racoon (IKE)
│    │                                                         │
│    ▼                                                         │
│  SA in kernel (ESP tunnel, keys, SPI)                       │
│    │                                                         │
│    ▼                                                         │
│  Encrypted/IPSec packet → network → encrypted/IPSec packet  │
└─────────────────────────────────────────────────────────┘
```

1. **setkey** establishes the security policies in the kernel — telling the system "traffic from LAN to web server must be protected."
2. When matching traffic is detected, **racoon** on both endpoints initiates an IKE handshake to authenticate and establish SAs.
3. Once the SAs are in place, all matching traffic is automatically encrypted/ authenticated by the kernel using ESP or AH, transparently to the applications.

In the lab, students would use `setkey` to configure the initial security policies and then configure `racoon` to negotiate the IPSec tunnel between the LAN and the web server.
