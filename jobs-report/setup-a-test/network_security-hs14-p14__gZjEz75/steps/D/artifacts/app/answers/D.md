# Question D: IPSec tools — `racoon` and `setkey`

IPSec in the Linux kernel separates **key/SA negotiation** from **SA/policy installation**. The two tools cover these different roles.

## `racoon`

`racoon` is an **IKE (ISAKMP) daemon**. Its use cases are:

- **Automatic key exchange:** it negotiates IPsec Security Associations (SAs) with a peer using IKE, so keys and SAs are created dynamically rather than entered by hand.
- **Peer authentication:** it authenticates peers using pre-shared keys or certificates during IKE negotiation.
- **Policy-driven tunnel setup:** when traffic matches an IPsec policy requiring negotiation, `racoon` establishes the corresponding SAs (for example, for an ESP tunnel between two gateways).
- **SA maintenance:** it renegotiates and deletes SAs when they expire or when the configuration changes.

`racoon` itself does not encrypt or forward user traffic; it negotiates parameters and keys, and the kernel performs the actual IPsec processing.

## `setkey`

`setkey` is a **userspace administration tool for the kernel IPsec databases**. Its use cases are:

- **Manual SA installation:** adding Security Associations to the kernel SAD (Security Association Database) with explicit SPI, algorithms, and keys—useful for static/manual-key IPsec without IKE.
- **Policy configuration:** adding, updating, or deleting entries in the SPD (Security Policy Database), which tell the kernel which traffic must be protected, bypassed, or discarded.
- **Inspection and cleanup:** dumping current SAs and policies, flushing them, and debugging IPsec configuration.

## Relationship

In a typical lab, `setkey` configures the kernel’s SPD/SAD (either manually or to define policies that trigger negotiation), while `racoon` performs IKE negotiation to create SAs dynamically. Thus `racoon` handles **automatic key negotiation**, and `setkey` handles **manual/static SA and policy management and inspection** in the kernel.
