We need to classify critical points using Hessian. We have Hessian matrix:

H = [ -sin x cos y , -cos x sin y; -cos x sin y , - sin x cos y ]

At each critical point compute Hessian and eigenvalues or determinant.

Recall second derivative test for functions of two variables: at a critical point (x0,y0), compute D = f_xx f_yy - (f_xy)^2. If D>0 and f_xx>0 -> local min; D>0 and f_xx<0 -> local max; D<0 -> saddle; D=0 inconclusive.

Compute for each point.

First point: (π/2,0). sin(π/2)=1, cos(π/2)=0. cos0=1, sin0=0.

Compute entries:
f_xx = - sin x cos y = - (1)*(1)= -1.
f_yy = same = - sin x cos y = -1.
f_xy = - cos x sin y = - (0)*(0)=0.

Thus D = (-1)(-1) - 0 = 1 >0, f_xx = -1 <0 => local maximum.

Second: (-π/2,0). sin(-π/2) = -1, cos(-π/2)=0. cos0=1, sin0=0.

f_xx = - sin x cos y = - (-1)*1 = +1.
f_yy = same = +1.
f_xy = - cos x sin y = -(0)*0 =0.

D = 1*1 -0=1>0, f_xx=1>0 => local minimum.

Third: (0, π/2). sin0=0, cos0=1. cos(π/2)=0, sin(π/2)=1.

f_xx = - sin x cos y = -0*0=0.
f_yy = same =0.
f_xy = - cos x sin y = -(1)*1 = -1.

D = (0)(0) - (-1)^2 = -1 <0 => saddle point.

Fourth: (0, -π/2). sin0=0, cos0=1. cos(-π/2)=0, sin(-π/2) = -1.

f_xx = - sin x cos y = -0*0 =0.
f_yy =0.
f_xy = - cos x sin y = -(1)*(-1)= +1.

D = 0*0 - (1)^2 = -1 <0 => saddle point.

Thus classification.

Provide reasoning, mention Hessian eigenvalues maybe.

Let's craft answer.