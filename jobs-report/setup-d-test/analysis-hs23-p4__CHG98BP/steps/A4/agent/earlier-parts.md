# Earlier parts of this exam question

This question has earlier parts, already answered. The parts below were judged relevant to the part you are answering now. Each gives that part's question and the answer that was submitted for it. The problem setup they establish applies to your part too. Earlier parts not shown were judged irrelevant; do not assume they did not exist.

## Earlier part 1

You are taking a written university "Analysis" exam.

# Problem 4 (7 points)

## Problem context

Sei $F: \mathbb{R}^3 \to \mathbb{R}^3$ das Vektorfeld
$$F(x, y, z) = \left( yz - \log(z^2 + 1)\sin(x), \quad xz, \quad xy + 3y + \frac{2z\cos(x)}{z^2 + 1} \right).$$

## Question A1 (2 points)

Zeigen Sie, dass $F$ nicht konservativ ist.

## How to submit

Write your complete answer to `/app/answers/A1.md` in Markdown (LaTeX or Unicode math is fine). Give rigorous reasoning for each claim, as in a written exam. Only this file is graded.


### Answer submitted for part 1

# Problem 4 – Question A1

**Claim:** The vector field

$$
F(x, y, z)=\bigl(\;yz-\log (z^{2}+1)\,\sin x\;,\;xz\;,\;xy+3y+\frac{2z\cos x}{z^{2}+1}\bigr)
$$

is **not** conservative on \(\mathbb{R}^{3}\).

---

### Reasoning

1. **Domain and regularity**
   - All component functions are \(C^{1}\) on the whole space \(\mathbb{R}^{3}\) (the logarithm is applied to the strictly positive quantity \(z^{2}+1\)).
   - Hence \(F\) is a \(C^{1}\) vector field on the simply‑connected open set \(\mathbb{R}^{3}\).

2. **Criterion for conservativeness**
   - For a \(C^{1}\) vector field on a simply‑connected domain, the following are equivalent:
     * (i) \(F\) is conservative, i.e. there exists a scalar potential \(\phi\) with \(\nabla\phi = F\).
     * (ii) The curl of \(F\) vanishes everywhere: \(\nabla\times F = \mathbf{0}\).
   - Therefore it suffices to compute the curl and check whether it is identically zero.

3. **Computation of the curl**
   Write \(F=(P,Q,R)\) with
   \[
   P = yz-\log (z^{2}+1)\,\sin x,
   \quad Q = xz,
   \quad R = xy+3y+\frac{2z\cos x}{z^{2}+1}.
   \]
   The curl is
   \[
   \nabla\times F = \bigl(\,\partial_{y}R-\partial_{z}Q,
                     \;\partial_{z}P-\partial_{x}R,
                     \;\partial_{x}Q-\partial_{y}P\bigr).
   \]

   *First component*:
   \[
   \partial_{y}R = \partial_{y}(xy+3y+\dots)= x+3,
   \qquad \partial_{z}Q = \partial_{z}(xz)= x,
   \]
   Hence
   \[
   (\nabla\times F)_{1}= (x+3)-x = 3.
   \]
   This component is the constant \(3\), non‑zero everywhere.

   (The other two components are irrelevant for the conclusion, but one may compute them for completeness.)

4. **Conclusion**
   Since \(\nabla\times F\) is not the zero vector field (already the first component equals \(3\neq 0\)), the necessary condition for conservativeness fails. Consequently, **$F$ is not a conservative vector field on \(\mathbb{R}^{3}$**.

---

*The argument follows the standard textbook criterion and uses only elementary differentiation; no further assumptions are required.*
