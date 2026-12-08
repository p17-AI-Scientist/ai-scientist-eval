# D. IPsec tools: `racoon` and `setkey`

**`racoon`** is an IKE (Internet Key Exchange) daemon. Its use case is to **automatically negotiate and manage IPsec Security Associations (SAs)** between peers. It performs the IKE/ISAKMP exchange, authenticates the peers (e.g., pre-shared keys or certificates), negotiates algorithms and keys, and installs the resulting SAs and policies into the kernel so that IPsec traffic can be protected. In short, `racoon` is used when IPsec should be set up dynamically through IKE rather than by manually configuring every SA and key.

**`setkey`** is the Linux command-line tool for **managing the kernel IPsec databases**—the Security Policy Database (SPD) and Security Association Database (SAD). Its use cases include:

- manually adding, updating, and deleting IPsec policies that say which traffic must be protected, discarded, or bypassed;
- manually adding and deleting SAs, including keys and algorithms, when IKE is not used;
- dumping and inspecting the current SPD/SAD entries;
- configuring IPsec in simple static or lab setups.

Thus, the usual division is: `racoon` negotiates keys and SAs automatically via IKE, while `setkey` configures and inspects the kernel’s IPsec policies and associations directly (and can be used for manual/static IPsec configuration or troubleshooting).
