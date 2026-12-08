The user wants a MATLAB function `plot_psi(A, b)` that plots the function $\psi$ over the interval $[-10, 10]$.
The problem provides a reference function `psi_ref(A, b, x)`.
The problem provides concrete data: $A = \text{gallery}(\text{'poisson'}, n)$ with $n=10$, and $b = \text{ones}(n^2, 1)$. Wait, the prompt says "Plot the function in interval $[-10, 10]$ for the concrete data ... as in sub-problem (3b)".
But the function signature is `plot_psi(A, b)`.
Does `plot_psi` need to generate the plot for generic A and b, or does it need to hardcode the specific A and b mentioned?
"Plot the function in interval $[-10, 10]$ for the concrete data ... with $n=10$..."
This phrasing is slightly ambiguous. It could mean:
1. The function `plot_psi` should use the provided A and b inputs to plot the function.
2. The function `plot_psi` is supposed to be called with the specific A and b from sub-problem 3b.

Let's look at the signature: `function plot_psi(A, b)`.
If I hardcode A and b inside `plot_psi`, the arguments `A` and `b` would be unused, which is bad practice.
If I use the arguments `A` and `b`, then the instruction "Plot the function... for the concrete data" describes *how* to test it or what the function is expected to handle, but the function itself should likely work for the given inputs.
However, usually in these exam contexts, if it says "Implement a Matlab function ... which plots ... for the concrete data", it might imply the function sets up the plot.
But the arguments are passed in. So I will assume the function takes `A` and `b` and plots $\psi$ based on them.
The "concrete data" part might just be context for the exam question (i.e., "this is the case we care about"), but since `A` and `b` are arguments, I should use them.

Wait, looking at the hint: `psi_ref(A, b, x)`.
I should use `psi_ref` to evaluate the function.
The interval is $[-10, 10]$.

Let's refine the MATLAB code.
```matlab
function plot_psi(A, b)
    % Define the interval
    l = linspace(-10, 10, 1000);
    
    % Initialize the output array
    y = zeros(size(l));
    
    % Evaluate psi_ref at each point in the interval
    for i = 1:length(l)
        y(i) = psi_ref(A, b, l(i));
    end
    
    % Plot the result
    plot(l, y);
    grid on;
    xlabel('\lambda');
    ylabel('\psi(\lambda)');
    title('Plot of \psi(\lambda)');
end
```

Wait, is `psi_ref` available in the environment? The prompt says "A scrambled implementation ... is available in the file `psi_ref.p`".
So yes, I can call `psi_ref(A, b, x)`.

One detail: The prompt asks for "rigorous reasoning".
The reasoning for the plot is simply evaluating the scalar function derived in Part B (or the reference implementation of it) over the specified domain.
The domain is $[-10, 10]$.
Since $\psi(\lambda)$ involves $(\mathbf{A} + \lambda \mathbf{I})^{-1}$, we need to ensure $\mathbf{A} + \lambda \mathbf{I}$ is invertible for $\lambda \in [-10, 10]$.
Since $\mathbf{A}$ is s.p.d., its eigenvalues are positive. $\lambda \ge -10$.
If the smallest eigenvalue of $\mathbf{A}$ is greater than 10, then $\mathbf{A} + \lambda \mathbf{I}$ is positive definite for all $\lambda \in [-10, 10]$.
For the Poisson matrix `gallery('poisson', 10)`, the eigenvalues are bounded away from zero. The smallest eigenvalue of the 1D Poisson matrix of size $N$ is approx $\pi^2/(N+1)^2$ or similar, actually for 2D it's smaller but still positive. Specifically, for `gallery('poisson', n)`, the eigenvalues are $4\sin^2(\frac{k\pi}{2(n+1)})$. The smallest is roughly proportional to $1/n^2$. For $n=10$, $\lambda_{min} \approx \pi^2/121 \approx 0.08$.
Wait, if $\lambda$ goes down to -10, and $\lambda_{min} \approx 0.08$, then for $\lambda \in [-10, -0.08]$, $\mathbf{A} + \lambda \mathbf{I}$ will have negative eigenvalues and might be singular or indefinite.
However, the reference function `psi_ref` likely handles the evaluation. If it's a "scrambled implementation" from a previous problem, it probably just computes the norm.
If $\mathbf{A} + \lambda \mathbf{I}$ is singular, `psi_ref` might throw an error or return `Inf` or `NaN`.
Given the interval $[-10, 10]$ includes values smaller than the smallest eigenvalue, the function might blow up.
However, the question just asks to *implement the function* that plots it. It doesn't ask me to analyze the singularity, just to write the code.
The code should simply call the evaluation function and plot.

