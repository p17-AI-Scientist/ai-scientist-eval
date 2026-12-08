# Question D

**`racoon` — IKE daemon for IPsec key negotiation.**
`racoon` is a daemon that implements the IKE (Internet Key Exchange) protocol for IPsec. Its use cases are to negotiate the security associations (SAs) automatically between IPsec peers: it authenticates the peers (e.g. pre-shared keys or certificates), negotiates the algorithms and parameters (ESP/AH transforms, lifetimes), performs Diffie–Hellman key exchange, and then installs the resulting SAs and keys into the kernel. It is therefore used when IPsec is deployed with automatic, dynamic key management rather than manually configured keys. It also handles SA rekeying and teardown, and supports common IKE extensions such as NAT traversal.

**`setkey` — manual administration of the kernel IPsec databases.**
`setkey` is a command-line tool used to manage the kernel's IPsec state directly. Its use cases are to add, update, delete, and dump entries in the Security Association Database (SAD) and the Security Policy Database (SPD), and to configure policies that determine which traffic is protected by IPsec (e.g. `require`, `use`, `discard`) and how. It is used for manual/static keying where SAs and keys are configured by hand, for setting up or inspecting SPDF/SAD entries, and for debugging or verifying the IPsec configuration installed by a keying daemon.

In short: **`racoon` negotiates IPsec keys and SAs dynamically via IKE**, while **`setkey` manually configures and inspects the kernel's SAD/SPD** (used for static configuration, policy setup, and debugging).
