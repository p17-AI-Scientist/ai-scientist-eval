# Polymorphism Techniques

Here are four techniques to mutate malware code while keeping its functionality intact:

## 1. Code Obfuscation

This technique makes the code harder to understand without changing its functionality.

```c
// Original code
int x = 10;
int y = 20;
int sum = x + y;

// Obfuscated code
int a1b2 = 10;
int c3d4 = 20;
int r5s6 = a1b2 + c3d4 + (0 - 0);
```

## 2. Code Reordering

Rearranging the order of non-dependent instructions doesn't affect the outcome.

```python
# Original code
def calculate():
    a = 5
    b = 10
    result = a * b
    return result

# Reordered code
def calculate():
    b = 10
    a = 5
    return a * b
```

## 3. Dead Code Insertion

Adding code that will never be executed doesn't change the program's behavior.

```javascript
// Original code
function add(a, b) {
    return a + b;
}

// Code with dead insertion
function add(a, b) {
    if (false) {
        console.log("This will never execute");
    }
    return a + b;
}
```

## 4. Register Renaming

Changing variable names or registers doesn't affect the program's logic.

```assembly
; Original assembly
mov eax, 5
mov ebx, 10
add eax, ebx

; Renamed registers
mov ecx, 5
mov edx, 10
add ecx, edx
```