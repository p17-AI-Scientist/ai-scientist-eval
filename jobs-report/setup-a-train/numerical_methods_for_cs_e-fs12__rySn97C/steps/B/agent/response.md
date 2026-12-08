

# Question B Solution

## 1. Reformulation as a First-Order System
The `ode45` solver in MATLAB is designed for initial value problems of the form $\dot{\mathbf{z}} = \mathbf{g}(t, \mathbf{z})$ with $\mathbf{z}(t_0) = \mathbf{z}_0$. To apply it to the second-order ODE $\ddot{\mathbf{y}} = \mathbf{f}(\mathbf{y})$, we reduce its order by introducing the velocity variable $\mathbf{v} = \dot{\mathbf{y}}$. This yields the equivalent first-order system:
$$
\begin{cases}
\dot{\mathbf{y}} = \mathbf{v}, \\
\dot{\mathbf{v}} = \mathbf{f}(\mathbf{y}),
\end{cases}
\quad \text{with initial conditions} \quad \mathbf{y}(0) = \mathbf{y}_0, \quad \mathbf{v}(0) = \mathbf{0}.
$$
Defining the augmented state vector $\mathbf{z}(t) = \begin{pmatrix} \mathbf{y}(t) \\ \mathbf{v}(t) \end{pmatrix} \in \mathbb{R}^{2d}$, the system takes the compact form $\dot{\mathbf{z}} = \mathbf{g}(t, \mathbf{z})$ where
$$
\mathbf{g}(t, \mathbf{z}) = \begin{pmatrix} \mathbf{z}_{d+1:2d} \\ \mathbf{f}(\mathbf{z}_{1:d}) \end{pmatrix}, \quad \mathbf{z}(0) = \begin{pmatrix} \mathbf{y}_0 \\ \mathbf{0}_d \end{pmatrix}.
$$
Here $d$ is the dimension of $\mathbf{y}$, and $\mathbf{z}_{1:d}$, $\mathbf{z}_{d+1:2d}$ denote the position and velocity components, respectively.

## 2. MATLAB Implementation
```matlab
function yfinal = lfode45(f, y0, T)
    % Determine system dimension
    d = length(y0);
    
    % Construct initial state z0 = [y0; v0] with v0 = 0
    z0 = [y0; zeros(d, 1)];
    
    % Define the first-order ODE system
    % z(1:d) -> y, z(d+1:end) -> v
    odefun = @(t, z) [z(d+1:end); f(z(1:d))];
    
    % Set requested tolerances
    opts = odeset('AbsTol', 1e-10, 'RelTol', 1e-8);
    
    % Integrate over [0, T]
    [~, z_sol] = ode45(odefun, [0 T], z0, opts);
    
    % Extract y(T)
    yfinal = z_sol(end, 1:d);
end
```

## 3. Rigorous Justification
- **State Vector Construction**: `ode45` expects the initial condition and state vectors to be column vectors. `z0 = [y0; zeros(d, 1)]` correctly assembles the $2d \times 1$ initial state $\begin{pmatrix} \mathbf{y}_0 \\ \mathbf{0} \end{pmatrix}$.
- **ODE Function Mapping**: The anonymous function `odefun` accurately implements the reduced system. It extracts the velocity part `z(d+1:end)` as $\dot{\mathbf{y}}$ and evaluates `f` on the position part `z(1:d)` as $\dot{\mathbf{v}}$, preserving the coupling structure of the original second-order equation.
- **Tolerance Enforcement**: `odeset('AbsTol', 1e-10, 'RelTol', 1e-8)` configures the embedded Runge-Kutta controller used by `ode45`. These parameters bound the local truncation error, ensuring the computed trajectory remains within the requested precision bounds throughout $[0, T]$.
- **Final Value Extraction**: When `tspan` is specified as a two-element vector `[0 T]`, `ode45` guarantees that the output matrix `z_sol` includes a solution row exactly at $t = T$. Indexing `z_sol(end, 1:d)` safely retrieves the position approximation $\mathbf{y}(T)$ regardless of the internal step distribution.
- **Computational Properties**: The implementation relies solely on built-in adaptive stepping and vectorized indexing. Memory consumption is strictly $O(d)$, and the adaptive algorithm automatically adjusts step sizes to maintain the specified tolerances, providing both accuracy and robustness for general continuous $\mathbf{f}$.