# Polymorphism Techniques

1. **Code Obfuscation**:
   - **Description**: Code obfuscation transforms the code to make it difficult to understand while preserving its functionality. This can involve renaming variables to meaningless names, adding unnecessary code, or using complex expressions.
   - **Example**:
     ```c
     // Original code
     int x = 10;
     int y = 20;
     int sum = x + y;
     
     // Obfuscated code
     int a1 = 10;
     int b2 = 20;
     int c3 = a1 + b2;
     ```

2. **Code Insertion**:
   - **Description**: Code insertion involves adding benign code that does not affect the functionality of the malware. This can include adding comments, dead code, or unnecessary function calls.
   - **Example**:
     ```c
     // Original code
     void malware() {
         execute_payload();
     }
     
     // Code with insertion
     void malware() {
         // This function does nothing
         void dummy() {
             int x = 0;
         }
         execute_payload();
     }
     ```

3. **Code Reordering**:
   - **Description**: Code reordering changes the order of instructions while maintaining the same logical flow. This can involve reordering statements, functions, or blocks of code.
   - **Example**:
     ```c
     // Original code
     void malware() {
         init();
         execute_payload();
         cleanup();
     }
     
     // Reordered code
     void malware() {
         init();
         cleanup();
         execute_payload();
     }
     ```

4. **Polymorphic Code**:
   - **Description**: Polymorphic code changes its own code while keeping the original algorithm intact. This is often done using a decryption routine that changes with each instance of the malware.
   - **Example**:
     ```c
     // Original code
     void decrypt_and_execute() {
         char encrypted[] = {0x48, 0x65, 0x6C, 0x6C, 0x6F};
         for(int i = 0; i < 5; i++) {
             encrypted[i] -= 1;
         }
         execute((char*)encrypted);
     }
     
     // Polymorphic version
     void decrypt_and_execute() {
         char encrypted[] = {0x48, 0x65, 0x6C, 0x6C, 0x6F};
         for(int i = 0; i < 5; i++) {
             encrypted[i] -= 1; // This decryption routine can be changed
         }
         execute((char*)encrypted);
     }
     ```