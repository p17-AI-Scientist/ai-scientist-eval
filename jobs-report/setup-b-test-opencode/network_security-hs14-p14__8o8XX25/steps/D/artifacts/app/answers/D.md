# Question D – IPSec Tools (1 point)

## racoon

`racoon` is the IKE (Internet Key Exchange) daemon that belongs to the **IPsec-Tools** suite (often used on Linux and BSD). Its primary use‑case in an IPSec deployment is to **automatically negotiate** the IKE phase‑1 and phase‑2 security associations (SAs) between two peers.

| Function | Reasoning |
|----------|-----------|
| **Key‑management** – initiates the IKE handshake, authenticates the peers (pre‑shared key, RSA certificates, or X.509), and derives the shared secret material. | Without a negotiated key, the ESP/AH payloads cannot be encrypted or authenticated. |
| **SA creation** – after successful IKE, `racoon` installs the resulting IPsec SAs (SPI, encryption/authentication algorithms, lifetimes) into the kernel using the **setkey** interface. | This bridges the user‑space IKE process with the kernel's IPsec stack. |
| **Re‑keying & re‑authentication** – periodically refreshes keys according to the lifetimes defined in the configuration, ensuring forward secrecy. | Regular re‑keying prevents long‑term key exposure. |
| **Policy enforcement** – can read a *racoon.conf* that contains traffic selectors (source/destination subnets, ports, protocols) and thus decides which traffic should be protected. | The daemon translates those selectors into kernel policies via `setkey`. |

In the lab, `racoon` is started on the firewall (or on a host acting as a security gateway) to establish a site‑to‑site or host‑to‑gateway IPSec tunnel to the web server or to a client host.

## setkey

`setkey` is a **command‑line utility** that directly manipulates the kernel’s IPsec security policy database (SPD) and security association database (SAD). It does **not** perform IKE; instead it programs static policies and SAs that the kernel will enforce.

Typical use‑cases:
1. **Manual policy configuration** – defining which traffic must be processed by ESP/AH and which may be passed in clear. Example: `spdadd 10.0.0.0/24 192.168.1.0/24 any -P out ipsec esp/transport//require;`
2. **Loading pre‑shared SAs** – inserting manually created SAs (SPI, encryption/authentication keys) when the key exchange is performed by another daemon (e.g., `racoon`) or when testing with static keys. Example: `add 0x1000 -A esp -k 0xdeadbeef -i 10.0.0.1 -e 192.168.1.1`
3. **Inspecting or deleting policies/SAs** – `setkey -D` for debugging the current kernel state during lab exercises.
4. **Boot‑time configuration** – scripts may invoke `setkey -f /etc/ipsec.conf` to load a static IPSec policy before any IKE daemon starts, useful for lightweight point‑to‑point tunnels.

**Why `racoon` and `setkey` complement each other**
- `racoon` handles the *dynamic* part: authenticates peers, negotiates keys, and decides when to refresh them.
- `setkey` implements the *static* part: actually tells the kernel which packets must be encrypted and which SAs to use. `racoon` uses `setkey` internally (or via the PF_KEY socket) to install the SAs it generated.

In the classroom lab, students typically run `racoon` to establish the tunnel and then verify with `setkey -D` that the expected policies and SAs have been installed on the firewall.
