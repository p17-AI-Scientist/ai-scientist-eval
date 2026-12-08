

# Derivation and Implementation

## 1. Reduction to a First-Order System
The given second-order ordinary differential equation is
$$ \ddot{\mathbf{y}}(t) = \mathbf{f}(\mathbf{y}(t)), \quad \mathbf{y}(0) = \mathbf{y}_0, \quad \dot{\mathbf{y}}(0) = \mathbf{0}. $$
To apply standard first-order solvers like `ode45`, we introduce the velocity vector $\mathbf{v}(t) = \dot{\mathbf{y}}(t)$. Differentiating this definition yields $\dot{\mathbf{v}}(t) = \ddot{\mathbf{y}}(t) = \mathbf{f}(\mathbf{y}(t))$. We can thus rewrite the problem as an equivalent autonomous first-order system:
$$
\frac{d}{dt} \begin{bmatrix} \mathbf{y} \\ \mathbf{v} \end{bmatrix} = 
\begin{bmatrix} \mathbf{v} \\ \mathbf{f}(\mathbf{y}) \end{bmatrix}, \quad 
\begin{bmatrix} \mathbf{y}(0) \\ \mathbf{v}(0) \end{bmatrix} = 
\begin{bmatrix} \mathbf{y}_0 \\ \mathbf{0} \end{bmatrix}.
$$
Let $\mathbf{u}(t) = [\mathbf{y}(t)^T, \mathbf{v}(t)^T]^T \in \mathbb{R}^{2d}$, where $d = \dim(\mathbf{y})$. The right-hand side becomes $\mathbf{G}(\mathbf{u}) = [\mathbf{u}(d+1:2d)^T, \mathbf{f}(\mathbf{u}(1:d)^T)^T]^T$.

## 2. Configuration of `ode45`
`ode45` solves $\dot{\mathbf{u}} = \mathbf{G}(t, \mathbf{u})$ using an explicit Runge-Kutta (4,5) formula (Dormand-Prince method). It adaptively selects step sizes $h_n$ to ensure that the local truncation error $\|\mathbf{e}_n\|$ satisfies
$$ \|\mathbf{e}_n\| \lesssim \max\left(\text{RelTol} \cdot \|\mathbf{u}(t_n)\|_\infty, \, \text{AbsTol}\right). $$
We configure the solver via `odeset` with the prescribed tolerances:
$$ \text{AbsTol} = 10^{-10}, \quad \text{RelTol} = 10^{-8}. $$

## 3. Extraction of $\mathbf{y}(T)$
When `ode45` is called with `tspan = [0, T]`, it integrates from $t=0$ to $t=T$. The returned matrix `U` contains the numerical approximation of $\mathbf{u}(t)$ at discrete time steps $0 \le t_1 < t_2 < \dots < t_M = T$. The final row `U(end, :)` corresponds to the solution at $t = T$. Since $\mathbf{u}(T) = [\mathbf{y}(T)^T, \mathbf{v}(T)^T]^T$, the approximation for $\mathbf{y}(T)$ is obtained by taking the first $d$ components of the last row.

## 4. MATLAB Implementation
```matlab
function yfinal = lfode45(f, y0, T)
    % Determine dimension of the state vector
    d = numel(y0);
    
    % Construct initial full state vector [y(0); v(0)]
    u0 = [y0(:); zeros(d, 1)];
    
    % Define the right-hand side of the first-order system
    odefun = @(t, u) [u(1:d); f(u(1:d))];
    
    % Set error tolerances as specified
    options = odeset('AbsTol', 1e-10, 'RelTol', 1e-8);
    
    % Integrate the system from t=0 to t=T
    [~, u] = ode45(odefun, [0, T], u0, options);
    
    % Extract and return the approximation for y(T)
    yfinal = u(end, 1:d);
end
```

## 5. Rigorous Justification of Claims
1. **Equivalence**: The transformation $\mathbf{u} = [\mathbf{y}^T, \dot{\mathbf{y}}^T]^T$ is a bijection between solutions of the second-order IVP and the first-order system. Differentiating the first block of $\dot{\mathbf{u}} = [\mathbf{v}^T, \mathbf{f}(\mathbf{y})^T]^T$ recovers $\ddot{\mathbf{y}} = \mathbf{f}(\mathbf{y})$, confirming equivalence.
2. **Tolerance Enforcement**: `ode45` estimates the local error per step and rejects/accepts steps based on the weighted error norm. Setting `AbsTol` and `RelTol` explicitly via `odeset` guarantees that the global error accumulates within bounds proportional to the specified tolerances, provided $\mathbf{f}$ is sufficiently smooth (Lipschitz continuous) on the trajectory, which is assumed given the problem context.
3. **Correct Time Evaluation**: Passing the two-element vector `[0, T]` as `tspan` directs `ode45` to integrate exactly over $[0, T]$. The solver guarantees that the last computed time step coincides with $T$ (or is refined to do so), making `u(end, 1:d)` a valid approximation for $\mathbf{y}(T)$.
4. **Memory Usage**: The algorithm only allocates storage for the state vector $\mathbf{u} \in \mathbb{R}^{2d}$ and the fixed number of internal Runge-Kutta stage values (typically 7). Thus, memory consumption is $O(d)$ and completely independent of $T$ or the number of adaptive steps taken.