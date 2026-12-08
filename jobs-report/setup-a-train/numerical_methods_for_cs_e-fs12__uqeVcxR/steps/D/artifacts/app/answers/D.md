```matlab
function y = multA(n, f, x)
% Computes y = A*x, where A(i,j) = f((i+j)/n), i,j = 1,...,n.
%
% A is a Hankel matrix. If P is the reversal matrix, then P*A is
% Toeplitz. We multiply by that Toeplitz matrix using a circulant
% embedding, which can be done with FFTs in O(n log n).

    x = x(:);
    N = 2*n;

    % First column of the circulant embedding of T = P*A.
    % T(i,j) = f((n+1-i+j)/n) = t_{i-j}, where
    % t_d = f((n+1-d)/n), d = -(n-1),...,n-1.
    c = zeros(N,1);

    c(1) = f((n+1)/n);                 % t_0
    for k = 1:n-1
        c(k+1)     = f((n+1-k)/n);     % t_k
        c(N-k+1)   = f((n+1+k)/n);     % t_{-k}
    end

    v = [x; zeros(n,1)];

    % Circulant multiplication via FFT.
    z = real(ifft(fft(c).*fft(v)));
    Tx = z(1:n);

    % Recover A*x from T*x by undoing the row reversal:
    % T = P*A, P = P^{-1}, so A = P*T and y = P*(T*x) = flipud(T*x).
    y = flipud(Tx);
end
```

For \(n=10\), \(x=(1,2,\dots,10)^T\), and \(f(x)=\sin(x)\), the command

```matlab
n = 10;
f = @sin;
x = (1:n)';
y = multA(n, f, x);
norm_y = norm(y)
```

gives

\[
\boxed{\|\mathbf y\|_2 \approx 154.526994979 }.
\]

The computational cost is dominated by the two FFT/IFFT operations of length \(2n\), hence it is \(O(n\log n)\).
