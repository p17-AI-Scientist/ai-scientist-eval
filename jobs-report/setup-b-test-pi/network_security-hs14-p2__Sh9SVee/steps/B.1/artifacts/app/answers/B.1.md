# Denial of Service – Question B.1

**Question:** *A compression bomb is a tool that can be utilized in what kind of DoS attack?*

---

## Answer
A **compression bomb** (also known as a *zip bomb*) is employed in a **resource‑exhaustion denial‑of‑service (DoS) attack**.  The attack targets the **computational and storage resources** of the victim system that attempts to decompress the file.

### Reasoning
1. **Definition of a compression bomb**
   - It is a file (commonly a zip, gz, or other archive) that is highly compressed such that a *tiny* on‑disk size expands to a *massive* size when decompressed (e.g., a 42 KB zip that expands to > 4 GB).
2. **Mechanism of the attack**
   - When the victim system – for example, a mail server, web‑application file‑upload filter, antivirus scanner, or backup service – automatically decompresses any received archive, the decompression routine must allocate memory, CPU cycles, and temporary storage proportional to the *expanded* size.\   - The enormous expansion forces the system to consume **all available RAM, disk space, or CPU time**, causing legitimate processes to be starved and eventually leading to a service outage.
3. **Classification of the DoS type**
   - The impact is not a network‑level flood (e.g., SYN flood) but a **service‑level exhaustion** caused by excessive **resource consumption**.
   - In the standard DoS taxonomy this belongs to the **“resource‑exhaustion”** category, sometimes further described as **application‑layer DoS** because it exploits the logic of the application that processes the archive.
4. **Examples of affected components**
   - Email gateways that scan attachments.
   - Web servers that unpack uploaded archives for inspection.
   - Antivirus engines that decompress files before scanning.
   - Backup systems that expand archives for storage verification.

Therefore, a compression bomb is a tool used to mount a **resource‑exhaustion (application‑layer) DoS attack**.
