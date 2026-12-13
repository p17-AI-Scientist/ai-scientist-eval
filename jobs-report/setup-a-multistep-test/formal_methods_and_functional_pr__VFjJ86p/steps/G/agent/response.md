

files/app/answers/G.md
To determine the number of times the state $\sigma_{target} = \sigma_{zero}[x \mapsto -1][y \mapsto 3]$ appears in the derivation tree, we trace the execution of the program starting from $\sigma_0 = \sigma_{zero}[x \mapsto 1]$.

**1. State Definitions**
- Initial state: $\sigma_0(x) = 1, \sigma_0(y) = 0$.
- State in question: $\sigma_{target}(x) = -1, \sigma_{target}(y) = 3$.
- Intermediate state: $\sigma_{mid}(x) = -1, \sigma_{mid}(y) = 0$.

**2. Derivation Trace**
The program execution proceeds as follows:
1.  **Outer Loop Entry:** The condition $y=0$ is true in $\sigma_0$. The outer loop rule $\text{WhT}_{NS}$ is applied. The premise is $\langle S_{in}, \sigma_0 \rangle \to \sigma_{target}$.
2.  **Inner Loop Entry:** The condition $x>0$ is true in $\sigma_0$. The inner loop rule $\text{WhT}_{NS}$ is applied. The premise is $\langle S_{body}, \sigma_0 \rangle \to \sigma_{target}$.
3.  **Body Execution:** The sequence $x := x - 2; y := y + 3$ is executed.
    -   First assignment: $\langle x := x - 2, \sigma_0 \rangle \to \sigma_{mid}$.
    -   Second assignment: $\langle y := y + 3, \sigma_{mid} \rangle \to \sigma_{target}$.
4.  **Inner Loop Termination:** The inner loop is re-evaluated in $\sigma_{target}$. The condition $x>0$ is false ($-1 > 0$). The rule $\text{WhF}_{NS}$ applies directly: $\langle S_{in}, \sigma_{target} \rangle \to \sigma_{target}$.
5.  **Outer Loop Termination:** The outer loop is re-evaluated in $\sigma_{target}$. The condition $y=0$ is false ($3 = 0$). The rule $\text{WhF}_{NS}$ applies directly: $\langle \text{while } y=0 \dots, \sigma_{target} \rangle \to \sigma_{target}$.

**3. Counting Occurrences**
We count the occurrences of $\sigma_{target}$ in the sequents of the derivation tree:
-   **Root Sequents:**
    -   $\langle \text{while } y=0 \dots, \sigma_0 \rangle \to \sigma_{target}$: Appears **1** time (right).
    -   $\langle S_{in}, \sigma_0 \rangle \to \sigma_{target}$: Appears **1** time (right).
    -   $\langle \text{while } x > 0 \dots, \sigma_0 \rangle \to \sigma_{target}$: Appears **1** time (right).
    -   $\langle S_{body}, \sigma_0 \rangle \to \sigma_{target}$: Appears **1** time (right).
    -   $\langle y := y + 3, \sigma_{mid} \rangle \to \sigma_{target}$: Appears **1** time (right).
-   **Termination Sequents:**
    -   $\langle S_{in}, \sigma_{target} \rangle \to \sigma_{target}$: Appears **2** times (left and right).
    -   $\langle \text{while } y=0 \dots, \sigma_{target} \rangle \to \sigma_{target}$: Appears **2** times (left and right).

**Conclusion**
Total appearances = $1 + 1 + 1 + 1 + 1 + 2 + 2 = 9$.

Answer: 9