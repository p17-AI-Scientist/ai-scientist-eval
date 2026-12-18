# Question D: IPSec Tools — racoon and setkey

## Overview

In Linux IPSec implementations, **setkey** and **racoon** are two complementary command-line tools that work together to establish secure IPSec connections. They operate at different layers of the IPSec stack: setkey manages the **Security Policy Database (SPD)** and **Security Association Database (SAD)** in the kernel, while racoon handles the **key management protocol** (IKE/ISAKMP) for dynamic negotiation of Security Associations.

## setkey: Policy and Association Management

**setkey** is used to manually configure and manipulate the IPSec policies and security associations stored in the kernel. Its use cases include:

### 1. Setting up Security Policy Database (SPD) entries

The SPD defines **which traffic** should be processed by IPSec and **how** — i.e., whether traffic matching a given policy must be protected (encrypt), authenticated (AH), or left unsecured (bypass). With `setkey`, administrators specify policies using the `-P` flag:

```bash
setkey -P out esp/tunnel <src> <dst>
```

This tells the kernel: "for outbound traffic from `<src>` to `<dst>`, apply ESP in tunnel mode."

### 2. Adding Security Associations (SAs) to the SAD

The SAD contains the actual keys and parameters used to encrypt and authenticate traffic. `setkey` can add static (pre-shared key) SAs using the `-S` flag:

```bash
setkey -S add <src> <dst> esp <SPI> -E aes-cbc <key>
```

This creates an outbound SA for ESP with a manually specified SPI, encryption algorithm (e.g., AES in CBC mode), and encryption key.

### 3. Debugging and verification

`setkey -D` dumps the current SAD, and `setkey -P -D` dumps the SPD. These are essential for verifying that policies and associations are correctly configured before traffic flows through them.

### 4. Removing entries

`setkey -F` flushes all entries, and `setkey -X` removes all SAs. This is used for clearing the IPSec state during troubleshooting.

## racoon: IKE/ISAKMP Key Management

**racoon** (Raccoon Key Manager) is a daemon that implements the **Internet Key Exchange (IKE)** protocol (ISAKMP with Oakley/SKEME key exchange and ISAKMP attribute negotiation). Its use cases include:

### 1. Dynamic Security Association negotiation

Rather than manually configuring each SA with static keys (as with setkey), racoon **automatically negotiates** Security Associations between peers using IKE. It handles the full IKE handshake:
- **Main Mode** (Phase 1): authenticates the peers (via pre-shared keys, certificates, or other methods) and establishes an IKE security association (a secure control channel).
- **Quick Mode** (Phase 2): negotiates the IPSec SAs (encryption algorithm, keys, SPIs, lifetime) for the actual data traffic.

### 2. Certificate and pre-shared key management

racoon manages cryptographic identities and credentials through its configuration file (`racoon.conf`). It uses:
- **Pre-shared keys** — simple shared secrets for small-scale deployments.
- **X.509 certificates** — for scalable, PKI-based authentication in larger networks.

### 3. Automatic key rekeying and lifecycle management

racoon monitors SA lifetimes and automatically triggers rekeying before an SA expires. It handles both time-based and byte-based lifetime limits, ensuring continuous encryption without manual intervention.

### 4. Configuration-driven policy definition

While setkey configures policies in the kernel SPD, racoon defines policies in its configuration file using `spd` or `sainfo` blocks:

```
spd {
    permit;  # Allow all non-matched traffic
}

sainfo anonymous
    esp/aes;
    esp/twofish;
    dh group2;
    pfs group2;
```

This specifies that for all peers (`anonymous`), the negotiated SAs should support ESP with AES or Twofish encryption, Diffie-Hellman group 2, and Perfect Forward Secrecy.

## How They Work Together

| Aspect             | setkey                          | racoon                          |
|--------------------|----------------------------------|----------------------------------|
| Layer              | Kernel (SPD + SAD)               | User-space daemon               |
| Function           | Stores policies and SAs          | Negotiates and distributes keys |
| SA provisioning    | Manual/static                    | Dynamic/automatic (IKE)         |
| Key management     | Static keys specified by admin   | IKE protocol generates keys     |
| Typical use        | Testing, debugging, simple setups | Production deployments          |

In practice, racoon and setkey can coexist:
- **racoon** negotiates SAs and automatically adds them to the kernel's SAD.
- **setkey** is often used alongside racoon to configure the **SPD policies** that tell the kernel which traffic should trigger IPSec processing. The SPD tells the kernel: "when this traffic matches this policy, look it up in the SAD and apply IPSec."

## Summary of Use Cases

| Tool   | Use Cases                                                                 |
|--------|---------------------------------------------------------------------------|
| setkey | Configure SPD policies, add/remove SAs manually, debug IPSec state        |
| racoon | Dynamic key exchange via IKE, automatic SA negotiation, key lifecycle mgmt |

In the lab, students use **setkey** to understand the underlying IPSec data structures (SPD and SAD) and to set up simple test configurations, while **racoon** demonstrates automated, scalable IPSec deployment through IKE-based key exchange — mirroring real-world IPSec implementations.
