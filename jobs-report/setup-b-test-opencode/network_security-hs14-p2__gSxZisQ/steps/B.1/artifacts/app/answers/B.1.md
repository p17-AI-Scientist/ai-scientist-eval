# Answer B.1: Compression Bomb and DoS Attack

A compression bomb (also known as a **zip bomb** or **decompression bomb**) can be utilized in a **resource exhaustion Denial-of-Service (DoS) attack**.

## Explanation

A compression bomb is a small, maliciously crafted compressed file (or sequence of compressed data) that decompresses into an extraordinarily large amount of data. For example, the well-known "42.zip" file is only 42 bytes but declares a decompressed size of 4.5 petabytes.

When a service decompresses such a file, it attempts to allocate resources proportional to the decompressed output, leading to one or more of the following resource exhaustion vectors:

### 1. **Disk Space Exhaustion**
The decompressed data fills the available storage, leaving no room for legitimate operations. This is the most commonly cited effect.

### 2. **Memory Exhaustion**
If the decompression process loads the entire decompressed content into RAM (as is typical for in-memory decompressors), the system's memory is exhausted, causing out-of-memory (OOM) crashes or severe swapping.

### 3. **CPU Exhaustion**
The decompression process itself consumes significant CPU cycles proportional to the compressed payload, potentially starving other processes of processing time.

## Attack Classifications

This type of attack falls under the broader category of **resource exhaustion DoS** and can manifest in several specific attack scenarios:

### Application-Layer DoS
When a server accepts compressed file uploads (e.g., email servers processing compressed email attachments, cloud storage services, archive file hosting services, backup services), the attacker uploads a compression bomb. The server's resource consumption during decompression spikes dramatically, rendering it unable to serve legitimate requests.

### Log and Data Ingestion DoS
Services that ingest, parse, or decompress incoming data streams (e.g., log aggregation systems, data processing pipelines, message queues) can be overwhelmed when fed compression bombs through their input channels.

### Archive Processing Services
Any online service that decompresses uploaded archives (ZIP, RAR, 7z, GZ, etc.) — such as file sharing platforms, e-commerce sites, or web application upload forms — is vulnerable.

## Prevention
Prevention typically involves:
- **Decompression depth/size limits** — aborting decompression when the expanded data exceeds a safe threshold.
- **Resource quotas** — capping CPU, memory, and storage per decompression operation.
- **Input validation** — rejecting suspiciously compressed payloads before decompression begins.

## Conclusion

A compression bomb is used in a **resource exhaustion DoS attack** — specifically targeting **storage, memory, and/or CPU** resources during the decompression of maliciously crafted compressed data fed to a service that processes such files.
