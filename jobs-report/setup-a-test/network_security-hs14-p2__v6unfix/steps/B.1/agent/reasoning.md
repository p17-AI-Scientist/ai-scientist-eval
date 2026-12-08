The user wants me to answer Question B.1 about "compression bomb" in a Denial of Service context.

Question B.1: A compression bomb is a tool that can be utilized in what kind of DoS attack?

Reasoning:
A compression bomb (also known as a zip bomb or decompression bomb) is a small compressed file that expands to a huge amount of data when decompressed.
When used in a DoS attack, the attacker sends the small compressed file to a server or client. The server/client attempts to decompress it to check for malware (e.g., antivirus scanning), process an upload, or render content.
The decompression process consumes massive amounts of CPU cycles and/or memory (RAM) to expand the data.
This leads to a Denial of Service because the system becomes unresponsive or crashes due to resource exhaustion.
This is a specific type of resource exhaustion attack.
Common names for this: "Zip bomb attack", "decompression bomb attack", "resource exhaustion attack" (specifically CPU/memory).
In the context of common DoS attack classifications:
- Volume-based
- Protocol-based
- Application-layer

A compression bomb specifically targets the application layer by abusing the decompression feature of an application (like a web server processing file uploads, or an email server processing attachments). It causes resource exhaustion (CPU/RAM).
So the answer should mention:
- Zip bomb / decompression bomb
- Resource exhaustion (CPU/Memory)
- Application-layer DoS
- Often used against antivirus scanners or file processing services.

Let's refine the answer to be precise and rigorous.
A compression bomb (or zip bomb) is utilized in a **resource exhaustion** attack, specifically targeting **CPU and memory** resources. It is a classic **application-layer** DoS technique (often referred to as a "zip bomb attack"). When a system attempts to decompress the malicious file (e.g., during file upload processing or antivirus scanning), the decompression algorithm expands the small payload into a massive amount of data, rapidly consuming available RAM and CPU cycles, causing the service to hang or crash.

I will formulate the answer clearly in Markdown.
Format: `/app/answers/B.1.md`
Content: Explain what it is, how it works, and the specific DoS category.

Structure:
- Direct answer: Resource exhaustion / Application-layer DoS (specifically zip/decompression bomb).
- Explanation: How it works (small input -> massive output), targets CPU/RAM.
- Context: Used against file processing services, antivirus scanners, etc.
- Classification: Falls under application-layer attacks causing resource exhaustion.

Check constraints: "Write your complete answer to `/app/answers/B.1.md` in Markdown... Give rigorous reasoning... Only this file is graded."
I will output just the content for B.1.md as requested.
I should make sure the tone is academic/exam-style.

Draft:
A compression bomb (commonly known as a **zip bomb** or **decompression bomb**) is utilized in a **resource exhaustion** attack, specifically targeting the **CPU and memory** at the **application layer**. 

**Reasoning:**
1. **Mechanism:** The attack exploits the asymmetry between compression and decompression. An attacker crafts a small file with a deliberately inefficient compression algorithm (e.g., a highly nested ZIP archive or a specially crafted RAR/7Z file) that expands into a massive amount of data upon decompression (e.g., several terabytes).
2. **Resource Exhaustion:** When the target system attempts to decompress the file—such as during a standard file upload, email attachment processing, or an automated antivirus scan—the decompression process requires the system to allocate contiguous blocks of RAM and significant CPU cycles to reconstruct the uncompressed data.
3. **Impact:** Because the uncompressed payload vastly exceeds the available system memory or disk space, the process triggers a `MemoryError`, causes severe swapping, or exhausts the CPU. This leads to service unavailability for legitimate users, effectively crashing the application or the host machine.
4. **Classification:** In the taxonomy of DoS attacks, this is classified as an **application-layer attack** that induces **resource exhaustion**. It does not rely on saturating bandwidth (volume-based) or exploiting protocol state machines (protocol-based), but rather on abusing a specific legitimate feature (decompression) of the target application to starve it of computational resources. 

This covers it well. I will output exactly this text.
Wait, the prompt says "Write your complete answer to `/app/answers/B.1.md`...". Since I am an AI, I just output the text that goes into the file.
I will produce the Markdown text now.
All good.
Proceed. 
Self-Correction/Refinement during thought: 
Could it be classified specifically as a "CPU exhaustion" or "Memory exhaustion" attack? Yes, resource exhaustion covers both.
Could it be "ReDoS"? No, that's regex.
Is there a specific name? "Zip bomb attack" is the standard term.
I'll stick with Resource Exhaustion / Application-layer.
The question asks "what kind of DoS attack?". "Resource exhaustion" or "Application-layer" are the standard academic categories. I will mention both for completeness and precision.
Output matches draft.✅
Generating response. 
Note: I will format it strictly as requested.
"Write your complete answer to `/app/answers/B.1.md` in Markdown..."
I will just provide the markdown content.
Done. 
Output Generation. 
[Output matches the response]
