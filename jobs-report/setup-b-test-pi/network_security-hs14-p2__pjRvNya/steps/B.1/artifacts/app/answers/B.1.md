# Question B.1: Compression Bomb and DoS Attacks

## Answer

A compression bomb can be utilized in a **decompression bomb** (also known as a **resource exhaustion** or **CPU/memory exhaustion**) denial-of-service attack. More specifically, it is a form of **CPU exhaustion DoS attack** that exploits the decompression algorithm's resource consumption.

### How It Works

A compression bomb (e.g., a **zip bomb** or **gzip bomb**) is a small compressed file that, when decompressed, expands into an extremely large amount of data. For example:

- A zip bomb might be a few kilobytes in size but decompresses into **terabytes** of data.
- The most famous example, **42.zip**, is a 42 KB archive that decompresses to approximately **4.5 petabytes** of data.

When a server or service processes this file (e.g., by accepting it as an uploaded file, email attachment, or feed), the decompression process consumes excessive:

1. **CPU cycles** — decompressing the data requires significant computation.
2. **Memory (RAM)** — if the decompressed content is held in memory, it can exhaust available RAM.
3. **Disk I/O and storage** — if the decompressed data is written to disk, it can fill up storage.

### Classification

This is best classified as a **resource exhaustion DoS attack**. It can also be categorized under:

- **Application-layer (Layer 7) DoS** — since the attack exploits the behavior of a specific application (e.g., a web server accepting uploads, an email gateway processing attachments, a web proxy decompressing responses).
- **Cryptographic/computational DoS** — specifically exploiting the asymmetry between the low cost of creating the compressed payload and the high cost of decompressing it.

### Real-World Example

The [gzip bomb](https://en.wikipedia.org/wiki/Bzip#Bombing) (or "bunzip2 bomb") exploits the same principle: a small bzip2-compressed file expands to an enormous size. A 4 KB bzip2 file can decompress to 4 PB of data, consuming massive CPU and memory resources on a system attempting to decompress it.

### Mitigations

- Limit file upload sizes.
- Set time and memory limits on decompression operations.
- Use sandboxed environments for processing untrusted compressed files.
- Monitor decompression ratios for anomalies.
