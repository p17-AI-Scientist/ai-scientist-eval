The rule $\text{WhF}_{NS}$ is applied twice in the derivation tree.

**Reasoning**:
1. The outer while loop condition `y = 0` is true initially, so we enter the loop.
2. Inside the outer loop, the inner while loop condition `x > 0` is true initially, so we enter the inner loop.
3. After executing the inner loop body, the condition `x > 0` becomes false, so we apply $\text{WhF}_{NS}$ to exit the inner loop.
4. After exiting the inner loop, the condition `y = 0` becomes false, so we apply $\text{WhF}_{NS}$ to exit the outer loop.

Thus, the rule $\text{WhF}_{NS}$ is applied twice.