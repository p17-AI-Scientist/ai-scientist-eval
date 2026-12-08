

# Answer to Question G

To determine the number of times the state $\sigma_1 = \sigma_{zero}[x \mapsto -1][y \mapsto 3]$ appears in the derivation tree, we trace the execution of the program from the initial state $\sigma_0 = \sigma_{zero}[x \mapsto 1]$ and explicitly list every transition node where $\sigma_1$ occurs on either the left-hand side (input) or right-hand side (output).

### 1. Execution Trace to Reach $\sigma_1$
Starting from $\sigma_0$:
- The outer loop condition $y=0$ is true.
- The inner loop condition $x>0$ is true ($1 > 0$).
- The body executes sequentially:
  1. $x := x - 2$ transforms $\sigma_0$ into $\sigma_A = \sigma_{zero}[x \mapsto -1]$.
  2. $y := y + 3$ transforms $\sigma_A$ into $\sigma_1$ (where $x=-1, y=3$).
- The inner loop checks $x>0$ in $\sigma_1$. Since $-1 \ngtr 0$, the condition is false and the inner loop terminates, yielding $\sigma_1$.
- The outer loop checks $y=0$ in $\sigma_1$. Since $3 \neq 0$, the condition is false and the outer loop terminates, yielding $\sigma_1$.

### 2. Counting Appearances in the Derivation Tree
We examine each rule application in the tree:

1. **Assignment ($y := y + 3$):** 
   $$\frac{}{\langle y \texttt{ := } y + 3, \sigma_A \rangle \to \sigma_1} \quad (\text{Ass}_{NS})$$
   $\sigma_1$ appears **1 time** (on the right).

2. **Sequence:** 
   $$\frac{\langle x \texttt{ := } x - 2, \sigma_0 \rangle \to \sigma_A \quad \langle y \texttt{ := } y + 3, \sigma_A \rangle \to \sigma_1}{\langle x \texttt{ := } x - 2 \texttt{;} y \texttt{ := } y + 3, \sigma_0 \rangle \to \sigma_1} \quad (\text{Seq}_{NS})$$
   $\sigma_1$ appears **1 time** (on the right).

3. **Inner While Loop (Entry):** 
   $$\frac{\langle x \texttt{ := } x - 2 \texttt{;} y \texttt{ := } y + 3, \sigma_0 \rangle \to \sigma_1 \quad \langle \texttt{while } x > 0 \texttt{ do } B, \sigma_1 \rangle \to \sigma_1}{\langle \texttt{while } x > 0 \texttt{ do } B, \sigma_0 \rangle \to \sigma_1} \quad (\text{WhT}_{NS})$$
   $\sigma_1$ appears **1 time** (on the right of the conclusion).

4. **Inner While Loop (Recursive Check & Termination):** 
   The recursive call checks the condition in $\sigma_1$. Since $x=-1$, it fails and applies $\text{WhF}_{NS}$:
   $$\frac{}{\langle \texttt{while } x > 0 \texttt{ do } B, \sigma_1 \rangle \to \sigma_1} \quad (\text{WhF}_{NS})$$
   $\sigma_1$ appears **2 times** (once on the left, once on the right).

5. **Outer While Loop (Entry):** 
   $$\frac{\langle \texttt{while } x > 0 \texttt{ do } B, \sigma_0 \rangle \to \sigma_1 \quad \langle \texttt{while } y = 0 \texttt{ do } W_x, \sigma_1 \rangle \to \sigma_1}{\langle \texttt{while } y = 0 \texttt{ do } W_x, \sigma_0 \rangle \to \sigma_1} \quad (\text{WhT}_{NS})$$
   $\sigma_1$ appears **1 time** (on the right of the conclusion).

6. **Outer While Loop (Recursive Check & Termination):** 
   The recursive call checks the condition in $\sigma_1$. Since $y=3$, it fails and applies $\text{WhF}_{NS}$:
   $$\frac{}{\langle \texttt{while } y = 0 \texttt{ do } W_x, \sigma_1 \rangle \to \sigma_1} \quad (\text{WhF}_{NS})$$
   $\sigma_1$ appears **2 times** (once on the left, once on the right).

### 3. Conclusion
Summing all occurrences across the derivation tree:
- Right-hand side appearances: $1 + 1 + 1 + 1 = 4$
- Left-hand side appearances: $1 + 1 = 2$
- Total appearances: $4 + 2 = 6$? Wait, let's recount carefully:
  1. RHS of $y:=y+3$
  2. RHS of sequence
  3. RHS of inner while entry
  4. LHS of inner while recursive
  5. RHS of inner while recursive
  6. RHS of outer while entry
  7. LHS of outer while recursive
  8. RHS of outer while recursive
  
Total = 8.

**Final Answer:** 8