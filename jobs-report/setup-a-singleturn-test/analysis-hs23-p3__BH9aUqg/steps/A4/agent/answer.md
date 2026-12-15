**Problem 3 – Question A4**

We have  

\[
f(x,y)=\sin x \,\cos y ,\qquad (x,y)\in(-3,3)\times(-3,3).
\]

From the previous parts we already know  

\[
\begin{aligned}
f_x &=\cos x\cos y, &
f_y &=-\sin x\sin y ,\\[4pt]
f_{xx}&=-\sin x\cos y, &
f_{yy}&=-\sin x\cos y,\\[4pt]
f_{xy}=f_{yx}&=-\cos x\sin y .
\end{aligned}
\]

Thus the Hessian matrix is  

\[
H_f(x,y)=
\begin{pmatrix}
-\sin x\cos y & -\cos x\sin y\\[2pt]
-\cos x\sin y & -\sin x\cos y
\end{pmatrix}.
\]

--------------------------------------------------------------------
### Critical points

The critical points satisfy  

\[
\cos x\cos y =0,\qquad -\sin x\sin y =0 .
\]

The only solutions inside the open square \((-3,3)^2\) are  

\[
\boxed{(\tfrac{\pi}{2},0),\;(-\tfrac{\pi}{2},0),\;(0,\tfrac{\pi}{2}),\;(0,-\tfrac{\pi}{2})}.
\]

--------------------------------------------------------------------
### Classification by the second‑derivative test  

For a critical point \((x_0,y_0)\) let  

\[
D(x_0,y_0)=\det H_f(x_0,y_0)=f_{xx}(x_0,y_0)\,f_{yy}(x_0,y_0)-\bigl(f_{xy}(x_0,y_0)\bigr)^2 .
\]

*If \(D>0\) and \(f_{xx}>0\) we have a local minimum;  
if \(D>0\) and \(f_{xx}<0\) we have a local maximum;  
if \(D<0\) the point is a saddle;  
if \(D=0\) the test is inconclusive (does not occur here).*

We evaluate the Hessian at each critical point.

| point \((x_0,y_0)\) | \(\sin x_0\) | \(\cos x_0\) | \(\sin y_0\) | \(\cos y_0\) | \(H_f(x_0,y_0)\) | eigenvalues | \(D\) | nature |
|---------------------|--------------|--------------|--------------|--------------|-------------------|--------------|------|--------|
| \((\pi/2,0)\) | \(1\) | \(0\) | \(0\) | \(1\) | \(\begin{pmatrix}-1&0\\0&-1\end{pmatrix}\) | \(-1,\,-1\) | \( (+) \) | **local maximum** |
| \((-\,\pi/2,0)\) | \(-1\) | \(0\) | \(0\) | \(1\) | \(\begin{pmatrix}+1&0\\0&+1\end{pmatrix}\) | \(+1,\,+1\) | \( (+) \) | **local minimum** |
| \((0,\pi/2)\) | \(0\) | \(1\) | \(1\) | \(0\) | \(\begin{pmatrix}0&-1\\-1&0\end{pmatrix}\) | \(+1,\,-1\) | \((-)\) | **saddle point** |
| \((0,-\pi/2)\) | \(0\) | \(1\) | \(-1\) | \(0\) | \(\begin{pmatrix}0&+1\\+1&0\end{pmatrix}\) | \(+1,\,-1\) | \((-)\) | **saddle point** |

*Explanation of the entries*  

- At \((\pi/2,0)\) we have \(\sin x_0=1,\;\cos y_0=1\). Hence \(f_{xx}=f_{yy}=-1\) and the mixed terms vanish; the Hessian is \(-I\), negative definite ⇒ local **maximum** (value \(f=1\)).  

- At \((-\,\pi/2,0)\) we obtain \(f_{xx}=f_{yy}=+1\); the Hessian is \(+I\), positive definite ⇒ local **minimum** (value \(f=-1\)).  

- At \((0,\pm\pi/2)\) the diagonal entries are zero while the off‑diagonal entries are \(\mp1\). The Hessian has eigenvalues \(\pm1\); therefore it is indefinite and each point is a **saddle point** (value \(f=0\)).  

--------------------------------------------------------------------
### Conclusion  

| critical point | classification |
|----------------|----------------|
| \((\pi/2,0)\) | local **maximum** |
| \((-\,\pi/2,0)\) | local **minimum** |
| \((0,\pi/2)\) | **saddle point** |
| \((0,-\pi/2)\) | **saddle point** |

Thus every critical point of \(f\) on \((-3,3)^2\) has been classified.
