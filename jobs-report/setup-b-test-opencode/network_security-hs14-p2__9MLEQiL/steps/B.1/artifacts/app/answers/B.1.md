# Question B.1: Compression Bomb DoS Attack

## Solution

A compression bomb is used in a **resource exhaustion** Denial of Service (DoS) attack — commonly referred to as a **decompression bomb** attack or **zip bomb** attack.

### Explanation

A **compression bomb** is a file that appears small in its compressed form but, when decompressed, expands to an extremely large size. For example, a few hundred kilobyte `.zip` file might expand into hundreds of gigabytes of data.

When an attacker sends such a file to a target service (e.g., a file upload endpoint, a web server, or an email gateway), the target must allocate resources proportional to the **decompressed** output:

- **Memory exhaustion** (also called **memory bloat**): The system must allocate enough memory to hold the expanded data, which can quickly exhaust available RAM.
- **Disk space exhaustion**: If the decompressed data is written to disk, the attacker can fill the filesystem, rendering the service unavailable.
- **CPU exhaustion**: Decompressing the payload consumes significant CPU cycles, degrading or halting the service's ability to handle legitimate requests.

### Classification

This attack falls under the broader category of **resource exhaustion DoS** attacks. More specifically, it exploits the asymmetry between:
- **Attacker's cost**: Sending a small file (low bandwidth, minimal processing).
- **Target's cost**: Decompressing and handling an enormous payload (high CPU, memory, and I/O).

This makes it particularly effective, as a single small request from a low-bandwidth source can crash or severely degrade a high-capacity server.
