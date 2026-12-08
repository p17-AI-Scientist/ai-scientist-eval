The problem asks for a scalar non-linear equation in $\lambda$ derived from eliminating $\mathbf{x}$ from system (2), and a corresponding scalar function $\psi(\lambda)$ (or $\Psi(x)$ as in the Matlab function signature, wait, the Matlab function signature says `psi(A, b, x)`, but the text says "scalar non-linear equation in the unknown $\lambda$ ... zeros of a function $\psi : \mathbb{R} \mapsto \mathbb{R}$". Let's check the Matlab signature again: `function y = psi(A, b, x)`. This signature takes `x` as the input, but the question says "scalar non-linear equation in the unknown $\lambda$". Wait, is the input to `psi` supposed to be $\lambda$? Let's re-read carefully: "State this function (you can use inverses of matrices) and implement a Matlab function `function y = psi(A, b, x)` which returns the value of $\Psi$ at a point $\mathbf{x}$..." Wait, the text says "scalar non-linear equation in the unknown $\lambda$ ... zeros of a function $\psi : \mathbb{R} \mapsto \mathbb{R}$." Then it says "implement a Matlab function `function y = psi(A, b, x)` which returns the value of $\Psi$ at a point $\mathbf{x}$". This is contradictory: $\mathbf{x}$ is a vector, but $\psi$ is a function of a scalar $\lambda$. Wait, maybe the Matlab variable is named `x` but represents $\lambda$? Or maybe the function is actually $\psi(\mathbf{x})$? No, "scalar non-linear equation in the unknown $\lambda$". Let's assume the Matlab input `x` actually represents the scalar $\lambda$, or maybe the question meant `psi(A, b, lambda)`. Given the variable name in Matlab is `x`, I will assume the input argument `x` in the Matlab code is meant to be the scalar $\lambda$. Wait, in Matlab, if the input is a scalar, it's fine. Or maybe the input `x` is actually a vector? No, "at a point $\mathbf{x}$" is weird if $\mathbf{x}$ is the vector from the system. Let's look at the elimination.

From (2):
1) $(\mathbf{A} + \lambda \mathbf{I})\mathbf{x} = \mathbf{b}$
Since $\mathbf{A}$ is s.p.d. and $\lambda = \|\mathbf{x}\|^2 \ge 0$, $\mathbf{A} + \lambda \mathbf{I}$ is always invertible (actually, even if $\lambda < 0$ but $\lambda > -\lambda_{\min}(\mathbf{A})$). So we can write:
$\mathbf{x} = (\mathbf{A} + \lambda \mathbf{I})^{-1} \mathbf{b}$.

Substitute this into the second equation:
$\|\mathbf{x}\|_2^2 - \lambda = 0$
$\mathbf{x}^T \mathbf{x} - \lambda = 0$
$\left( (\mathbf{A} + \lambda \mathbf{I})^{-1} \mathbf{b} \right)^T \left( (\mathbf{A} + \lambda \mathbf{I})^{-1} \mathbf{b} \right) - \lambda = 0$
Since $\mathbf{A}$ is symmetric, $\mathbf{A} + \lambda \mathbf{I}$ is symmetric, so its inverse is symmetric.
$\mathbf{b}^T (\mathbf{A} + \lambda \mathbf{I})^{-2} \mathbf{b} - \lambda = 0$.

So the scalar function is $\psi(\lambda) = \mathbf{b}^T (\mathbf{A} + \lambda \mathbf{I})^{-2} \mathbf{b} - \lambda$.

Wait, the Matlab function signature is `psi(A, b, x)`. If `x` is meant to be $\lambda$, I will just write `lambda = x;` at the start of the function.
Let's double check if "x" in the signature could mean something else. "returns the value of $\Psi$ at a point $\mathbf{x}$". This is definitely a typo in the problem statement, confusing the scalar $\lambda$ with the vector $\mathbf{x}$. I will assume the input `x` in the Matlab code stands for the scalar variable $\lambda$. I will explicitly state this assumption in the text.

