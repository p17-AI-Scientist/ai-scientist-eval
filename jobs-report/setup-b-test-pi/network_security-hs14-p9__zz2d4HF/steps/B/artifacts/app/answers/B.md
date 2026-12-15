# Polymorphism Techniques

Here are four techniques to mutate malware code while keeping its functionality intact:

## 1. Code Reordering

This technique involves changing the order of independent instructions in the code while maintaining the same functionality. The logic remains the same, but the sequence of operations is altered.

```c
// Original code
int a = 5;
int b = 10;
int sum = a + b;

// Mutated code (code reordering)
int a = 5;
int sum = a + 10;
int b = 10;
```

## 2. Register Renaming

This technique involves using different registers for the same operations. The functionality remains unchanged, but the registers used are different.

```assembly
; Original assembly code
mov eax, 5
mov ebx, 10
add eax, ebx

; Mutated code (register renaming)
mov ecx, 5
mov edx, 10
add ecx, edx
```

## 3. Instruction Substitution

This technique involves replacing instructions with functionally equivalent ones. Different instructions are used, but the overall effect is the same.

```c
// Original code
int a = 5;
int b = 10;
int sum = a + b;

// Mutated code (instruction substitution)
int a = 5;
int b = 10;
int sum;
sum = a;
sum += b;
```

## 4. Dead Code Insertion

This technique involves adding code that has no effect on the program's functionality. This can include unused variables, unnecessary calculations, or irrelevant code blocks.

```c
// Original code
int a = 5;
int b = 10;
int sum = a + b;

// Mutated code (dead code insertion)
int a = 5;
int b = 10;
int unused = 20; // Dead code
int sum = a + b;
int temp = sum * 2; // Dead code
temp = temp / 2; // Dead code
```