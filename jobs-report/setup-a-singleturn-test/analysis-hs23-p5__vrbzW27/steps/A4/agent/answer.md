**Solution of the initial value problem**

\[
y' + y = x^{3}, \qquad y(1)=1 ,\qquad x\in(0,\infty).
\]

---

### 1.  Solving the linear ODE  

The equation is linear with constant coefficient 1 in front of \(y\).  
The integrating factor is  

\[
\mu(x)=e^{\int 1\,dx}=e^{x}.
\]

Multiplying the differential equation by \(\mu\) gives  

\[
e^{x}y' + e^{x}y = \bigl(e^{x}y\bigr)' = x^{3}e^{x}.
\]

Hence  

\[
\bigl(e^{x}y\bigr)' = x^{3}e^{x}.
\]

Integrating from an arbitrary point to \(x\),

\[
e^{x}y = \int x^{3}e^{x}\,dx + C .
\]

The integral is computed by repeated integration by parts (or by the formula  
\(\int x^{n}e^{x}dx = e^{x}\sum_{k=0}^{n}(-1)^{k}\frac{n!}{(n-k)!}x^{n-k}\)):

\[
\begin{aligned}
\int x^{3}e^{x}\,dx
&= e^{x}\bigl(x^{3}-3x^{2}+6x-6\bigr)+C_{1}.
\end{aligned}
\]

Therefore  

\[
e^{x}y = e^{x}\bigl(x^{3}-3x^{2}+6x-6\bigr)+C,
\]

and dividing by \(e^{x}\)

\[
\boxed{\,y(x)=x^{3}-3x^{2}+6x-6+Ce^{-x}\,},\qquad x>0 .
\]

---

### 2.  Determining the constant from the initial condition  

Insert \(x=1\) and \(y(1)=1\):

\[
1 = 1^{3}-3\cdot1^{2}+6\cdot1-6 + C e^{-1}
   = (1-3+6-6) + C e^{-1}
   = -2 + C e^{-1}.
\]

Thus  

\[
C e^{-1}=3 \quad\Longrightarrow\quad C = 3e .
\]

---

### 3.  Final expression  

\[
\boxed{\,y(x)=x^{3}-3x^{2}+6x-6+3e^{\,1-x}\,},\qquad x\in(0,\infty).
\]

---

### 4.  Verification  

*Derivative:*  

\[
y'(x)=3x^{2}-6x+6-3e^{\,1-x}.
\]

*Plug into the equation:*  

\[
y'(x)+y(x)=\bigl(3x^{2}-6x+6-3e^{\,1-x}\bigr)
          +\bigl(x^{3}-3x^{2}+6x-6+3e^{\,1-x}\bigr)=x^{3}.
\]

Hence the function satisfies the differential equation.  

At \(x=1\),

\[
y(1)=1^{3}-3\cdot1^{2}+6\cdot1-6+3e^{0}=1-3+6-6+3=1,
\]

which matches the prescribed initial value.

Thus the unique solution on \((0,\infty)\) of the given initial value problem is  

\[
\boxed{y(x)=x^{3}-3x^{2}+6x-6+3e^{\,1-x}}.
\]
