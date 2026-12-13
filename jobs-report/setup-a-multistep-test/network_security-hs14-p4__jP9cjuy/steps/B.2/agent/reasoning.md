We need false alarms: legitimate flows that raise alarm. Number of legitimate flows = total - malicious expected. But we can compute expected false alarms = number of legitimate flows * false positive probability.

Total flows N = 10^7. Expected malicious flows = 10 (from previous). Expected legitimate = N - 10 ≈ 9,999,990. False positive rate = 10^{-5}. Expected false alarms = 9,999,990 * 10^{-5} = 99.9999 ≈ 100. So answer ~100 per day.

Provide reasoning.