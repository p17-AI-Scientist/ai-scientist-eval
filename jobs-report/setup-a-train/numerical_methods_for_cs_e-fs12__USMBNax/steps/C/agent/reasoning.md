The user wants me to solve Question C from the exam.
Question C asks for a MATLAB function `plot_psi(A, b)` that plots the function $\psi(\lambda)$ over the interval $[-10, 10]$ for a specific matrix `A` and vector `b`.
The hint says that `psi_ref(A, b, x)` is available, but since I cannot access the file system or run MATLAB, I need to write a generic implementation. However, the prompt says "A scrambled implementation ... is available in the file `psi_ref.p`". Wait, `.p` files are compiled/pseudocompiled MATLAB files. I cannot read the source code of a `.p` file.
Wait, let's look at Question B. Question B asked to implement a function `psi(A, b, x)`. I provided a solution for that.
Now Question C asks to implement `plot_psi(A, b)`.
The plot should be for `A = gallery('poisson', n)` with `n=10`, and `b = ones(n*n, 1)`.
The interval is $[-10, 10]$.
Wait, `gallery('poisson', n)` usually creates a 2D Poisson matrix, but the prompt says `b = ones(n*n, 1)`, implying the matrix size might be $n \times n$ or maybe $n$ is the grid dimension. `gallery('poisson', n)` returns an $n^2 \times n^2$ matrix. So `b` having size $n^2$ makes sense.
Wait, let's double check `gallery('poisson', n)`. In MATLAB, `gallery('poisson', n)` creates the matrix for a 2D Poisson problem on an $n \times n$ grid. The matrix size is $n^2 \times n^2$.
So the code should probably be:
```matlab
function plot_psi(A, b)
    n = length(b);
    % Actually, the prompt says:
    % A = gallery('poisson', n); b = ones(n*n, 1); with n = 10.
    % But the function signature is plot_psi(A, b).
    % So the function should just use the passed A and b.
    
    lambda_vals = linspace(-10, 10, 500); % 500 points for a smooth plot
    y_vals = arrayfun(@(x) psi(A, b, x), lambda_vals);
    
    plot(lambda_vals, y_vals);
    xlabel('\lambda');
    ylabel('\psi(\lambda)');
    title('Plot of \psi(\lambda)');
    grid on;
end
```
Wait, `psi` is the function from Question B. I should make sure I assume `psi` is available or I can just call `psi_ref` if I knew it, but I don't. I will just call `psi` or `psi_ref` or implement it inline. The prompt says "HINT: A scrambled implementation of the function $\Psi$ is available in the file `psi_ref.p`". So I should probably call `psi_ref(A, b, x)` in my code, or I can just call `psi`. I will use `psi_ref` as suggested by the hint.
Wait, if I use `psi_ref`, I need to know its signature. The hint says `psi_ref(A, b, x)`.
So `psi_ref` takes `A`, `b`, and `x`.
Let's write the MATLAB code for `plot_psi`.

```matlab
function plot_psi(A, b)
    % Generate a vector of lambda values over the interval [-10, 10]
    lambda = linspace(-10, 10, 500);
    
    % Evaluate psi at each lambda value
    % Using arrayfun to apply psi_ref(A, b, x) element-wise
    y = arrayfun(@(x) psi_ref(A, b, x), lambda);
    
    % Plot the results
    plot(lambda, y);
    xlabel('\lambda');
    ylabel('\psi(\lambda)');
    title('Plot of \psi(\lambda)');
    grid on;
end
```
Wait, the prompt says "Write your complete answer to `/app/answers/C.md` in Markdown (LaTeX or Unicode math is fine)."
It doesn't say I have to provide the Matlab code in a code block? "Only this file is graded." So I should provide the explanation and the Matlab code.

Let's review the prompt for C:
"Implement a Matlab function `function plot_psi(A, b)` which plots $\Psi$ for a given matrix $\mathbf{A}$ and right hand side vector $\mathbf{b}$. Plot the function in interval $[-10, 10]$ for the concrete data `A = gallery('poisson', n); b = ones(n*n, 1);` with $n = 10$, as in sub-problem (3b)."

Wait, if the function is `plot_psi(A, b)`, it takes `A` and `b` as arguments. The concrete data is just for context on how it would be called, or maybe the function should hardcode it? "for the concrete data ... as in sub-problem (3b)" usually implies that the examiner will call `plot_psi` with those specific `A` and `b`, or the student should demonstrate that it works for those. Since the signature is `plot_psi(A, b)`, it expects `A` and `b` as inputs. I will provide the generic function that uses the inputs `A` and `b`.

Let's structure the answer:
1. Brief explanation of the approach (discretizing the interval, evaluating $\psi$ using the helper function, plotting).
2. The MATLAB code for `plot_psi`.

Is there anything else? "HINT: A scrambled implementation of the function $\Psi$ is available in the file `psi_ref.p`, which provides the function `psi_ref(A, b, x)`."
So I will use `psi_ref(A, b, x)` in my code.

Let's double check if `arrayfun` is the best way or if a loop is better. `arrayfun` is idiomatic MATLAB for applying a function to each element of an array. Alternatively, a `for` loop or preallocation can be used. I'll use `arrayfun` for conciseness, or a simple loop to be safe and clear. Actually, `arrayfun` is fine.

```matlab
function plot_psi(A, b)
    % Define the range of lambda values
    lambda = linspace(-10, 10, 500);
    
    % Evaluate psi_ref for each lambda value
    psi_vals = arrayfun(@(x) psi_ref(A, b, x), lambda);
    
    % Plot the function
    figure;
    plot(lambda, psi_vals, 'LineWidth', 2);
    xlabel('\lambda');
    ylabel('\psi(\lambda)');
    title('\psi(\lambda) for A and b');
    grid on;
    xlim([-10, 10]);
end
```

Wait, the prompt says "Write your complete answer to `/app/answers/C.md`".
I will write the reasoning and the code.

Reasoning:
To plot the function $\psi(\lambda)$ over the interval $[-10, 10]$, we first generate a dense grid of $\lambda$ values using `linspace`. Then, for each $\lambda$ in this grid, we evaluate the scalar function $\psi(\lambda) = \|(\mathbf{A} + \lambda \mathbf{I})^{-1} \mathbf{b}\|_2^2 - \lambda$. The problem provides a pre-compiled reference function `psi_ref(A, b, x)` which computes exactly this value. We can apply this function element-wise over our grid of $\lambda$ values using MATLAB's `arrayfun` or a `for` loop. Finally, we plot the resulting pairs $(\lambda, \psi(\lambda))$ using `plot`, labeling the axes appropriately.

Code:
```matlab
function plot_psi(A, b)
    % Create a grid of lambda values in the interval [-10, 10]
    lambda_vals = linspace(-10, 10, 500);
    
    % Evaluate psi_ref at each point in the grid
    % psi_ref(A, b, x) computes ||(A + x*I)^(-1)*b||^2 - x
    y_vals = arrayfun(@(x) psi_ref(A, b, x), lambda_vals);
    
    % Plot the function
    plot(lambda_vals, y_vals, 'b-', 'LineWidth', 1.5);
    xlabel('\lambda');
    ylabel('\psi(\lambda)');
    title('Plot of \psi(\lambda)');
    grid on;
    xlim([-10, 10]);
end
```
This looks complete and correct. I will format it nicely in Markdown.
One detail: `psi_ref` might not be in the path if I'm writing this as a standalone answer, but the prompt says "A scrambled implementation ... is available in the file `psi_ref.p`", implying it will be available when the code is run in the exam environment. So using `psi_ref` is correct.

I'll output the answer now.
