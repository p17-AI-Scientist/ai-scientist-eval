**Problem A3**

We consider the linear first‑order ODE  

\[
y'(x)+\frac{1}{x}\,y(x)=\sin x ,\qquad x\in(0,\infty).
\]

--------------------------------------------------------------------
### 1. General solution  

The integrating factor is  

\[
\mu(x)=\exp\!\left(\int\frac{1}{x}\,dx\right)=\exp(\ln x)=x\;(x>0).
\]

Multiplying the equation by \(\mu\) gives  

\[
x\,y'(x)+y(x)=x\sin x\;\Longrightarrow\;(x\,y(x))'=x\sin x .
\]

Integrating once:

\[
x\,y(x)=\int x\sin x\,dx+C ,\qquad C\in\mathbb R .
\]

Compute the integral by parts (\(u=x,\;dv=\sin x\,dx\)):

\[
\int x\sin x\,dx =-x\cos x+\int\cos x\,dx
                 =-x\cos x+\sin x .
\]

Hence  

\[
x\,y(x)=-x\cos x+\sin x + C,
\qquad\text{so}\qquad
\boxed{\,y(x)= -\cos x+\frac{\sin x}{x}+\frac{C}{x}\,},\qquad C\in\mathbb R .
\]

Thus every real‑valued solution on \((0,\infty)\) is of this form.

--------------------------------------------------------------------
### 2. Boundedness of the solutions  

We examine each term of the general solution on the whole interval \((0,\infty)\).

| term | behaviour as \(x\to 0^{+}\) | behaviour as \(x\to\infty\) | bounded? |
|------|----------------------------|-----------------------------|----------|
| \(-\cos x\) | \(\displaystyle -\cos x\to -1\) | \(-\cos x\) oscillates between \(-1\) and \(1\) | **yes** |
| \(\displaystyle\frac{\sin x}{x}\) | \(\displaystyle\frac{\sin x}{x}\to 1\) (since \(\sin x\sim x\)) | \(\displaystyle\frac{\sin x}{x}\to 0\) (by the squeeze theorem) | **yes** |
| \(\displaystyle\frac{C}{x}\) | \(\displaystyle\frac{C}{x}\to\pm\infty\) unless \(C=0\) | \(\displaystyle\frac{C}{x}\to 0\) | **no**, unless \(C=0\) |

The only way to avoid an unbounded term at the left endpoint \(0\) is to set the integration constant to zero.  

Consequently, the **unique bounded solution on \((0,\infty)\)** is obtained for \(C=0\):

\[
\boxed{\,y_{\mathrm{b}}(x)= -\cos x+\frac{\sin x}{x}\,}.
\]

For any \(C\neq0\) the term \(C/x\) blows up as \(x\downarrow0\), so the corresponding solution is unbounded on \((0,\infty)\).

--------------------------------------------------------------------
### 3. Summary  

*General solution*  

\[
\displaystyle y(x)= -\cos x+\frac{\sin x}{x}+\frac{C}{x},\qquad C\in\mathbb R .
\]

*Bounded solutions on \((0,\infty)\)*  

\[
\displaystyle y_{\mathrm{b}}(x)= -\cos x+\frac{\sin x}{x}\quad (\text{corresponding to }C=0).
\]

All other solutions (those with \(C\neq0\)) are unbounded because of the singular term \(C/x\) near \(x=0\).
