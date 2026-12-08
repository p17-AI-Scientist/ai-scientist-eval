Let
\[
\mathbf v(t)=\dot{\mathbf y}(t).
\]
Then the second-order ODE (4),
\[
\ddot{\mathbf y}=\mathbf f(\mathbf y),\qquad 
\mathbf y(0)=\mathbf y_0,\qquad \dot{\mathbf y}(0)=\mathbf 0,
\]
is equivalent to the first-order system
\[
\begin{cases}
\dot{\mathbf y}=\mathbf v,\\[2mm]
\dot{\mathbf v}=\mathbf f(\mathbf y),
\end{cases}
\qquad
\begin{cases}
\mathbf y(0)=\mathbf y_0,\\[1mm]
\mathbf v(0)=\mathbf 0.
\end{cases}
\]
Thus, with the state vector
\[
\mathbf z(t)=
\begin{bmatrix}
\mathbf y(t)\\
\mathbf v(t)
\end{bmatrix}
\in\mathbb R^{2d},
\]
we solve
\[
\dot{\mathbf z}
=
\begin{bmatrix}
\mathbf v\\
\mathbf f(\mathbf y)
\end{bmatrix},
\qquad
\mathbf z(0)
=
\begin{bmatrix}
\mathbf y_0\\
\mathbf 0
\end{bmatrix}.
\]
After integrating from \(0\) to \(T\), the approximation of \(\mathbf y(T)\) is given by the first \(d\) components of \(\mathbf z(T)\).

```matlab
function yfinal = lfode45(f, y0, T)
% LFODE45  Solve y'' = f(y), y(0)=y0, y'(0)=0, on [0,T] using ode45.
%
% The second-order ODE is rewritten as the first-order system
%   y' = v
%   v' = f(y)
% with initial values y(0)=y0 and v(0)=0.

    shape0 = size(y0);
    y0 = y0(:);                 % use column vectors internally
    d  = numel(y0);

    z0 = [y0; zeros(d,1)];      % state z = [y; v], with v(0)=0

    % Right-hand side of the first-order system.
    rhs = @(t,z) [ z(d+1:end); f(z(1:d))(:) ];

    % Requested tolerances.
    options = odeset('AbsTol', 1e-10, 'RelTol', 1e-8);

    [~, Z] = ode45(rhs, [0, T], z0, options);

    % Extract y(T), the first d components of the final state.
    yfinal = reshape(Z(end,1:d), shape0);
end
```

The call to `ode45` uses the specified tolerances `AbsTol = 1e-10` and `RelTol = 1e-8`. The return value `yfinal` is the numerical approximation to \(\mathbf y(T)\).
