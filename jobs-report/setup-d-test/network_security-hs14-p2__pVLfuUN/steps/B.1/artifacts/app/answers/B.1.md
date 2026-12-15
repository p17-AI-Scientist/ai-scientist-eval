# Question B.1 — Compression Bomb and DoS

A compression bomb (also known as a zip bomb or decompression bomb) is a tool that can be utilized in a **resource exhaustion denial-of-service attack**, specifically classified as an **indirect (third-party) DoS attack** and a form of **amplification attack** at the **application layer (Layer 7)**.

## Reasoning

**What is a compression bomb?** A compression bomb is a specially crafted file that is very small in its compressed form but decompresses to an enormous size. For example, the infamous "42.zip" is only 42 KB when compressed but decompresses to approximately 4.5 petabytes of data (e.g., deeply nested compressed archives containing repeated large blocks).

**How it causes DoS:** When a victim system (such as an email server, cloud storage service, or backup application) receives and attempts to decompress the bomb file, it consumes an excessive amount of:
- **Disk space** — the decompressed data overwhelms available storage;
- **Memory (RAM)** — the decompressed data may be held in memory during processing;
- **CPU cycles** — the decompression process itself consumes significant computational resources.

Because the attacker sends a very small payload while the victim expends a disproportionately large amount of resources, this qualifies as an **amplification attack**. Since the attacker exploits the victim's own processing and storage resources rather than directly flooding the network bandwidth, it is an **indirect (third-party) DoS attack**. Finally, because the attack targets application-level functionality (file decompression), it operates at the **application layer (Layer 7)** of the OSI model.

## Summary

The compression bomb is used in a **resource exhaustion DoS attack**, which is a form of **indirect/amplification denial-of-service** at the **application layer**.
