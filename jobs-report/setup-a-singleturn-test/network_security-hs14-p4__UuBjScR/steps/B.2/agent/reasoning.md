We need compute false alarms per day: false alarms = legitimate flows that raise alarm. Total flows = 10^7 per day. Malicious probability = 1e-6, so expected malicious flows = 10^7 * 1e-6 = 10. So legitimate flows = total - malicious = 10^7 - 10 ≈ 9,999,990 (but we can treat expected). Probability a legitimate flow raises alarm = 1e-5. Expected false alarms = legitimate * 1e-5 = (10^7 - 10) * 1e-5 = 10^7*1e-5 - 10*1e-5 = 100 - 0.0001 ≈ 99.9999 ≈ 100 (rounded). So answer: about 100 false alarms per day.

Provide reasoning. File path /app/answers/B.2.md. Need output only the content.

Write in markdown:

**Answer** ... include calculation.

Let's produce.