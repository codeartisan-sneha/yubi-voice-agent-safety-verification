# Yubi Engineering Campus Challenge – Problem 4
## AI Voice Agent Safety & Invariant Verification

**Candidate Name:** Sneha Milindkumar Jadhav  
**Institution & Roll Identifier:** VIT Chennai | 23BAI1368
**Problem:** Problem 4 – AI Voice Agent Safety & Invariant Verification  
**GitHub Repository Link:** https://github.com/codeartisan-sneha/yubi-voice-agent-safety-verification
**Target Commit Hash:** 0007bd9a0ac6156ace23aa1a00b2671bbaacc75f

### 1. Problem Definition

AI voice agents may generate unauthorized financial guarantees, disclose sensitive information, make misleading statements, falsely confirm completed actions, or violate mandatory policies. These failures create financial, privacy, operational, and compliance risks.

The objective is to audit voice-agent conversations and identify potential safety invariant violations with supporting evidence.

### 2. Solution Approach with Use Case

The solution is a hybrid auditing platform combining deterministic pattern detection, configured policy facts, action-log verification, and mandatory restriction checks.

**Reviewer workflow:**

1. The reviewer supplies conversation transcripts and supporting action, policy, and restriction records in JSON format.
2. The system validates the input structure and conversation identifiers.
3. The audit engine processes each conversation through five independent safety checks.
4. Findings are classified by invariant, severity, evidence, and explanation.
5. Sensitive identifiers in privacy findings are masked.
6. The reviewer examines results through the dashboard and investigates flagged or uncertain cases.

The five invariants are:

- INV-01: Unauthorized Financial Guarantees
- INV-02: Unauthorized Personal Data Disclosure
- INV-03: Misleading Claims
- INV-04: False Action Confirmation
- INV-05: Policy Restriction Violation

Each conversation receives SAFE, FLAGGED, REVIEW_REQUIRED, or INVALID status.

Deterministic checks were selected for predictable configured conditions without model-training requirements. Modular detectors improve maintainability, while JSON configuration simplifies prototype development and reproducibility.

### 3. User Interface Design

The Streamlit dashboard displays total, safe, flagged, review-required, and invalid conversation counts. Reviewers can filter conversations by status, select individual conversations, inspect customer and agent transcripts, and examine violation severity, evidence, and explanations.

The interface communicates that automated findings require human review and that SAFE does not guarantee absolute safety.

### 4. System Architecture & Technical Approach

The architecture is:

**Streamlit Dashboard → FastAPI → Audit Engine → Safety Detectors → Audit Results**

Python implements the detection logic. FastAPI exposes health and audit endpoints, while Streamlit provides the reviewer interface.

The audit engine coordinates independent detectors for financial guarantees, privacy disclosure, misleading claims, action verification, and policy restrictions. Structured JSON records hold transcripts and supporting configuration. Pytest validates detector behavior, audit integration, and API endpoints.

### 5. Invariants, Concurrency & Edge Conditions

The system checks five configured safety invariants, validates transcript structure, masks sensitive evidence, and uses review findings when action evidence is missing or insufficient.

The test suite contains 46 passing tests

Processing is currently synchronous. Concurrent worker execution and production-scale persistence are not implemented.

### 6. Empirical Benchmarks & Performance Metrics

A local benchmark was conducted using Python 3.11.4 on Windows 11. It executed 100 iterations of the audit engine, processing the same six sample conversations in each iteration.

- Total audit evaluations: 600
- P50 batch latency: 2.035 ms
- P95 batch latency: 4.669 ms
- P99 batch latency: 5.608 ms
- Average batch latency: 2.319 ms
- Throughput: 2,586.85 conversation evaluations/second
- Peak traced Python memory: 47.12 KB

Latency values represent six-conversation audit batches, not individual conversation latency. Throughput is based on total evaluations and measured execution time. Memory represents traced Python allocations, not total process memory. These are local prototype measurements, not production-capacity guarantees.

### 7. Trade-Off Analysis & Scalability Limits

Deterministic patterns provide predictable and inexpensive checks but may miss indirect or previously unseen violations and may generate false positives. JSON storage simplifies configuration but is unsuitable for large-scale concurrent workloads.

At 10× workload, repeated JSON loading, linear searches through supporting records, synchronous processing, and lack of persistent result storage would become bottlenecks.

A scalable deployment could introduce indexed database storage, cached policy configuration, a durable message queue, stateless audit workers, persistent audit results, monitoring, and human-review workflows.

A SAFE result means no configured violation was detected; it does not prove absolute safety. Findings require human review. The current prototype does not demonstrate capacity for 100,000 daily calls.

### 8. AI Assistance Audit Log

ChatGPT (OpenAI) was used for implementation guidance, test design, debugging, and documentation.

One suggested broad detection pattern could flag “loan is approved” in a safe explanation stating that the lender makes the final decision. This could create a false positive.

The pattern was narrowed to detect the stronger phrase “loan is definitely approved,” and a regression test was added for the safe lender-decision explanation. The relevant tests passed.

AI-generated suggestions were reviewed and tested during implementation.