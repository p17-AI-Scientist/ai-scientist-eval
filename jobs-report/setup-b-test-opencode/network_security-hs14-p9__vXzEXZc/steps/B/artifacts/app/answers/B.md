1. **Code Obfuscation**:
   - This technique makes the code harder to understand without changing its functionality.
   - Example: Using meaningless variable names and adding unnecessary operations.

```c
// Original code
int x = 10;
int y = 20;
int sum = x + y;

// Obfuscated code
int a1b2 = 10;
int c3d4 = 20;
int result = a1b2 + c3d4 + 0 - 0;
```

2. **Code Reordering**:
   - Rearranging the order of non-dependent instructions.
   - Example: Changing the order of independent statements.

```c
// Original code
void func() {
    printf("Start\n");
    int x = calculate();
    printf("End\n");
}

// Reordered code
void func() {
    int x = calculate();
    printf("Start\n");
    printf("End\n");
}
```

3. **Dead Code Insertion**:
   - Adding code that will never be executed.
   - Example: Adding unreachable code blocks.

```c
// Original code
if (condition) {
    do_something();
}

// With dead code
if (condition) {
    do_something();
} else {
    // This code will never execute
    int x = 10;
    while (x > 0) {
        x--;
    }
    unreachable_function();
}
```

4. **Instruction Substitution**:
   - Replacing instructions with functionally equivalent ones.
   - Example: Using bitwise operations instead of arithmetic.

```c
// Original code
int multiply_by_two(int x) {
    return x * 2;
}

// Substituted code
int multiply_by_two(int x) {
    return x << 1;
}
```