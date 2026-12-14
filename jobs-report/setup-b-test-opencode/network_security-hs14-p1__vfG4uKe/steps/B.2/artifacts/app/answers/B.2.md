## Answer to Question B.2

**Post‑disclosure risk** refers to the interval after a vulnerability has been publicly disclosed (or reported to the vendor) but before a remedial patch is released to users.  In the vulnerability‑lifecycle terminology the two bounding events are:

1. **Disclosure** – the moment the vulnerability information is shared with the vendor or the public.  From this point onward the details are potentially known to attackers, enabling them to develop or deploy exploits.
2. **Patch available** – the moment the vendor publishes a security update that addresses the vulnerability.  Once a patch exists, users can begin mitigating the risk, even if they have not yet applied it.

Hence, the post‑disclosure risk spans the time **between *disclosure* and *patch available***.

*Reasoning*:  After disclosure the vulnerability’s details are in the wild; attackers can create reliable exploits.  Until a patch is released, there is no official mitigation, so systems remain exposed.  When a patch becomes available, the window of uncontrolled exposure ends, although the risk may persist until the patch is actually installed.
