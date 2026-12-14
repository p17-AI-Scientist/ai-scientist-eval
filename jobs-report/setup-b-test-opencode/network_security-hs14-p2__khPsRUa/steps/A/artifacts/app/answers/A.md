# Availability and DoS Exam Answers

## Question A: Availability

To determine whether we can offer our clients a Service Level Agreement (SLA) with 99.99% availability for our cloud service, we need to consider the availability of both the server and networking infrastructures.

1. **Server Infrastructure Availability**: The server supplier offers a 99.99% availability. This means that the servers are expected to be operational 99.99% of the time in a year. The downtime can be calculated as follows:
   - Annual downtime = 100% - 99.99% = 0.01%
   - 0.01% of 365 days = 0.01 * 365 = 3.65 minutes per year

2. **Networking Infrastructure Availability**: The network supplier offers a 99.999% availability. This means that the networking infrastructure is expected to be operational 99.999% of the time in a year. The downtime can be calculated as follows:
   - Annual downtime = 100% - 99.999% = 0.001%
   - 0.001% of 365 days = 0.001 * 365 = 0.365 minutes per year

3. **Combined Availability**: To offer an overall SLA with 99.99% availability, we need to ensure that the combined availability of both the server and networking infrastructures meets or exceeds this requirement. The combined availability can be calculated using the formula for the availability of systems in series:
   - Combined availability = Server availability * Network availability
   - Combined availability = 99.99% * 99.999% = 99.989%

4. **Conclusion**: The combined availability of 99.989% is slightly less than the desired 99.99% SLA. Therefore, we cannot offer our clients a SLA with 99.99% availability based on the current infrastructure offerings. To achieve the desired SLA, we would need to either negotiate higher availability from our suppliers or implement additional redundancy and failover mechanisms to compensate for the slight shortfall in combined availability.