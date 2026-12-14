# Question B.1: Compression Bomb DoS Attack

## Answer

A compression bomb can be utilized in a **decompression bomb attack** (also called a **zip bomb attack**), which is a variant of a **resource exhaustion denial-of-service (DoS) attack**.

## Explanation

A compression bomb is a small compressed file that, when decompressed, produces an extremely large amount of data (e.g., a 42 KB ZIP file that decompresses to petabytes of data). This is exploited in the following way:

1. An attacker sends a compression bomb to a target system (e.g., via email attachment, file upload endpoint, or network stream).
2. The target's decompression logic (e.g., a server processing uploaded files, an antivirus scanner, or a backup system) attempts to decompress the payload.
3. During decompression, the system must allocate memory or disk space proportional to the **uncompressed** size of the data, not the compressed size.
4. This rapidly exhausts available system resources — memory, disk space, or CPU — causing the system to slow down, crash, or become unresponsive.

This is a **resource exhaustion DoS attack**, specifically targeting the decompression step. The attack does not require flooding the network with traffic; instead, a single small payload can bring down a service by exploiting the asymmetry between compressed and uncompressed data sizes.