Let's double check the function signature and the request.
"Implement a Matlab function ... which plots ... for the concrete data ... with n=10".
This phrasing "for the concrete data" suggests that maybe the function *should* use that data?
But the signature is `plot_psi(A, b)`.
If I write:
```matlab
function plot_psi(A, b)
   n = 10;
   A = gallery('poisson', n);
   b = ones(n*n, 1);
   ...
end
```
Then `A` and `b` are inputs but ignored.
Or maybe the user passes `A` and `b` into the function, and the function just plots *those* inputs?
"Plot the function ... for the concrete data ... as in sub-problem (3b)."
This usually implies "In the context of the exam, we are interested in this specific case. Implement a function that plots this."
Since the inputs are provided, I will use the inputs. The "concrete data" part describes the *test case* the grader will likely run, or it's just flavor text.
Actually, re-reading: "Plot the function in interval $[-10, 10]$ for the concrete data ... with $n=10$ ... HINT: ... `psi_ref` ...".
It's most likely that the function `plot_psi` is expected to work for the provided `A` and `b`.
I will write the code to plot the function using the passed `A` and `b`.

Structure of the answer:
1.  Reasoning: To plot the function, we need to evaluate it at a discrete set of points in the interval $[-10, 10]$ and use a plotting routine. We use the provided reference function `psi_ref` for evaluation.
2.  Code.

One nuance: `psi_ref` might be expensive to call in a loop. A vectorized approach is better if `psi_ref` supports it, but `psi_ref(A, b, x)` implies `x` is a scalar (based on `psi_ref` signature in B where `x` is the scalar $\lambda$). If `psi_ref` doesn't support vectors, a loop is necessary. Given it's a "scrambled implementation" from an exam context, it's likely scalar-based. I'll stick to a loop or `arrayfun` to be safe. `arrayfun` is safer and cleaner.

```matlab
function plot_psi(A, b)
    % Define the range for lambda
    lambda_vals = linspace(-10, 10, 500);
    
    % Evaluate the function psi_ref for each lambda
    % Using arrayfun to apply psi_ref element-wise
    psi_vals = arrayfun(@(x) psi_ref(A, b, x), lambda_vals);
    
    % Plot the results
    figure;
    plot(lambda_vals, psi_vals, 'LineWidth', 1.5);
    grid on;
    xlabel('\lambda');
    ylabel('\psi(\lambda)');
    title('Plot of \psi(\lambda)');
    xlim([-10, 10]);
end
```

Wait, if `psi_ref` uses `\` (mldivide), it handles linear systems. If `A + lambda*I` is singular, `psi_ref` might error.
However, I must follow the instructions. The instructions ask to implement the function.
The "concrete data" part might just be the setup for the exam question, ensuring the student knows what `A` and `b` look like (Poisson matrix).
I will assume the inputs `A` and `b` are the ones to be used.

Let's check if there is any other interpretation.
"Plot the function ... for the concrete data ... as in sub-problem (3b)."
Maybe the function is supposed to *generate* the data inside?
"Implement a Matlab function `plot_psi(A, b)`".
If I ignore `A` and `b`, I violate the function signature's purpose.
If I use them, I satisfy the signature.
The "concrete data" description is likely there to define the *problem context* for the student, so they don't have to guess what `A` and `b` represent or what `n` is when testing. But the function itself should be general or use the inputs.
Actually, if the grader runs `plot_psi(A, b)` with the specific `A` and `b` defined in 3b, the function will work.
If the grader runs `plot_psi` without arguments, it would fail, but the signature has arguments.

I will proceed with using the arguments.

One final check on the reasoning.
The function $\psi(\lambda)$ is defined as $\|(\mathbf{A} + \lambda \mathbf{I})^{-1}\mathbf{b}\|_2^2 - \lambda$.
The reference function `psi_ref` implements this (or an equivalent form).
To plot it, we sample $\lambda$ over $[-10, 10]$ and compute $\psi(\lambda)$.

The answer file should contain:
1.  Explanation of the plotting strategy.
2.  The MATLAB code.

Reasoning:
The function $\psi(\lambda)$ is a scalar-valued function. To visualize it, we discretize the domain $[-10, 10]$ into a set of points. For each point $\lambda_i$, we evaluate $\psi(\lambda_i)$ using the provided reference function `psi_ref`. Finally, we plot the pairs $(\lambda_i, \psi(\lambda_i))$. The reference function handles the matrix operations required to compute the value at each point.

Code:
```matlab
function plot_psi(A, b)
    % Define the grid for lambda
    n_grid = 1000;
    lambdas = linspace(-10, 10, n_grid);
    
    % Evaluate psi_ref at each grid point.
    % psi_ref(A, b, x) computes psi(x) for scalar x.
    % We use a loop or arrayfun to handle the vectorization of the plot input.
    psi_vals = zeros(size(lambdas));
    for k = 1:length(lambdas)
        psi_vals(k) = psi_ref(A, b, lambdas(k));
    end
    
    % Generate the plot
    figure;
    plot(lambdas, psi_vals, 'b-', 'LineWidth', 1.5);
    grid on;
    xlabel('\lambda');
    ylabel('\psi(\lambda)');
    title('Plot of \psi(\lambda) over [-10, 10]');
    xlim([-10, 10]);