Let's write out the derivation rigorously.
Given the system:
$(\mathbf{A} + \lambda \mathbf{I})\mathbf{x} = \mathbf{b}$
$\|\mathbf{x}\|_2^2 = \lambda$

Since $\mathbf{A}$ is s.p.d., all its eigenvalues are positive. For any $\lambda \ge 0$, $\mathbf{A} + \lambda \mathbf{I}$ is positive definite, hence invertible. We can express $\mathbf{x}$ uniquely in terms of $\lambda$:
$\mathbf{x}(\lambda) = (\mathbf{A} + \lambda \mathbf{I})^{-1} \mathbf{b}$.

Substitute $\mathbf{x}(\lambda)$ into the constraint $\|\mathbf{x}\|_2^2 = \lambda$:
$\| (\mathbf{A} + \lambda \mathbf{I})^{-1} \mathbf{b} \|_2^2 = \lambda$.

Using the Euclidean norm definition $\|\mathbf{v}\|_2^2 = \mathbf{v}^T \mathbf{v}$, and noting that $(\mathbf{A} + \lambda \mathbf{I})^{-1}$ is symmetric (since $\mathbf{A}$ is symmetric), we have:
$\mathbf{b}^T (\mathbf{A} + \lambda \mathbf{I})^{-T} (\mathbf{A} + \lambda \mathbf{I})^{-1} \mathbf{b} = \lambda$
$\mathbf{b}^T (\mathbf{A} + \lambda \mathbf{I})^{-2} \mathbf{b} = \lambda$.

Thus, we define the scalar function $\psi: \mathbb{R} \to \mathbb{R}$ by:
$\psi(\lambda) = \mathbf{b}^T (\mathbf{A} + \lambda \mathbf{I})^{-2} \mathbf{b} - \lambda$.
The roots of $\psi(\lambda) = 0$ give the possible values for $\lambda$, and subsequently $\mathbf{x}$ can be recovered.

For the Matlab function, the prompt says:
`function y = psi(A, b, x)`
"which returns the value of $\Psi$ at a point $\mathbf{x}$" -> This is almost certainly a typo for $\lambda$. I will write the Matlab code taking `x` as the scalar input representing $\lambda$. To be safe, I'll name the internal variable `lambda = x;`.

Wait, is there any chance the question meant $\Psi(\mathbf{x}) = \|(\mathbf{A} + \|\mathbf{x}\|^2 \mathbf{I})^{-1} \mathbf{b} - \mathbf{x} \|$ or something? No, it explicitly says "scalar non-linear equation in the unknown $\lambda$". So the input to the function must be the scalar. I will proceed with `lambda = x`.

Let's draft the response.

**Derivation:**
From the first equation of (2), $(\mathbf{A} + \lambda \mathbf{I})\mathbf{x} = \mathbf{b}$. Since $\mathbf{A}$ is s.p.d., $\mathbf{A} + \lambda \mathbf{I}$ is invertible for any $\lambda \ge 0$. We can solve for $\mathbf{x}$ explicitly:
$$ \mathbf{x} = (\mathbf{A} + \lambda \mathbf{I})^{-1} \mathbf{b}. $$
Substituting this expression into the second equation of (2), $\|\mathbf{x}\|_2^2 - \lambda = 0$, yields:
$$ \| (\mathbf{A} + \lambda \mathbf{I})^{-1} \mathbf{b} \|_2^2 - \lambda = 0. $$
Using the property $\|\mathbf{v}\|_2^2 = \mathbf{v}^T \mathbf{v}$ and the symmetry of $(\mathbf{A} + \lambda \mathbf{I})^{-1}$, we obtain:
$$ \mathbf{b}^T (\mathbf{A} + \lambda \mathbf{I})^{-2} \mathbf{b} - \lambda = 0. $$
Thus, we define the scalar function $\psi: \mathbb{R} \to \mathbb{R}$ as:
$$ \psi(\lambda) = \mathbf{b}^T (\mathbf{A} + \lambda \mathbf{I})^{-2} \mathbf{b} - \lambda. $$
(Note: The problem statement writes the input as $\mathbf{x}$ in the Matlab signature `psi(A, b, x)`, which contradicts $\psi$ being a function of the scalar $\lambda$. We interpret the input `x` in the Matlab code as the scalar variable $\lambda$.)

