# Denial‑of‑Service – Compression Bomb (1 point)

**Question**: *A compression bomb is a tool that can be utilized in what kind of DoS attack?*  

---

## Answer
A **compression bomb** (also called a *decompression bomb*) is used in a **resource‑exhaustion Denial‑of‑Service attack**, specifically one that exhausts **CPU, memory and/or disk storage** when the victim system attempts to decompress the file.

### Reasoning
1. **Definition** – A compression bomb is a file that is stored in an extremely compact form (e.g., a ZIP or GZIP archive) but expands to an enormous amount of data (often gigabytes or terabytes) when decompressed.
2. **Triggering the attack** – An attacker delivers the bomb to a service that automatically processes or scans incoming files (email gateways, antivirus scanners, web‑application upload handlers, etc.).
3. **Resource consumption** – The decompression algorithm must allocate memory for the output and perform many CPU‑intensive operations.  The resulting data may also consume massive disk space if the service writes the decompressed content to storage.
4. **Denial‑of‑Service effect** – The victim’s system can become unresponsive or crash because it runs out of:
   - **CPU cycles** (the decompression routine runs for a long time),
   - **RAM** (the ballooning buffer cannot fit in memory), or
   - **Disk space** (the expanded file cannot be stored).
   This prevents the system from handling legitimate requests, achieving a denial‑of‑service.

Thus, a compression bomb is a tool for a **resource‑exhaustion DoS attack** (often classified under *CPU‑/memory‑/disk‑exhaustion attacks*).