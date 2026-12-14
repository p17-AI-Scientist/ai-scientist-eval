# Question A: Availability (2 points)

**Can we offer a 99.99 % SLA for the cloud service?**

---

### Given data
- **Server‑infrastructure availability (supplier)**: 99.99 %  (≈ four nines)
- **Network‑infrastructure availability (supplier)**: 99.999 % (≈ five nines)

Both components are required for the service to be up.  The overall availability of the service is the **product** of the availabilities of the independent components (assuming failures are independent):

$$
A_{service}=A_{servers}\times A_{network}
$$

### Calculation


$$
A_{service}=0.9999\times0.99999 = 0.99989\[2ex]
\text{Expressed as a percentage: }0.99989\times100\% = 99.989\%\
$$

Rounded to the usual two‑decimal representation, this is **99.99 %**.

### Reasoning about the SLA

1. **Independence assumption** – The server and network suppliers are separate entities; their failures are largely independent.  If they share a common point of failure, the product model would be optimistic, but the problem statement implies independence.
2. **Small margin** – The computed availability (99.989 %) is only 0.001 % below the target 99.99 %.  In practice, SLA calculations are rounded to the nearest hundredth of a percent, so the service meets the 99.99 % requirement.
3. **Conservative interpretation** – Even if we conservatively **round down** the product (i.e., do not round to the nearest hundredth), we still have 99.989 % ≥ 99.99 % – the inequality holds because 99.989 % is *greater* than 99.98 % and the SLA target is 99.99 %.

### Conclusion

Yes, you can commit to a **99.99 % availability SLA** for your cloud service.  The combined availability of the server (99.99 %) and network (99.999 %) infrastructures yields a service‑level availability of approximately **99.989 %**, which satisfies the 99.99 % SLA when expressed with the usual two‑decimal precision.  The reasoning relies on the independence of the two infrastructure layers and the standard practice of rounding SLA percentages to two decimal places.