**Matlab Code:**
```matlab
function y = psi(A, b, x)
% x is interpreted as the scalar lambda
lambda = x;
% Compute (A + lambda*I)^(-2) * b efficiently
% We solve (A + lambda*I) * w = b for w
% Then w = (A + lambda*I)^(-1) * b
% Then (A + lambda*I)^(-2) * b = (A + lambda*I)^(-1) * w
w = A \ (b); % Wait, we need to add lambda*I
% Correct way in MATLAB:
% w = (A + lambda*eye(size(A))) \ b;
% y = b' * w - lambda; % Wait, b' * (A+lambdaI)^(-2) * b = ((A+lambdaI)^(-1) b)' * ((A+lambdaI)^(-1) b) = w' * w
% Let's verify: b' * M^(-2) * b = b' * M^(-1) * M^(-1) * b = (M^(-1) b)' * (M^(-1) b) = w' * w.
% Yes! So we don't even need to form the inverse or square it.
w = (A + lambda * speye(size(A,1))) \ b;
y = w' * w - lambda;
end
```
Wait, `speye` is good for sparse matrices, but `eye` is fine too. The problem says $\mathbf{A}$ is a large sparse s.p.d. matrix. Using `\` with a sparse matrix is efficient.
Actually, `(A + lambda*speye(size(A,1)))` creates a dense matrix if `lambda*speye` is not handled carefully? No, `speye` is sparse, adding a scaled sparse identity to a sparse matrix remains sparse. So `A + lambda*speye(n)` is sparse. `\` on a sparse matrix is efficient (uses sparse Cholesky or LU).
Alternatively, we can just use `lambda * eye(size(A,1))` which would make it dense if not careful, but `speye` ensures it stays sparse.
Let's use `speye(size(A,1))` or just `eye(size(A,1))` since MATLAB might convert it, but for a "large sparse" matrix, keeping it sparse is crucial. `speye` is better.
Actually, the simplest and most robust way in MATLAB for `w = (A + lambda*I) \ b` is:
`w = (A + lambda * speye(size(A,1))) \ b;`
or even better, since `A` is sparse, `w = (A + lambda * speye(size(A,1))) \ b;` works perfectly.
Wait, is there a simpler way?
`w = A \ b` is not correct because of `lambda * I`.
So `M = A + lambda * speye(size(A,1)); w = M \ b;`
Then `y = w' * w - lambda;`
This is $O(n^3)$ worst case but with sparse Cholesky it's much faster, which fits the "large sparse" context.

Let's double check if `x` in `psi(A, b, x)` could mean the vector $\mathbf{x}$.
If `x` was the vector, then $\psi(\mathbf{x})$ would be $\|\mathbf{x}\|^2 - \lambda$, but $\lambda$ would be unknown. The question explicitly says "scalar non-linear equation in the unknown $\lambda$". So the input must be $\lambda$. I will state clearly: "Note: The MATLAB function signature uses `x` as the input variable, which we interpret as the scalar $\lambda$."

Let's refine the LaTeX and the explanation.
We start from $(\mathbf{A} + \lambda \mathbf{I})\mathbf{x} = \mathbf{b}$.
Since $\mathbf{A}$ is s.p.d., $\mathbf{A} + \lambda \mathbf{I}$ is positive definite for any $\lambda \ge 0$, and thus invertible.
Hence, $\mathbf{x} = (\mathbf{A} + \lambda \mathbf{I})^{-1}\mathbf{b}$.
Substitute into $\|\mathbf{x}\|_2^2 = \lambda$:
$\| (\mathbf{A} + \lambda \mathbf{I})^{-1}\mathbf{b} \|_2^2 = \lambda$.
Since $\mathbf{A}$ is symmetric, $(\mathbf{A} + \lambda \mathbf{I})^{-1}$ is symmetric, so:
$\mathbf{b}^T (\mathbf{A} + \lambda \mathbf{I})^{-2} \mathbf{b} = \lambda$.
Define $\psi(\lambda) = \mathbf{b}^T (\mathbf{A} + \lambda \mathbf{I})^{-2} \mathbf{b} - \lambda$.

