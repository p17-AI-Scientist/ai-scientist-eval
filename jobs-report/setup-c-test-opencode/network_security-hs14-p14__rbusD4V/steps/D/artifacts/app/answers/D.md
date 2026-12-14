# Question D: IPSec Tools — racoon and setkey

## racoon

**racoon** (short for *IKE daemon*) is an implementation of the **Internet Key Exchange (IKE)** protocol (RFC 2409, with support for IKEv2 via extensions). Its primary use case is **automating the establishment of IPSec security associations (SAs)**.

Specifically, racoon:

1. **Performs IKE negotiation**: When two IPSec peers need to communicate securely, racoon on each side negotiates the IKE SA (also called the ISAKSA or "Phase 1" SA) by authenticating each peer — typically using pre-shared keys, RSA signatures, or certificate-based methods.

2. **Derives cryptographic keys**: During the IKE exchange, racoon runs the Diffie-Hellman key exchange and keying material derivation (using the pseudorandom function from the agreed-upon hash algorithm) to produce session keys used by the ESP or AH protocols.

3. **Establishes Child SAs (Phase 2)**: After the IKE SA is established, racoon negotiates the IPSec SA (the "Phase 2" or "Child SA") that defines the actual security parameters — the protocol (ESP or AH), the encryption algorithm (e.g., AES-CBC), the integrity algorithm (e.g., HMAC-SHA256), the lifetime, the PFS (Perfect Forward Secrecy) group, and the traffic selectors (which IP ranges or subnets are protected).

4. **Manages SA lifecycle**: racoon handles rekeying (negotiating new SAs before expired ones), SA deletion, and monitoring of SA lifetimes.

5. **Reads configuration**: racoon's behaviour is governed by its configuration file (typically `/etc/racoon/racoon.conf` on Linux or `/var/db/racoon/racoon.conf` on FreeBSD), which specifies peer addresses, authentication credentials, encryption parameters, and logging settings.

In the lab, racoon was used to automatically negotiate and maintain IPSec tunnels between the firewall and remote hosts, ensuring that all traffic between defined networks was encrypted and authenticated.

## setkey

**setkey** is a **command-line utility for configuring IPSec Security Policy Database (SPD) and Security Association Database (SAD)** entries. Its primary use case is the **manual, static configuration of IPSec policies and SAs**.

Specifically, setkey:

1. **Configures the SPD**: The Security Policy Database defines *which traffic* must be protected and *in what way*. Using `setkey`, administrators add, delete, or flush rules such as:
   ```
   add policy A.B.C.D/32 any ipsec
     /esp/tunnel/0xAABBCCDD/require;
   ```
   This rule says: "for all traffic to/from A.B.C.D, use ESP in tunnel mode with the SA identified by SPI 0xAABBCCDD, and require its use."

2. **Configures the SAD**: The Security Association Database holds the actual cryptographic parameters for each established SA (SPI, cryptographic keys, algorithms, mode, peer address, lifetime). Administrators can add SAs directly via setkey:
   ```
   add A.B.C.D D.E.F.G esp 0xAABBCCDD -E aes-cbc-128 0x1234... -I hmac-sha256 0x5678... -m tunnel;
   ```
   This creates a manual (static) ESP SA with a pre-shared key.

3. **Provides a debugging and testing tool**: Because setkey allows administrators to inspect (`setkey -D` for SAD, `setkey -P` for SPD) and manually manage all IPSec parameters, it is essential for diagnosing configuration issues, verifying that policies are correctly applied, and testing IPSec connectivity without relying on automated IKE negotiation.

4. **Supports both manual and dynamic SA management**: While setkey is typically used for manual SA installation, many IKE daemons (including racoon) internally invoke setkey to install the SAs they negotiate. Thus, setkey serves as the bridge between the IKE negotiation layer and the kernel's IPSec implementation.

In the lab, setkey was used to configure the SPD rules that defined which traffic should be encrypted and which ESP SA to use, complementing racoon's role in automating the key exchange.

## Summary: How the two tools work together

| Tool | Layer | Role |
|------|-------|------|
| **racoon** | IKE (key management) | Negotiates authentication, exchanges keys, and automatically creates IPSec SAs |
| **setkey** | SPD/SAD (policy & SA database) | Defines *what* traffic to protect (SPD) and *how* (SAD entries), and is the interface for inspecting/installing IPSec state |

The two tools are complementary: **setkey** provides the static configuration of which traffic must be protected and which security parameters to use, while **racoon** handles the dynamic negotiation of keys and the installation of corresponding SAs in the kernel. Together, they form the classic user-space stack for IPSec on Linux and BSD systems.
