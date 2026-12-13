The rule $\text{WhT}_{NS}$ is applied once in the derivation tree.

Here's the reasoning:

1. The outermost `while` loop has condition `y = 0`, which is initially true (since $\sigma_{zero}(y) = 0$ for all $y$). This triggers the rule $\text{WhT}_{NS}$ to execute the body of the loop.
2. The body of the loop is another `while` loop with condition `x > 0`. Since the initial state is $\sigma_{zero}[x \mapsto 1]$, the condition `x > 0` is true, and the inner loop will execute.
3. However, the rule $\text{WhT}_{NS}$ is only applied once for the outermost loop, as the inner loop's execution is governed by its own set of rules.

Thus, the answer is:

```markdown
The rule $\text{WhT}_{NS}$ is applied once.
```