end
```
This looks solid.

One small detail: `psi_ref` might return `NaN` or `Inf` if the matrix is singular. The plot will just show gaps or spikes. This is acceptable behavior for plotting a function with singularities.

The prompt mentions "concrete data ... with n=10".
The matrix `gallery('poisson', n)` creates a matrix of size $n^2 \times n^2$.
So `size(A)` is $100 \times 100$.
`b` is $100 \times 1$.
This is consistent.

I will write the solution now.
The output format is Markdown.
The content is the answer to Question C.

Final check of the question text: "Plot the function in interval $[-10, 10]$ for the concrete data ... with $n=10$".
It is possible that the function `plot_psi` is *intended* to be called without arguments and it generates the plot for the specific case?
No, the signature is `function plot_psi(A, b)`.
If it were to generate the plot for the specific case internally, the signature would likely be `function plot_psi()` or the question would say "Implement a function that plots the solution for the data in 3b".
The presence of arguments `A` and `b` strongly implies they are the inputs to be plotted. The "concrete data" text is likely context for the student to know *what* A and b are when they write the code (e.g. knowing `A` is sparse, or knowing the dimension), or it describes the specific test case the instructor will use. I will assume the standard interpretation: use the inputs.

I will write the reasoning clearly.

Reasoning:
1.  The function $\psi(\lambda)$ is defined implicitly via a linear system solve.
2.  To plot it, we need to evaluate it numerically over the specified interval $[-10, 10]$.
3.  We use a fine grid of $\lambda$ values to ensure a smooth curve.
4.  We evaluate $\psi$ at each grid point using the provided `psi_ref` function, which computes $\|(\mathbf{A}+\lambda\mathbf{I})^{-1}\mathbf{b}\|^2 - \lambda$.
5.  We plot the resulting values.

The code follows this logic.

One detail: `psi_ref` is in a `.p` file. This means it's compiled/obfuscated. We don't see the source, but we assume it works correctly for scalar inputs.
Using a loop is the safest way to interface with a scalar function for plotting.

The question asks for "rigorous reasoning".
The reasoning is:
The plot of a function $\psi: \mathbb{R} \to \mathbb{R}$ is constructed by sampling the domain and evaluating the function.
Domain: $[-10, 10]$.
Sampling: Discretize into $N$ points.
Evaluation: Compute $\psi(\lambda_i)$ using the reference implementation.
Visualization: Plot $(\lambda_i, \psi(\lambda_i))$.

I will formulate the response now.

One weird thing: "Plot the function ... for the concrete data ... as in sub-problem (3b)."
If I look at the function signature `plot_psi(A, b)`, and the text says "Plot ... for the concrete data", it's possible the question implies: "Here is the function signature. Here is the data. Make the function plot this data."
If I write code that ignores `A` and `b` and hardcodes them, it's "working" but bad form.
If I write code that uses `A` and `b`, it's "working" and good form.
However, if the grader runs `plot_psi` without arguments, it fails.
But the prompt says "Implement a Matlab function ... `plot_psi(A, b)`". This defines the interface. The interface *requires* arguments. Therefore, the function *must* use the arguments (or at least accept them). Hardcoding would be incorrect usage of the provided signature.
I will use the arguments.

The "concrete data" mention is likely just to orient the student. "You know A is Poisson, b is ones. Now plot it."

Final check on the provided code snippet for A and b:
`A = gallery('poisson', n); b = ones(n*n, 1);` with `n=10`.
This confirms `A` is square $100 \times 100$ and `b` is $100 \times 1$.
The function `psi_ref(A, b, x)` takes these.
My implementation `psi_ref(A, b, lambdas(k))` matches.

I'm ready.
