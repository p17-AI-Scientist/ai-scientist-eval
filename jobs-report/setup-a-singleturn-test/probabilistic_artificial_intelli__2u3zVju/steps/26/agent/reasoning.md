We need compute gradient with respect to sigma of expectation of ReLU(w x) where x~N(0, sigma^2). Use reparam trick: x = sigma * epsilon, epsilon~N(0,1). Then expectation = E_eps[ReLU(w sigma epsilon)] = E[ max(0, w sigma epsilon) ] = w sigma E[ epsilon * 1_{epsilon > 0} ] assuming w>0, sigma>0. Actually need indicator epsilon>0 because w sigma >0. So expectation = w sigma * E[ epsilon * 1_{epsilon>0} ].

Define mu_a = E[ epsilon 1_{(a,∞)}(epsilon) ]. For a=0, mu_0 = E[ epsilon 1_{epsilon>0} ]. So expectation = w sigma * mu_0.

Now gradient w.r.t sigma: derivative of w sigma mu_0 = w mu_0 (since mu_0 independent of sigma). So gradient = w mu_0.

Thus matches option E: w mu_0.

Check options: E) w mu_0 . So answer: {"selected":["E"]}