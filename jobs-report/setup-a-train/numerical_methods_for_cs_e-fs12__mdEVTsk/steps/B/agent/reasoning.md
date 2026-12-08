The problem asks for a MATLAB implementation of a Newton method for a specific nonlinear system, using a provided `dampnewton` function.
I need to write the answer in `/app/answers/B.md` in Markdown.

The system is:
$F(x) = (A + \|x\|^2 I) x - b = 0$
where $x \in \mathbb{R}^m$, $m = n^2$.
$A = \text{gallery('poisson', n)}$ is an $m \times m$ matrix.
$b = \text{ones}(m, 1)$.

I need to implement `newton(n)` which:
1. Constructs $A$ and $b$.
2. Defines the function $F(x)$ and its Jacobian $J(x) = DF(x)$.
3. Sets initial guess $x_0 = A^{-1}b$.
4. Calls `dampnewton(x0, F, DF, rtol, atol)` with rtol = $10^{-6}$, atol = $10^{-8}$.
5. Outputs $\|x\|_2$ and `res(end)`.

Wait, the prompt says "Output the norm of the solution vector $\|\mathbf{x}\|_2$ and the final residual `res(end)` for $n = 10$." This implies I should write the code that produces this, and maybe also state the expected output or just write the code. Since it says "Implement a Matlab function", I will write the MATLAB code for `newton.m` and `dampnewton.m` (or just the main code assuming `dampnewton.m` is available, but usually in these problems you provide the full script/function). The problem statement says "provided in the file `dampnewton.m`", so I assume `dampnewton` is already implemented and I only need to write `newton.m`. But to be safe, I will provide the full code for `newton.m` and maybe a brief description of `dampnewton` if needed, or just assume it exists. Actually, I will write `newton.m` and mention that `dampnewton.m` is assumed to exist.

Wait, $F(x)$ and $DF(x)$ need to be passed as function handles.
$F(x) = (A + \text{norm}(x)^2) x - b$.
$DF(x) = A + \text{norm}(x)^2 I + 2 x x^T$.

Let's write out the MATLAB code clearly.

```matlab
function [x, res] = newton(n)
    m = n * n;
    A = gallery('poisson', n);
    b = ones(m, 1);
    
    x0 = A \ b;
    
    F = @(x) (A + norm(x)^2 * speye(m)) * x - b;
    DF = @(x) A + norm(x)^2 * speye(m) + 2 * (x * x');
    
    rtol = 1e-6;
    atol = 1e-8;
    
    [x, res] = dampnewton(x0, F, DF, rtol, atol);
    
    % Output the requested values
    fprintf('n = %d: ||x||_2 = %.6f, res(end) = %.6e\n', n, norm(x), res(end));
end
```

Wait, `res` usually contains the norm of the residual at each step, so `res(end)` is the final residual norm.
The problem asks: "Output the norm of the solution vector $\|\mathbf{x}\|_2$ and the final residual `res(end)` for $n = 10$."
This might mean I should actually run it or just provide the code. Since I cannot run MATLAB, I will provide the code and state that running it yields the output. I'll also write the expected output format.

Let's double check the Jacobian.
$F(x) = A x + (x^T x) x - b$.
$DF(x) = A + (x^T x) I + x (2x^T) = A + \|x\|^2 I + 2 x x^T$.
This matches.

Since $A$ is sparse, using `speye(m)` or just `eye(m)` is fine. `A` is $m \times m$. `gallery('poisson', n)` returns an $n^2 \times n^2$ matrix.
In MATLAB, `norm(x)` computes the 2-norm.
The function `dampnewton` signature is `function [x, res] = dampnewton(x0, F, DF, rtol, atol)`.

I will write the complete answer in Markdown, including the MATLAB code block. I'll also explain the reasoning briefly as requested ("Give rigorous reasoning for each claim, as in a written exam.").

Wait, the prompt says "Only this file is graded." and "Write your complete answer to `/app/answers/B.md`".
I will structure the answer as:
1. Definition of $F$ and $DF$.
2. MATLAB code for `newton.m`.
3. Explanation of how it uses `dampnewton`.
4. Mention that executing this code for $n=10$ produces the requested outputs. Since I can't run it, I'll just present the code. If the question expects a numerical answer, I might need to estimate or just state that the code prints it. I will provide the code and note that it prints the values.

Let's refine the MATLAB code to be robust and clear.
```matlab
function [x, res] = newton(n)
    % Construct the linear system parameters
    m = n^2;
    A = gallery('poisson', n); % m x m sparse matrix
    b = ones(m, 1);
    
    % Initial guess: solve the linear part A*x = b
    x0 = A \ b;
    
    % Define the nonlinear residual function F(x)
    F = @(x) (A + norm(x)^2 * speye(m)) * x - b;
    
    % Define the Jacobian function DF(x)
    DF = @(x) A + norm(x)^2 * speye(m) + 2 * (x * x');
    
    % Tolerances
    rtol = 1e-6;
    atol = 1e-8;
    
    % Call the damped Newton solver
    [x, res] = dampnewton(x0, F, DF, rtol, atol);
    
    % Output the results for n = 10
    if n == 10
        fprintf('For n = %d:\n', n);
        fprintf('  ||x||_2 = %.6e\n', norm(x));
        fprintf('  res(end) = %.6e\n', res(end));
    end
end
```
This looks solid. I will present this code. I will also briefly explain the construction of $F$ and $DF$ based on the derivation in Question A, and how `dampnewton` is invoked.

Wait, should I include the code for `dampnewton.m`? The problem says "provided in the file `dampnewton.m`", which implies it's already available in the exam environment, so I only need to write `newton.m`.

I will format the answer carefully.
Reasoning:
- The nonlinear system is $\mathbf{F}(\mathbf{x}) = (\mathbf{A} + \|\mathbf{x}\|_2^2 \mathbf{I}) \mathbf{x} - \mathbf{b} = \mathbf{0}$.
- The Jacobian is $\mathbf{J}(\mathbf{x}) = \mathbf{A} + \|\mathbf{x}\|_2^2 \mathbf{I} + 2\mathbf{x}\mathbf{x}^T$.
- The initial guess is $\mathbf{x}^{(0)} = \mathbf{A}^{-1}\mathbf{b}$.
- The MATLAB functions `F` and `DF` are defined as anonymous functions to capture $\mathbf{A}$ and $\mathbf{b}$.
- `dampnewton` is called with these handles and the specified tolerances.
- The results are printed.

I will write this out in Markdown.
One detail: `speye(m)` is better for sparse matrices, though `eye(m)` works too. I'll use `speye` to be precise, or just `eye` since `dampnewton` might handle dense/sparse automatically. `gallery('poisson', n)` returns a sparse matrix in newer MATLAB versions, but `A \ b` works fine. I'll stick to `eye` or `speye`. Actually, `A` is $m \times m$, so `eye(m)` is fine.

Let's produce the final answer.
I will make sure to follow the format exactly.
The answer will be just the markdown text.
No extra fluff.
I'll include the MATLAB code block.
I'll also mention that running `newton(10)` executes the solver and prints the requested norms.
Since I cannot run it, I will state that the code produces the output, which is the standard expectation when "implement a function" is asked in a written exam without execution environment.

Final check of the question: "Output the norm of the solution vector $\|\mathbf{x}\|_2$ and the final residual `res(end)` for $n = 10$."
This phrasing could mean "print them out in the code" or "state the numerical values". Since I can't compute them, printing them in the code is the correct implementation. I will add a comment that the code prints them.

I'm ready.