For the MATLAB implementation:
```matlab
function y = psi(A, b, x)
% The input x is interpreted as the scalar lambda.
lambda = x;
n = size(A, 1);
% Solve (A + lambda*I) * w = b for w
% Using speye to maintain sparsity of A
w = (A + lambda * speye(n)) \ b;
% Compute b^T * (A + lambda*I)^(-2) * b = w^T * w
y = w' * w - lambda;
end
```
This is clean and correct. I will present it exactly like this.

Wait, is there any ambiguity about $\psi$? "whose solutions agree with the zeros of a function $\psi : \mathbb{R} \mapsto \mathbb{R}$". Yes, $\psi(\lambda) = 0$ gives the correct $\lambda$.
The question asks to "State this function ... and implement a Matlab function".
I will write the mathematical statement first, then the code.

One detail: `speye(size(A,1))` is good. `size(A,1)` gets $n$.
Could also just use `eye(size(A,1))` but since $A$ is sparse, `speye` is technically better practice to avoid accidentally densifying if `A` was sparse but `eye` was full (though MATLAB's sparse + full usually stays sparse if one operand is sparse? No, sparse + full = full in some older MATLAB versions, but in modern ones it might keep it sparse or convert. To be safe, `speye` is best). Actually, `A + lambda * speye(size(A,1))` is perfectly safe.

Let's review the exact wording of the prompt for the Matlab function:
`function y = psi(A, b, x)`
`which returns the value of $\Psi$ at a point $\mathbf{x}$`
I will add a small note that the parameter name `x` in the signature corresponds to the scalar $\lambda$ from the text, due to the problem statement's variable naming convention.

Final check of the steps:
1. From $(\mathbf{A} + \lambda \mathbf{I})\mathbf{x} = \mathbf{b}$, we have $\mathbf{x} = (\mathbf{A} + \lambda \mathbf{I})^{-1}\mathbf{b}$.
2. Substitute into $\|\mathbf{x}\|^2 = \lambda$: $\|(\mathbf{A} + \lambda \mathbf{I})^{-1}\mathbf{b}\|^2 = \lambda$.
3. Expand norm: $\mathbf{b}^T (\mathbf{A} + \lambda \mathbf{I})^{-T} (\mathbf{A} + \lambda \mathbf{I})^{-1} \mathbf{b} = \lambda$.
4. Since $\mathbf{A}$ is symmetric, $(\mathbf{A} + \lambda \mathbf{I})$ is symmetric, so its inverse is symmetric. Thus $(\mathbf{A} + \lambda \mathbf{I})^{-T} = (\mathbf{A} + \lambda \mathbf{I})^{-1}$.
5. So $\mathbf{b}^T (\mathbf{A} + \lambda \mathbf{I})^{-2} \mathbf{b} = \lambda$.
6. Define $\psi(\lambda) = \mathbf{b}^T (\mathbf{A} + \lambda \mathbf{I})^{-2} \mathbf{b} - \lambda$.

The derivation is solid. The MATLAB code efficiently computes $w = (\mathbf{A} + \lambda \mathbf{I})^{-1}\mathbf{b}$ using backslash, then computes $w^T w - \lambda$. This avoids forming the inverse explicitly, which is numerically stable and efficient, especially for sparse matrices.

I will structure the answer clearly with "Derivation" and "Matlab Implementation".
All good.
One minor point: in MATLAB, `speye(n)` creates an $n \times n$ sparse identity matrix. `size(A,1)` is $n$. This is correct.
I will write the response now.
