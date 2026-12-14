# Question B.1: Compression Bomb and DoS

**Answer:** A compression bomb is used in a **resource‑exhaustion denial‑of‑service (DoS) attack** – specifically an **compression‑decompression (or “decompression”) bomb attack** that consumes excessive CPU, memory, and/or disk space when the victim system attempts to decompress the file.

---

## Reasoning

1. **Definition of a compression bomb**
   - It is a deliberately crafted archive (e.g., ZIP, GZIP, RAR) that is tiny in size on disk but expands to an enormous amount of data when decompressed (often gigabytes or terabytes).
   - The expansion can be exponential because the archive may contain many layers of nested compressed files.

2. **What the victim does**
   - A server, email gateway, antivirus scanner, or any application that automatically extracts or inspects incoming archives will invoke a decompression routine on the received file.
   - Decompression requires CPU cycles to process the compression algorithm and memory/disk space to hold the resulting data.

3. **Effect on the victim system**
   - **CPU exhaustion:** The decompression algorithm runs far longer than expected, monopolising processor time.
   - **Memory exhaustion:** If the decompressor buffers the expanded data, it can consume all available RAM.
   - **Disk‑space exhaustion:** When the decompressed output is written to disk (e.g., temporary extraction directories), it can fill the storage volume.
   - Once any of these resources are saturated, legitimate requests cannot be processed, resulting in a denial of service.

4. **Classification of the attack**
   - In the taxonomy of DoS attacks, the primary vector is *resource exhaustion* (CPU, memory, storage).  The compression bomb is the payload that triggers the exhaustion.
   - It is not a network‑level flooding attack (e.g., SYN flood) nor an application‑logic bug exploit; the attack’s goal is to overwhelm system resources through **maliciously crafted input data**.

5. **Typical contexts**
   - Email servers that automatically scan attachments.
   - Web services that accept user‑uploaded archives for processing (e.g., image‑processing pipelines, CI build systems).
   - Antivirus or malware‑analysis sandboxes that decompress files for inspection.

In all of these contexts, the compression bomb causes a **decompression‑based resource‑exhaustion DoS**.

---

**Conclusion**: A compression bomb is employed in a *resource‑exhaustion denial‑of‑service* attack, where the victim’s decompression routine exhausts CPU, memory, or disk resources, effectively rendering the service unavailable.
