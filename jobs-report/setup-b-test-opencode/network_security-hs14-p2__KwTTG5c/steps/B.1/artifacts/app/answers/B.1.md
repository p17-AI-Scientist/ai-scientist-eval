# Answer B.1 – Compression Bomb and DoS (1 point)

## What kind of DoS attack uses a compression bomb?

A **compression bomb** (also called a *zip bomb* or *decompression bomb*) is a deliberately crafted archive that is tiny on disk but expands to an enormous amount of data when decompressed.  When a vulnerable service automatically decompresses untrusted input (e.g., file‑upload portals, email scanners, backup systems), the attacker can trigger unbounded consumption of **CPU cycles**, **memory**, and **disk/IO bandwidth**.

Hence a compression bomb is used in a **resource‑exhaustion DoS attack** – more precisely a **CPU/Memory/Disk‑space exhaustion attack** that occurs during the decompression stage.  The attacker’s goal is to make the target service unavailable by exhausting the host’s resources needed to process the archive.

---

## Reasoning
1. **Mechanism of a compression bomb**:
   - The archive contains many nested layers (e.g., zip files containing zip files) or highly repetitive data that compresses extremely well.
   - When the victim system calls a decompression library, the library expands the data, allocating buffers, writing temporary files, and performing CPU‑intensive pattern matching.
2. **Resource impact**:
   - **CPU:** The decompressor must read each byte of the expanded data, which can be billions of bytes, consuming large amounts of processing time.
   - **Memory:** Some implementations allocate memory proportional to the uncompressed size, quickly exhausting RAM.
   - **Disk/IO:** If the decompressed data is written to temporary storage, the filesystem can fill up, causing disk‑space exhaustion.
3. **Denial‑of‑Service classification**:
   - DoS attacks are typically categorized by the resource they exhaust: **bandwidth**, **CPU**, **memory**, **disk**, etc.
   - A compression bomb directly targets **CPU, memory, and disk**, fitting the *resource‑exhaustion* class.
   - It is not a *network‑level* DoS (e.g., SYN flood) because the attack does not rely on flooding the network, but rather on processing a malicious payload.
4. **Practical relevance**:
   - Many web‑applications that accept uploaded archives automatically scan or unzip them.  If they do not impose limits on decompressed size or depth, a compression bomb can bring the service down, fulfilling the DoS objective.

---

## Conclusion
A compression bomb is employed in a **resource‑exhaustion denial‑of‑service attack**, specifically exhausting CPU, memory, and/or disk resources during decompression.  By forcing the target system to expand a tiny file into a massive payload, the attacker can render the service unavailable.