# B.1 – Compression bomb and the type of DoS attack it enables (1 point)

A **compression bomb** (often called a *zip bomb*) is a deliberately crafted archive that expands to an astronomically large size when decompressed, while its compressed representation is only a few kilobytes.  
When a system automatically decompresses files it receives (e.g., mail gateways, web‑application upload handlers, antivirus scanners), the bomb forces the system to allocate **vast amounts of CPU, memory and disk space** to perform the expansion.

### Attack classification  

| Layer | Mechanism | Resulting effect |
|-------|-----------|------------------|
| **Application layer** (OSI Layer 7) | The victim program (mail server, file‑upload service, scanner) is instructed to **decompress** the supplied archive. | The program consumes excessive CPU cycles, exhausts RAM or disk, and eventually becomes unresponsive or crashes. |

Thus, a compression bomb is a classic example of an **application‑layer resource‑exhaustion DoS attack**.  
It does **not** rely on network‑level flooding (e.g., SYN flood) but on abusing the target’s **processing of user‑provided data** to drain its computational resources.

### Reasoning  

1. **Input‑based trigger** – The attacker sends a normal‑looking compressed file; no abnormal network traffic volume is required.  
2. **Exponential expansion** – Modern compressors can achieve compression ratios of > 10⁶ : 1. A 42 KB zip bomb can expand to > 4 TB, demanding far more memory and I/O than the host can provide.  
3. **Resource exhaustion** – The victim must allocate buffers, write decompressed data, and run the decompression algorithm. This saturates CPU, RAM and storage, causing denial of service to legitimate users.  

Consequently, a compression bomb is employed in a **resource‑exhaustion denial‑of‑service attack at the application layer**.
