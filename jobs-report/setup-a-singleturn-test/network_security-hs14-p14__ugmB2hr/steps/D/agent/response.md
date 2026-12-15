

### Question D: IPSec Tools

**`setkey`**
The `setkey` utility is a command-line tool used to manually configure and manipulate the Linux kernel's IPsec databases. Its primary use cases are:
- **Managing the Security Association Database (SAD)**: It allows administrators to explicitly add, delete, or flush Security Associations (SAs). It is used to define the cryptographic parameters of an SA, including the security protocol (AH or ESP), encryption and authentication algorithms (e.g., AES, HMAC-SHA1), Security Parameter Index (SPI) values, packet lifetime, and tunnel/source/destination IP addresses.
- **Configuring the Security Policy Database (SPD)**: It is used to set traffic selectors and IPsec policies. These policies dictate how packets matching certain criteria (source/destination IP, protocol, port) should be handled by the IPsec subsystem—either discarded, bypassed, or protected (encapsulated/authenticated) using a specific SA.

**`racoon`**
The `racoon` daemon is a userspace implementation of the Internet Key Exchange (IKE) protocol (RFC 2409). Its primary use cases are:
- **Automated Key Exchange and SA Negotiation**: Unlike `setkey`, which requires manual configuration, `racoon` automates the negotiation of SAs and cryptographic keys between IPsec peers. It implements the ISAKMP framework along with Oakley and SKEME key exchange schemes to securely establish and maintain session keys.
- **Peer Authentication**: It handles the authentication of IPsec peers, supporting methods such as Pre-Shared Keys (PSK) and X.509 digital certificates to verify the identity of the communicating entities.
- **Dynamic Database Management**: During the IKE handshake, `racoon` dynamically updates the kernel's SAD and SPD with the negotiated security parameters. It typically communicates with the kernel via netlink sockets or invokes `setkey` to apply the new policies and associations, enabling scalable, automated, and stateful IPsec tunnel management.