# Answer B.1 – Compression Bomb and DoS (1 point)

**Question:** *A compression bomb is a tool that can be utilized in what kind of DoS attack?*

---

### Definition of a compression bomb
A compression bomb (also called a *zip bomb* or *decompression bomb*) is a deliberately crafted archive that is **extremely small in its compressed form** but expands to an enormous amount of data when decompressed.  Typical examples are a few kilobytes long ZIP file that yields gigabytes or even terabytes of output.

### Mechanism of the attack
1. **Decompression step** – The victim system (e.g., an email gateway, file‑upload service, or antivirus scanner) automatically extracts the archive.
2. **Resource consumption** – During extraction the system must allocate CPU cycles to perform the decompression algorithm and allocate memory/disk space to hold the uncompressed data.
3. **Exhaustion** – Because the uncompressed payload is orders of magnitude larger than the compressed size, the process quickly consumes all available resources (CPU, RAM, and/or disk).  Once resources are exhausted, the service cannot continue handling legitimate requests, effectively causing a denial of service.

### Classification of the DoS variant
The essential property of a compression bomb is **resource exhaustion**.  It does **not** rely on network‑layer flooding (e.g., SYN flood) or protocol‑level misuse; instead it overwhelms the **computational and storage resources** of the target host.

Therefore, a compression bomb is used in a **resource‑exhaustion DoS attack**, often described more specifically as a **CPU/Memory/Disk‑exhaustion (decompression) DoS**.

---

**Answer:** *A compression bomb is employed in a resource‑exhaustion denial‑of‑service attack, where decompression of the malicious archive consumes excessive CPU, memory, and/or disk space, rendering the service unavailable.*