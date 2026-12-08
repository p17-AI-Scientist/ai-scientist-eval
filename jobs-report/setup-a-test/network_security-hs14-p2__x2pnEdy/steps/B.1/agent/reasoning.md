The user wants me to answer a question from a university "Network Security" exam.
Question B.1 asks about the type of DoS attack where a "compression bomb" is used.
I need to write the answer to `/app/answers/B.1.md`.

Key concepts:
- Compression bomb (e.g., zip bomb)
- DoS attack types
- Resource exhaustion (CPU, memory, disk space)
- Decompression attacks

A compression bomb is a file that is small in size but expands to a huge size when uncompressed.
This is used to exhaust resources on the receiving system.
Specifically, when the system tries to process the file (decompress it), it consumes excessive disk space, memory, or CPU cycles.
This falls under resource exhaustion DoS.
Common names for this type of attack:
- Resource exhaustion
- Decompression bomb attack
- Zip bomb attack
- Application-layer DoS (since it often targets specific applications that handle file uploads, like email servers, cloud storage, etc.)

The most precise classification is a **resource exhaustion** attack, often specifically targeting the **decompression** process. It's an application-layer DoS vector.

Let's structure the answer:
1. Identify the attack type: Resource exhaustion / Decompression bomb attack.
2. Explain how it works: A small file that expands to consume massive resources upon decompression.
3. Explain the impact: Exhausts disk space, memory, or CPU, causing the service to become unavailable.
4. Mention common targets: Email servers, file transfer services, cloud storage.

I will write a concise, rigorous answer.

Format: Markdown file content.
Path: `/app/answers/B.1.md`

Content:
A compression bomb is utilized in a **resource exhaustion** DoS attack, specifically often referred to as a **decompression bomb attack** or **zip bomb attack**.

Reasoning:
1. A compression bomb is a file designed to be very small in compressed size but expand to an extremely large size when decompressed (e.g., a few kilobytes expanding to petabytes).
2. When a victim system processes or attempts to decompress this file, it consumes excessive system resources such as disk space, RAM, or CPU cycles.
3. This rapid consumption of resources exhausts the system's capacity to handle legitimate requests, rendering the service unavailable to other users.
4. This is typically an application-layer DoS attack, as it exploits the logic of specific software components responsible for handling file uploads, email attachments, or data processing.

I will ensure the answer is direct and fits the "written exam" style.
Check points: 1 point.
I'll keep it concise but explanatory.
Final check of the question: "A compression bomb is a tool that can be utilized in what kind of DoS attack?"
Answer: Resource exhaustion / Decompression bomb.
I will write the answer now. 
I will output just the markdown content as requested.
Wait, the prompt says "Write your complete answer to `/app/answers/B.1.md` in Markdown...". Since I cannot actually write files, I will just output the text that should go into the file. The system prompt says "Your reply is saved verbatim as that file." So I just output the markdown text.

Structure:
**Answer:**
A compression bomb is utilized in a **resource exhaustion** DoS attack, commonly classified as a **decompression bomb attack** (or zip bomb attack).

**Explanation:**
A compression bomb is a maliciously crafted file that is extremely small when compressed but expands to an enormous size upon decompression. When a target system attempts to process, store, or decompress this file, it rapidly consumes critical system resources such as **disk space, memory (RAM), or CPU cycles**. This sudden spike in resource consumption exhausts the system's capacity to process legitimate traffic, causing a Denial of Service. This technique is typically deployed at the **application layer**, targeting services that handle file uploads, email attachments, or data archives, as it exploits the resource-intensive nature of decompression algorithms without requiring high network bandwidth. 
This covers it well. I will output exactly this. 
Proceeds. 
Self-Correction/Refinement during thought: 
Is there a more specific term? "Zip bomb" is the specific tool, but the attack type is "resource exhaustion" or "application-layer DoS via resource exhaustion". I'll stick with resource exhaustion/decompression bomb. It's accurate.
The prompt asks "what kind of DoS attack?". 
I will state: Resource exhaustion / Application-layer DoS (Decompression bomb).
I'll format it clearly.
Ready. 
Output matches the response. 
Proceeds. 
[Output Generation] -> matches the refined text. 
Note: I will ensure the formatting matches the request. "Write your complete answer to `/app/answers/B.1.md` in Markdown...". I will just provide the markdown content.
Done. 
Output Generation. 
(Self-Correction/Verification during generation prep)
Wait, the prompt says "You are taking a written university 'Network Security' exam." and "Only this file is graded."
I will just output the markdown text.
Content:
**Answer:**
A compression bomb is utilized in a **resource exhaustion** DoS attack, specifically known as a **decompression bomb attack** (or application-layer resource exhaustion).

**Reasoning:**
1. **Mechanism**: A compression bomb is a file engineered to have a minimal compressed size but an exponentially large uncompressed size (e.g., a few kilobytes expanding to petabytes). 
2. **Resource Consumption**: When a server or application attempts to process, validate, or decompress the file, it forces the system to allocate massive amounts of **disk space, memory (RAM), or CPU cycles**.
3. **DoS Impact**: This rapid and uncontrollable consumption of system resources exhausts the target's capacity to handle legitimate requests, effectively causing a Denial of Service. 
4. **Classification**: This is classified as an **application-layer DoS** attack because it targets the specific logic of software components (e.g., email gateways, cloud storage APIs, or media servers) responsible for handling file transfers, rather than overwhelming the network bandwidth itself.
This is solid. I will output it. 
Proceeds. 
[Output Generation] -> *Proceeds*
