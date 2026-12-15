

To determine the average total number of alarms generated per day, we calculate the expected number of true alarms (triggered by malicious flows) and false alarms (triggered by legitimate flows), then sum them.

**1. Expected number of malicious flows**
Given $10^7$ total flows per day and a probability of $10^{-6}$ that a flow is malicious:
$$E[\text{Malicious}] = 10^7 \times 10^{-6} = 10 \text{ flows/day}$$

**2. Expected number of legitimate flows**
The remaining flows are legitimate:
$$E[\text{Legitimate}] = 10^7 - 10 = 9,\!999,\!990 \text{ flows/day}$$

**3. Expected true alarms**
The problem states that every malicious flow raises an alarm (probability $= 1$):
$$\text{True Alarms} = 10 \times 1 = 10$$

**4. Expected false alarms**
Each legitimate flow raises an alarm with probability $10^{-5}$:
$$\text{False Alarms} = 9,\!999,\!990 \times 10^{-5} = 99.9999$$
*(Note: It is standard practice to approximate the legitimate flow count as $10^7$, which yields exactly $100$ false alarms.)*

**5. Total expected alarms**
Summing the two components gives the total average alarms per day:
$$\text{Total Alarms} = \text{True Alarms} + \text{False Alarms} = 10 + 99.9999 = 109.9999$$

Rounding to the nearest integer, the IDS generates approximately **110** alarms per day on average.