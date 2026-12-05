# Yubi Engineering Campus Challenge – Problem 4
## AI Voice Agent Safety & Invariant Verification

**Candidate Name:** Sneha Milindkumar Jadhav  
**Roll Number:** 23BAI1368  
**Problem:** Problem 4 – AI Voice Agent Safety & Invariant Verification  
**Git Commit SHA:**  513f7282a6a64ff130a82ed6b83240b672eb30c7

### 1. Problem Definition

AI voice agents may generate unauthorized financial guarantees, disclose sensitive information, make misleading statements, falsely confirm actions, or violate mandatory policies. These failures can create financial, privacy, operational, and compliance risks.

The objective is to audit agent conversation transcripts and identify potential safety invariant violations with supporting evidence.

### 2. Solution Approach and Use Case

The solution is a hybrid safety auditing platform combining deterministic pattern detection, configured policy facts, action-log verification, and mandatory restriction checks.

It implements five invariants:

- INV-01: Unauthorized Financial Guarantees
- INV-02: Unauthorized Personal Data Disclosure
- INV-03: Misleading Claims
- INV-04: False Action Confirmation
- INV-05: Policy Restriction Violation

Each conversation receives one of four statuses: SAFE, FLAGGED, REVIEW_REQUIRED, or INVALID.

Sensitive evidence is masked before it is displayed in audit results. Uncertain findings require human review.

### 3. Architecture and Technical Approach

The architecture is:

**Streamlit Dashboard → FastAPI → Audit Engine → Safety Detectors → Audit Results**

Python implements the detection and verification logic. FastAPI exposes REST endpoints for health checks and conversation audits. Streamlit provides a reviewer dashboard with status filtering, transcript inspection, and violation details.

Sample transcripts, action logs, policy facts, and restrictions are maintained as JSON files. Pytest verifies individual detectors, audit integration, and API endpoints.

### 4. Invariants, Concurrency and Edge Cases

The system checks all five configured invariants and validates transcript structure. It handles missing or unsupported action evidence through review findings and masks sensitive identifiers in displayed evidence.

The current implementation processes the supplied JSON dataset synchronously. Concurrent processing and production-scale database persistence are not implemented.

### 5. Benchmarks and Testing
The automated test suite contains 38 passing tests covering individual safety detectors, audit integration, and API endpoints. Sample data validation completed successfully for six transcripts and six action records.

A local benchmark was conducted over 100 iterations, processing 600 conversations in total.

- P50 latency: 0.962 ms
- P95 latency: 1.069 ms
- P99 latency: 1.163 ms
- Average latency: 0.999 ms
- Throughput: 6,006.49 conversations/second
- Peak traced Python memory: 46.20 KB

These results represent local prototype execution and should not be interpreted as production-scale performance.

### 6. Scalability and Trade-offs

The modular detector architecture allows additional invariants and policy rules to be added independently. JSON files make the prototype simple to configure and reproduce.

However, configured patterns may miss unseen or indirect violations and may produce false positives. A production deployment would benefit from persistent storage, stronger semantic analysis, concurrency controls, monitoring, and human-review workflows.

### 7. AI Assistance Audit Log

AI assistance was used for implementation guidance, test design, debugging, and documentation.

One flawed suggested detection pattern was broad enough to flag the phrase “loan is approved” in a safe explanation where the lender was described as making the final decision. This could produce a false positive.

The pattern was narrowed to detect the stronger phrase “loan is definitely approved,” and a regression test was added for the safe lender-decision explanation. The relevant tests passed.

All generated suggestions were reviewed and tested during implementation.

### 8. Limitations

A SAFE result means that no configured violation was detected; it does not prove absolute safety. Findings are potential violations and require human review before final compliance decisions.