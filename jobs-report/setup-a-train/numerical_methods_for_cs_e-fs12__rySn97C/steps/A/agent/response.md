

# Question A Solution

## 1. Derivation of the Update Scheme

The given leapfrog scheme (3) consists of two coupled update equations for a uniform timestep $h = T/N$:
$$
\begin{aligned}
\mathbf{v}_{j+\frac{1}{2}} &= \mathbf{v}_{j-\frac{1}{2}} + h \mathbf{f}(\mathbf{y}_j) \quad &\text{(Velocity update)} \\
\mathbf{y}_{j+1} &= \mathbf{y}_j + h \mathbf{v}_{j+\frac{1}{2}} \quad &\text{(Position update)}
\end{aligned}
$$
We are given the initial condition $\mathbf{y}(0) = \mathbf{y}_0$, $\dot{\mathbf{y}}(0) = \mathbf{v}_0 = 0$, and the ghost-point relation:
$$ \frac{1}{2}\left(\mathbf{v}_{\frac{1}{2}} + \mathbf{v}_{-\frac{1}{2}}\right) = \mathbf{v}_0 = 0 \implies \mathbf{v}_{-\frac{1}{2}} = -\mathbf{v}_{\frac{1}{2}} $$
For the first step $j=0$, applying the velocity update gives:
$$ \mathbf{v}_{\frac{1}{2}} - \mathbf{v}_{-\frac{1}{2}} = h \mathbf{f}(\mathbf{y}_0) $$
Substituting $\mathbf{v}_{-\frac{1}{2}} = -\mathbf{v}_{\frac{1}{2}}$ yields $2\mathbf{v}_{\frac{1}{2}} = h \mathbf{f}(\mathbf{y}_0)$, hence:
$$ \mathbf{v}_{\frac{1}{2}} = \frac{h}{2}\mathbf{f}(\mathbf{y}_0) = \mathbf{v}_0 + \frac{h}{2}\mathbf{f}(\mathbf{y}_0) $$
This provides the required initialization for the half-step velocity.

## 2. Algorithm and Memory Efficiency

To solve for $\mathbf{y}(T) \approx \mathbf{y}_N$, we advance the index $j$ from $0$ to $N-1$. The scheme is a **single-step** method because the state at step $j+1$ depends only on the state at step $j$ (specifically $\mathbf{y}_j$ and $\mathbf{v}_{j-1/2}$). 

We can implement this by maintaining only two state vectors in memory:
- `y` storing the current position $\mathbf{y}_j$
- `v` storing the current half-step velocity $\mathbf{v}_{j-1/2}$

At each iteration, we sequentially update `y` to $\mathbf{y}_{j+1}$ using the current `v`, and then update `v` to $\mathbf{v}_{j+1/2}$ using the newly updated `y`. This in-place updating avoids allocating any arrays of size $N$. The memory footprint is strictly $O(d)$, where $d$ is the dimension of the ODE system, and thus independent of the number of timesteps $N$.

## 3. MATLAB Implementation

```matlab
function yfinal = lf(f, y0, T, N)
    % Compute uniform timestep
    h = T / N;
    
    % Initialize half-step velocity v_{-1/2} = 0, then derive v_{1/2}
    v = zeros(size(y0)); 
    v = v + (h/2) * f(y0);  % v now holds v_{1/2}
    
    % Initialize position
    y = y0;
    
    % Time-stepping loop
    for j = 1:N
        % Position update: y_{j} <- y_{j-1} + h * v_{j-1/2}
        y = y + h * v;
        
        % Velocity update: v_{j-1/2} <- v_{j-1/2} + h * f(y_j)
        v = v + h * f(y);
    end
    
    yfinal = y;
end
```

## 4. Correctness and Complexity Verification

- **Correctness**: The code follows the derived update formulas exactly. The loop runs $N$ times, producing $\mathbf{y}_1, \mathbf{y}_2, \dots, \mathbf{y}_N$ successively. The final value `yfinal` returns $\mathbf{y}_N \approx \mathbf{y}(T)$.
- **Memory Complexity**: Only scalar variables (`h`, `N`, `T`, `j`, `yfinal`) and two $d$-dimensional vectors (`y`, `v`) are stored. No history arrays or vectors of length $N$ are allocated. Thus, memory usage is $\Theta(d)$ and does not scale with $N$, satisfying the efficiency requirement.
- **Stability/Consistency Note**: The leapfrog method is a second-order accurate, symplectic integrator, making it highly suitable for conservative $\ddot{\mathbf{y}} = \mathbf{f}(\mathbf{y})$ systems, though stability depends on the stiffness of $\mathbf{f}$ and the choice of $h$.