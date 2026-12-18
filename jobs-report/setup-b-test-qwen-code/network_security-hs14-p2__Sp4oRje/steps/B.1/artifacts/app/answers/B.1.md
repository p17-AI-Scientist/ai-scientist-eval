# Compression Bomb and DoS Attacks

## Answer

A compression bomb is primarily used in a **resource exhaustion DoS attack**, specifically targeting **CPU, memory, and/or storage**. It can be classified more precisely as an **application-layer DoS attack** (OSI Layer 7).

---

## Detailed Analysis

### 1. What Is a Compression Bomb?

A compression bomb (also called a **decompression bomb** or **zip bomb**) is a carefully crafted file that, when decompressed, expands to an enormously larger size. The compressed payload is deceptively small but decompresses into data far exceeding available system resources.

A classic example is a **zip bomb**: a file of only a few kilobytes or megabytes that decompresses into hundreds of gigabytes. The well-known example, **42.zip**, is 42 KB in size but decompresses to approximately **4.5 petabytes** (4.5 × 10¹⁵ bytes) when inflated.

### 2. How the Attack Works

The attack proceeds as follows:

1. **Delivery**: The attacker sends the small, compressed bomb file to the target system (e.g., via email attachment, upload endpoint, or file-sharing API).
2. **Decompression**: The victim's service automatically or manually decompresses the file — a legitimate and expected operation.
3. **Resource Exhaustion**: The decompression process expands the data exponentially, rapidly consuming:
   - **Memory (RAM)** — if the data is loaded into memory;
   - **Disk space** — if the decompressed output is written to disk;
   - **CPU** — the decompression computation itself consumes processing cycles.
4. **Denial of Service**: The system becomes unresponsive or crashes, denying service to legitimate users.

### 3. Classification

The attack fits into multiple overlapping DoS categories:

- **Resource Exhaustion DoS** (broad category): The fundamental mechanism is consuming a finite system resource until the service degrades or fails.
- **Application-Layer DoS** (OSI Layer 7): The attack exploits the application's legitimate functionality (decompression) rather than overwhelming the network or transport layers with sheer volume.
- **Single-source or distributed**: The attack can be executed from a single source due to the asymmetric resource cost — the attacker expends minimal bandwidth while the victim bears a massive processing/storage burden. This **asymmetry** is the defining characteristic of its effectiveness.
- **Potentially automated/malware-mediated**: When used as malware (e.g., decompressing itself repeatedly to fill disk), it is classified as a **worm-based DoS** or **self-replicating malware attack**.

### 4. Real-World Examples

- **42.zip (2002)**: Discovered by Mark Ramer, the canonical example.
- **Gzip bombs**: A few bytes of input can generate gigabytes of output using gzip's deflate algorithm (e.g., the `infinitext` tool).
- **PNG bombs**: A valid PNG image whose RLE-encoded data expands to terabytes.
- **Archive upload endpoints**: Many real-world services have been attacked via file upload interfaces that automatically decompress submitted archives.

### 5. Mitigations

- **Rate-limiting/decompression limits**: Enforce maximum decompressed size thresholds.
- **Resource isolation**: Use sandboxed containers with memory and disk quotas.
- **Input validation**: Reject suspicious files based on entropy analysis or compression ratio checks.
- **Asynchronous processing**: Queue decompression tasks to prevent blocking.
- **Algorithm-specific protections**: Limit recursive depth for nested archives, cap maximum inflate buffer sizes.

### 6. Conclusion

A compression bomb is a weapon in the **resource exhaustion** class of **application-layer DoS attacks**. It exploits the inherent asymmetry between the cost of generating a compressed payload and the cost of decompressing it, causing disproportionate resource consumption on the victim side. Its single-source nature and high efficacy against any service that handles compressed data make it a particularly insidious DoS technique.
