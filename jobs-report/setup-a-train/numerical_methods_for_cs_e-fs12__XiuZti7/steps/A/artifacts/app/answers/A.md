```matlab
function yfinal = lf(f, y0, T, N)
% LF  Leapfrog method for y'' = f(y), y(0)=y0, y'(0)=0.
% Uses N uniform timesteps on [0,T]. Memory usage is O(1) in N.

    if N == 0
        yfinal = y0;
        return;
    end

    h = T / N;
    y = y0;

    % Initial half-step velocity:
    % v_{1/2} = v_0 + (h/2) f(y_0) = (h/2) f(y_0),
    % because v_0 = 0.
    vhalf = (h/2) * f(y);

    % First full step: y_1 = y_0 + h v_{1/2}.
    y = y + h * vhalf;

    % Remaining steps. At the beginning of each iteration, y = y_j
    % and vhalf = v_{j-1/2}. Then form v_{j+1/2} and y_{j+1}.
    for j = 1:N-1
        vhalf = vhalf + h * f(y);   % v_{j+1/2} = v_{j-1/2} + h f(y_j)
        y = y + h * vhalf;          % y_{j+1} = y_j + h v_{j+1/2}
    end

    yfinal = y;
end
```

### Justification

The scheme is
\[
\frac{v_{j+1/2}-v_{j-1/2}}{h}=f(y_j),
\qquad
\frac{y_{j+1}-y_j}{h}=v_{j+1/2}.
\]
Thus
\[
v_{j+1/2}=v_{j-1/2}+h f(y_j),
\qquad
y_{j+1}=y_j+h v_{j+1/2}.
\]

Since \(v_0=0\), the initial condition
\[
\frac12\left(v_{1/2}+v_{-1/2}\right)=v_0=0
\]
together with the first scheme equation gives
\[
v_{1/2}-v_{-1/2}=h f(y_0),
\qquad
v_{1/2}+v_{-1/2}=0.
\]
Adding these equations yields
\[
2v_{1/2}=h f(y_0),
\]
so
\[
v_{1/2}=\frac h2 f(y_0),
\]
as used in the code.

The code stores only the current position \(y_j\) and the current half-step velocity \(v_{j-1/2}\) or \(v_{j+1/2}\). Therefore its memory usage is independent of \(N\). It performs one evaluation of \(f\) per timestep, so its cost is \(O(N)\), and after the loop it returns \(y_N \approx y(T)\).
