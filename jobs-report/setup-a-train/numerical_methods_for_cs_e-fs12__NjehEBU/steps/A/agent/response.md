

# Derivation and Implementation

## 1. Initialization Step ($\mathbf{v}_{1/2}$)
The leapfrog scheme (3) evaluated at $j=0$ yields:
$$ \frac{\mathbf{v}_{1/2} - \mathbf{v}_{-1/2}}{h} = \mathbf{f}(\mathbf{y}_0) \implies \mathbf{v}_{-1/2} = \mathbf{v}_{1/2} - h\mathbf{f}(\mathbf{y}_0) $$
The problem specifies the initial condition for the staggered velocities:
$$ \frac{1}{2}\left(\mathbf{v}_{1/2} + \mathbf{v}_{-1/2}\right) = \dot{\mathbf{y}}(0) = \mathbf{v}_0 $$
Substituting the expression for $\mathbf{v}_{-1/2}$ into the initial condition:
$$ \frac{1}{2}\left(\mathbf{v}_{1/2} + (\mathbf{v}_{1/2} - h\mathbf{f}(\mathbf{y}_0))\right) = \mathbf{v}_0 $$
$$ \mathbf{v}_{1/2} - \frac{h}{2}\mathbf{f}(\mathbf{y}_0) = \mathbf{v}_0 \implies \mathbf{v}_{1/2} = \mathbf{v}_0 + \frac{h}{2}\mathbf{f}(\mathbf{y}_0) $$
Given $\mathbf{v}_0 = 0$, this simplifies to the initialization:
$$ \mathbf{v}_{1/2} = \frac{h}{2}\mathbf{f}(\mathbf{y}_0) $$

## 2. Leapfrog Time-Stepping Loop
For $j \ge 1$, the scheme (3) provides explicit updates. Rearranging the two equations in (3):
$$ \mathbf{y}_j = \mathbf{y}_{j-1} + h \mathbf{v}_{j-1/2} $$
$$ \mathbf{v}_{j+1/2} = \mathbf{v}_{j-1/2} + h \mathbf{f}(\mathbf{y}_j) $$
We iterate this process for $j = 1, 2, \dots, N-1$. After these $N-1$ iterations, the state variables hold $\mathbf{y}_{N-1}$ and $\mathbf{v}_{N-1/2}$.

## 3. Final Step to $T$
To reach the final time $T$ (corresponding to index $N$), we perform one last position update using the most recently computed half-step velocity:
$$ \mathbf{y}_N = \mathbf{y}_{N-1} + h \mathbf{v}_{N-1/2} $$
This $\mathbf{y}_N$ is the approximation for $\mathbf{y}(T)$.

## 4. Memory Efficiency Argument
The algorithm maintains only two state vectors: the current position $\mathbf{y}$ and the current half-step velocity $\mathbf{v}_{1/2}$. Their memory footprint is $O(d)$, where $d$ is the dimension of the ODE system. No arrays, logs, or historical values of size $N$ are ever allocated. Therefore, the memory usage is strictly independent of the number of timesteps $N$.

## 5. MATLAB Implementation
```matlab
function yfinal = lf(f, y0, T, N)
    h = T / N;
    y = y0;
    v_half = 0.5 * h * f(y);
    
    for j = 1:N-1
        y = y + h * v_half;
        v_half = v_half + h * f(y);
    end
    
    y = y + h * v_half;
    yfinal = y;
end
```