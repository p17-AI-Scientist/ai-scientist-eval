```markdown
# Question B: Polymorphism Techniques (4 points)

Polymorphism in malware refers to the ability of malicious code to change its appearance while maintaining its original functionality. This technique is used to evade detection by antivirus software and other security measures. Below are four techniques to achieve polymorphism in malware, along with short code examples for each.

## 1. Code Obfuscation

Code obfuscation involves transforming the code into a form that is difficult to understand while keeping its functionality intact. This can be done by renaming variables, adding unnecessary code, or using complex expressions.

**Example:**
```python
# Original code
def calculate(x, y):
    return x + y

# Obfuscated code
def _0x42(x, y):
    return eval(f"{x} + {y}")
```

## 2. Encryption

Malware can encrypt its code and include a decryption routine within the malware itself. The decryption routine is used to decrypt the encrypted code at runtime, making it difficult for static analysis tools to detect the malware.

**Example:**
```python
# Encrypted payload
encrypted_payload = b'\x12\x34\x56\x78\x9a\xbc\xde\xf0'

# Decryption routine
def decrypt(payload, key):
    decrypted = bytearray(len(payload))
    for i in range(len(payload)):
        decrypted[i] = payload[i] ^ key
    return decrypted

# Decrypt the payload
key = 0x55
decrypted_payload = decrypt(encrypted_payload, key)
```

## 3. Code Insertion/Deletion

This technique involves inserting or deleting code segments that do not affect the overall functionality of the malware. This can include adding dead code, changing the order of instructions, or inserting junk instructions.

**Example:**
```python
# Original code
def malicious_function():
    print("Malicious activity")

# Modified code with inserted junk instructions
def malicious_function():
    x = 0
    for i in range(1000):
        x += i
    print("Malicious activity")
    y = 100
    while y > 0:
        y -= 1
```

## 4. Register Reuse

Register reuse involves changing the registers used in the code without altering the logic. This can make the code look different to static analysis tools while maintaining the same functionality.

**Example:**
```assembly
; Original code
mov eax, 10
add eax, 20
mov ebx, eax

; Modified code with register reuse
mov ecx, 10
add ecx, 20
mov edx, ecx
```

These techniques demonstrate how malware can be mutated to evade detection while preserving its core functionality. Each method adds a layer of complexity that makes it harder for security tools to identify and mitigate the threat.
```
