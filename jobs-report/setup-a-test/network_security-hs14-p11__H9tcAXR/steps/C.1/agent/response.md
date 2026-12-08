

**Direct Answer:** No, full disclosure is highly unlikely to help and would likely cause significant operational, legal, and reputational harm to the bank.

**Rigorous Reasoning:**

1. **Accelerated Exploitation Risk:** Full disclosure publicly details the vulnerability's mechanics and exploit paths. Malicious actors will immediately analyze the advisory and develop attacks targeting the bank and other customers. Since the application is business-critical, this drastically increases the probability of a successful breach, data exfiltration, or service disruption before a vendor patch can be developed and deployed.

2. **Regulatory & Compliance Violations:** Swiss banks operate under stringent regulatory frameworks (e.g., FINMA IT outsourcing circulars, Swiss Data Protection Act, GDPR/ULP). Publicly disclosing a critical vulnerability without first implementing compensating controls or having a remediation strategy in place can be interpreted as a failure in risk management. This could trigger regulatory audits, substantial fines, or sanctions affecting the bank's license to operate.

3. **Contractual & Legal Consequences:** Customized enterprise software agreements almost always contain strict confidentiality, non-disclosure, and liability limitation clauses. Unilateral full disclosure constitutes a material breach of contract. The vendor could respond with legal action to suppress the disclosure, void support warranties, or shift liability back to the bank. This destroys the commercial partnership and eliminates any chance of cooperative patch development.

4. **Reputational & Market Damage:** In the financial sector, trust is a primary asset. Publicizing a critical flaw in a proprietary, business-critical application signals to clients, investors, and competitors that the bank's third-party risk management has failed. The resulting loss of confidence can lead to client attrition, stock depreciation, and heightened media scrutiny that outweighs any potential vendor pressure.

5. **Ineffective Vendor Pressure Tactic:** Public shaming rarely forces technical teams to prioritize complex, customized code fixes. Vendors typically respond to contractual penalties, financial leverage, or structured executive negotiations rather than public opinion. Public disclosure often makes vendors defensive, prompting them to issue legal cease-and-desist orders or blame client-side misconfiguration rather than allocating engineering resources to the fix.

**Conclusion:** Full disclosure introduces unacceptable security, legal, and regulatory risks without guaranteeing vendor cooperation. A far more effective and responsible strategy involves enforcing contractual SLAs, implementing immediate compensating controls (e.g., virtual patching, WAF rules, network microsegmentation), and escalating through formal commercial or legal channels to compel the vendor to prioritize the remediation.