

# Answer to Question C

## 1. Theoretical Basis for Order of Convergence
The order of convergence $p$ of a numerical time-stepping scheme characterizes how the global discretization error $E_N$ decreases as the number of steps $N$ increases. For a method of order $p$, the error scales asymptotically with the timestep $h = T/N$ as:
$$ E_N = \|\mathbf{y}(T) - \mathbf{y}^{(N)}\|_2 \approx C h^p = C \left(\frac{T}{N}\right)^p, $$
where $C$ is a constant independent of $N$. Taking the natural logarithm linearizes this relationship:
$$ \log(E_N) \approx -p \log(N) + \log(C T^p). $$
This is a linear equation of the form $y = mx + b$ with $y = \log(E_N)$, $x = \log(N)$, and slope $m = -p$. Therefore, the order of convergence $p$ can be rigorously extracted as the negative slope of the linear regression of $\log(E_N)$ against $\log(N)$ over a sequence of sufficiently large $N$ values.

## 2. Algorithm
To compute the convergence order empirically while avoiding contamination from lower-order terms or round-off noise, we use the following procedure:
1. Compute a highly accurate reference solution $y_{\text{ref}} = \text{lfode45}(f, y_0, T)$ using the given tight tolerances ($10^{-10}$ absolute, $10^{-8}$ relative).
2. For each $N \in \{2^4, 2^5, 2^6, 2^7, 2^8, 2^9\}$, compute the leapfrog approximation $y_N = \text{lf}(f, y_0, T, N)$.
3. Calculate the error norm $E_N = \|y_{\text{ref}} - y_N\|_2$ for each $N$.
4. Perform a least-squares linear fit of $\log(E_N)$ versus $\log(N)$.
5. The convergence order is $p = -\text{slope}$.

## 3. Matlab Implementation
The following function implements the algorithm. It assumes `lf` and `lfode45` are available in the MATLAB path (as defined in Questions A and B, or accessed via the provided `*_ref.p` files in the exam environment).

```matlab
function order = lforder(f, y0, T)
    % 1. Compute the reference solution using high-accuracy ode45
    y_ref = lfode45(f, y0, T);
    
    % 2. Define the sequence of time steps N = 2^k for k = 4, ..., 9
    Ns = 2.^(4:9);
    n_vals = length(Ns);
    errors = zeros(n_vals, 1);
    
    % 3. Compute the 2-norm error for each N
    for i = 1:n_vals
        y_approx = lf(f, y0, T, Ns(i));
        errors(i) = norm(y_ref - y_approx, 2);
    end
    
    % 4. Determine the order of convergence p
    % From log(E) = -p * log(N) + C, the slope of log(E) vs log(N) is -p.
    % polyfit returns [slope, intercept], so we take the negative of the first element.
    p = -polyfit(log(Ns), log(errors), 1)(1);
    order = p;
end
```

## 4. Expected Result and Justification
When called with the specified parameters ($d=1$, $\mathbf{f}(y) = \sin(y)$, $\mathbf{y}(0) = 1$, $T=1$), the function will output a value very close to **2.0**. 

This result is theoretically expected because the leapfrog scheme (3) is a symmetric, second-order accurate method in time. The leapfrog method's local truncation error is $O(h^3)$, which accumulates to a global error of $O(h^2)$ over the interval $[0, T]$. Using the logarithmic regression over $N \in [16, 512]$ effectively suppresses the influence of higher-order error terms and numerical noise, cleanly isolating the dominant quadratic convergence behavior.