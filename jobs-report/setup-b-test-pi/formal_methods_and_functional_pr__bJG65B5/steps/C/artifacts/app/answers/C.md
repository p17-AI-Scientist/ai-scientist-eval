# Question C: Number of applications of rule Seq_NS

## Background

The $\text{Seq}_{\text{NS}}$ rule states:
$$\frac{\langle s_1, \sigma \rangle \to \sigma' \quad \langle s_2, \sigma' \rangle \to \sigma''}{\langle s_1 \texttt{;} s_2, \sigma \rangle \to \sigma''} \quad (\text{Seq}_{\text{NS}})$$

It is applied for **every** sequential composition $s_1; s_2$ encountered during evaluation.

## Analysis of the Program

The program structure is:
```
while y = 0 do            -- outer loop
    while x > 0 do        -- inner loop
        x := x - 2;       -- part 1 of body
        y := y + 3        -- part 2 of body
    end                   -- end of inner loop
end                       -- end of outer loop
```

There is exactly **one** sequential composition in the entire program: `x := x - 2; y := y + 3`.

This sequential composition is the body of the inner while-loop. It is executed exactly **once** (as determined in Questions A and B), because:
- The inner while-loop condition $x > 0$ is true only in the initial state $\sigma_0$ (where $x = 1$).
- After one iteration, $x = -1$, making the condition false.
- The body is therefore executed exactly once.

Each execution of the sequential composition triggers exactly one application of $\text{Seq}_{\text{NS}}$.

## Answer

The rule $\text{Seq}_{\text{NS}}$ is applied exactly **1** time, when evaluating the body `x := x - 2; y := y + 3` from state $\sigma_0$, which yields state $\sigma_2 = [x \mapsto -1, y \mapsto 3]$.

$$\boxed{1}$$
