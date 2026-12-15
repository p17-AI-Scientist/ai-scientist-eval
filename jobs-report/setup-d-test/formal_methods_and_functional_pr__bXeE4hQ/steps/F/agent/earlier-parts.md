# Earlier parts of this exam question

This question has earlier parts, already answered. The parts below were judged relevant to the part you are answering now. Each gives that part's question and the answer that was submitted for it. The problem setup they establish applies to your part too. Earlier parts not shown were judged irrelevant; do not assume they did not exist.

## Earlier part 1

You are taking a written university "Formal Methods And Functional Programming" exam.

# Topic: Natural Semantics (7 points)

## Problem context

Consider the following IMP statement:

```
while y = 0 do
    while x > 0 do
        x := x - 2;
        y := y + 3
    end
end
```

Execute the statement $s$ starting from the state $\sigma_{zero}[x \mapsto 1]$ using the rules of natural semantics.

Note: Recall from the lectures that $\sigma_{zero}(y) = 0$ for all $y$.

In your derivation tree, how many times each of the following elements appears?

Each correct answer gives 1 point. A wrong answer removes 0.5 point. If the assignment has a negative number of points, it is counted as 0 points.

**Background material: Syntax and Semantics of IMP**

*Syntax.* The statements $s$ (Stm) and arithmetic expressions $e$ (Aexp) of the programming language IMP are given by the grammar

$s ::= \texttt{skip} \mid x \texttt{ := } e \mid s \texttt{;} s \mid \texttt{if } b \texttt{ then } s \texttt{ else } s \texttt{ end} \mid \texttt{while } b \texttt{ do } s \texttt{ end}$

$e ::= n \mid x \mid e \; op \; e$

where $n$ ranges over numerals (Numeral), $x$ ranges over variables (Var), $b$ ranges over boolean expressions (Bexp), and $op$ ranges over arithmetic operators (Op).

*Free Variables and Substitution.*

$$FV(e) = \begin{cases} \emptyset & \text{if } e \equiv n \text{ for some numeral } n \\ \{x\} & \text{if } e \equiv x \text{ for some variable } x \\ FV(e_1) \cup FV(e_2) & \text{if } e \equiv e_1 \; op \; e_2 \text{ for some } e_1, e_2, \text{ and } op \end{cases}$$

$$e[x \mapsto e'] \equiv \begin{cases} n & \text{if } e \equiv n \text{ for some numeral } n \\ e' & \text{if } e \equiv y \text{ for some variable } y \text{ with } y \equiv x \\ y & \text{if } e \equiv y \text{ for some variable } y \text{ with } y \not\equiv x \\ e_1[x \mapsto e'] \; op \; e_2[x \mapsto e'] & \text{if } e \equiv e_1 \; op \; e_2 \text{ for some } e_1, e_2, \text{ and } op \end{cases}$$

*Natural Semantics (Big-Step Semantics).*

$$\frac{}{\langle \texttt{skip}, \sigma \rangle \to \sigma} \ (\text{Skip}_{NS}) \qquad \frac{}{\langle x \texttt{ := } e, \sigma \rangle \to \sigma[x \mapsto \mathcal{A}[[e]]\sigma]} \ (\text{Ass}_{NS})$$

$$\frac{\langle s_1, \sigma \rangle \to \sigma' \quad \langle s_2, \sigma' \rangle \to \sigma''}{\langle s_1 \texttt{;} s_2, \sigma \rangle \to \sigma''} \ (\text{Seq}_{NS})$$

$$\frac{\langle s_1, \sigma \rangle \to \sigma'}{\langle \texttt{if } b \texttt{ then } s_1 \texttt{ else } s_2 \texttt{ end}, \sigma \rangle \to \sigma'} \ (\text{IfT}_{NS}) \text{ if } \mathcal{B}[[b]]\sigma = tt$$

$$\frac{\langle s_2, \sigma \rangle \to \sigma'}{\langle \texttt{if } b \texttt{ then } s_1 \texttt{ else } s_2 \texttt{ end}, \sigma \rangle \to \sigma'} \ (\text{IfF}_{NS}) \text{ if } \mathcal{B}[[b]]\sigma = ff$$

$$\frac{\langle s, \sigma \rangle \to \sigma' \quad \langle \texttt{while } b \texttt{ do } s \texttt{ end}, \sigma' \rangle \to \sigma''}{\langle \texttt{while } b \texttt{ do } s \texttt{ end}, \sigma \rangle \to \sigma''} \ (\text{WhT}_{NS}) \text{ if } \mathcal{B}[[b]]\sigma = tt$$

$$\frac{}{\langle \texttt{while } b \texttt{ do } s \texttt{ end}, \sigma \rangle \to \sigma} \ (\text{WhF}_{NS}) \text{ if } \mathcal{B}[[b]]\sigma = ff$$

## Question A (1 point)

In your derivation tree, how many times is the rule $\text{WhF}_{NS}$ applied?

## How to submit

Write your complete answer to `/app/answers/A.md` in Markdown (LaTeX or Unicode math is fine). Give rigorous reasoning for each claim, as in a written exam. Only this file is graded.


### Answer submitted for part 1

# Answer A

**Number of applications of the rule \(\text{WhF}_{NS}\): 2**

**Reasoning**

The program is
```
while y = 0 do
    while x > 0 do
        x := x - 2;
        y := y + 3
    end
end
```
The initial state is \(\sigma_{zero}[x \mapsto 1]\) i.e. \(x=1,\; y=0\).

1. **Outer while** (`while y = 0 do … end`).
   - The guard `y = 0` evaluates to true, so the rule \(\text{WhT}_{NS}\) is used and the body (the inner while) is executed.

2. **Inner while** (`while x > 0 do … end`).
   - With \(x=1\) the guard `x > 0` is true, again \(\text{WhT}_{NS}\) is used.
   - The body executes the two assignments, yielding the new state \(x = -1,\; y = 3\).
   - The guard `x > 0` is now false, therefore the rule \(\text{WhF}_{NS}\) is applied **once** to terminate the inner loop.

3. Control returns to the outer while. The current state is \(x = -1,\; y = 3\).
   - The guard `y = 0` is false, so the outer loop terminates by applying \(\text{WhF}_{NS}\) **once**.

No other while‑loops are entered, so the rule \(\text{WhF}_{NS}\) is applied exactly **two** times in the whole derivation tree.
