---
name: IDS flow statistics
description: Numerical parameters of the IDS used in the exam scenario: 10^7 daily flows, 10⁻⁶ malicious probability, 10⁻⁵ false‑alarm probability.
type: project
category: basic_information
keywords:
  - "IDS daily flow count"
  - "malicious flow probability"
  - "false alarm rate"
  - "IDS exam stats"
usage_scenarios:
  - "Compute expected malicious flows per day"
  - "Estimate false positives for the IDS"
---
The IDS processes $10^{7}$ flows each day. The probability that any given flow is malicious is $10^{-6}$, and a malicious flow always raises an alarm. Legitimate flows raise an alarm with probability $10^{-5}$.

**Why:** These parameters define the IDS performance used in the current university Network Security exam.
**How to apply:** Use them to calculate expected numbers of malicious flows and false alarms when answering exam questions.
