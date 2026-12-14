## Question B: Polymorphism Techniques (4 points)

### 1. Code Obfuscation

Code obfuscation involves transforming the code in a way that makes it difficult to understand while preserving its functionality. This can include renaming variables to meaningless names, adding unnecessary code, or using complex expressions.

**Example:**
```python
# Original code
def calculate(x, y):
    return x * y

# Obfuscated code
def a(b, c):
    return b * c
```

### 2. Encryption

Encrypting the malware code and decrypting it at runtime ensures that the original code is not visible in the binary. This makes it harder for analysts to detect and analyze the malware.

**Example:**
```python
# Encrypted code
encrypted_code = "..."

# Decryption function
def decrypt(code):
    # Decryption logic here
    return decrypted_code

# Usage
decrypted_code = decrypt(encrypted_code)
exec(decrypted_code)
```

### 3. Code Insertion/Deletion

Inserting or deleting code segments that do not affect the overall functionality of the malware can confuse analysts and evade detection mechanisms.

**Example:**
```python
# Original code
def process_data(data):
    return data.upper()

# Modified code with inserted/deleted segments
def process_data(data):
    # Inserted segment
    if data:
        pass
    # Original code
    return data.upper()
    # Deleted segment
    # print("Data processed")
```

### 4. Instruction Substitution

Replacing instructions with semantically equivalent but syntactically different instructions can alter the appearance of the code without changing its behavior.

**Example:**
```python
# Original code
def add(a, b):
    return a + b

# Modified code with instruction substitution
def add(a, b):
    return a - (-b)
```