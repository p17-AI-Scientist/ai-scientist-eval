# Question D – IPSec Tools (1 point)

**racoon**  
- *Purpose*: `racoon` is the IKE (Internet Key Exchange) daemon provided by the *ipsec-tools* package.  
- *Use‑case*: It runs in the background on a host that participates in an IPSec VPN and performs the IKE negotiation (Phase 1 and Phase 2). During this process the daemon:
  1. Authenticates the peer (pre‑shared key, RSA certificates, EAP, …).  
  2. Establishes a secure IKE SA (Security Association) using Diffie–Hellman key exchange.  
  3. Derives the IPSec SA keys that will protect the actual data traffic.  
  4. Installs the resulting SAs in the kernel (through the PF\_KEY interface) and keeps them alive, handling re‑keying and tear‑down when needed.  

Thus, `racoon` is used whenever an automatic, dynamic key‑exchange mechanism is required for setting up IPSec tunnels or host‑to‑host protection.

---

**setkey**  
- *Purpose*: `setkey` is a user‑space command‑line utility that directly manipulates the kernel’s IPSec policy and SA databases via the PF\_KEY socket.  
- *Use‑case*: It is employed to **manually** add, delete, list, or modify:
  1. **Security Policies (SPD)** – rules that decide which packets must be processed by IPSec (e.g., “require ESP in transport mode for traffic to 10.0.0.0/24”).  
  2. **Security Associations (SAD)** – the concrete cryptographic parameters (SPI, encryption/authentication algorithms, keys, lifetimes) that actually protect the traffic.  

Typical scenarios include:
- Testing or debugging IPSec configurations without a full IKE daemon.  
- Setting up static (pre‑shared) IPSec tunnels where the keys are configured out‑of‑band.  
- Adding policy entries for traffic that will later be populated by an IKE daemon (e.g., `racoon`) or by manual key‑exchange scripts.

---

**Relationship**  
In a typical lab setup, `racoon` performs the automatic IKE negotiation and invokes `setkey` internally (via the PF\_KEY interface) to install the negotiated SAs/policies. When static IPSec is needed, the student can skip `racoon` and use `setkey` alone to configure the kernel.

Hence, the two tools complement each other:  
- `racoon` *creates* the security associations through IKE.  
- `setkey` *applies* (or manually edits) those associations in the kernel.
