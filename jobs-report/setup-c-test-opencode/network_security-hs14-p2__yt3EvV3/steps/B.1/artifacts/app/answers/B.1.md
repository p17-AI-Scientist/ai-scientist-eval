# Question B.1: Compression Bomb and DoS Attack Type

## Answer: A compression bomb is used in a **resource exhaustion DoS attack** (also called a resource depletion attack).

## Reasoning

A **compression bomb** (also known as a **zip bomb** or **decompression bomb**) is a small compressed file engineered to expand to an enormous size when decompressed. For example, a file of just a few megabytes could decompress into multiple terabytes of data.

This tool is utilized in a **resource exhaustion DoS attack**, where the attacker's goal is to exhaust critical system resources — **CPU, memory (RAM), disk space, or network bandwidth** — rendering the target service unavailable to legitimate users.

### How the Attack Works

1. The attacker sends the small compressed payload to the target (via email, file upload, network stream, etc.).
2. The target system attempts to decompress the file as part of normal processing (e.g., antivirus scanning, email attachment handling, file serving).
3. The decompression process rapidly consumes excessive:
   - **Memory (RAM)** — the expanded data must be held during or after decompression
   - **CPU** — the decompression algorithm performs many operations
   - **Disk space** — if the output is written to disk
   - **Network bandwidth** — the small payload traverses the network, consuming minimal ingress bandwidth but causing massive resource consumption on the target

### Classification

This is fundamentally a **resource exhaustion attack** because the attacker achieves denial of service not by flooding the network with traffic, but by exploiting the algorithmic properties of data compression to cause disproportionate resource consumption. It can also be viewed as a form of **algorithmic complexity attack** (or **algorithmic attack**), since it exploits a disparity between input size and computational/output cost.
