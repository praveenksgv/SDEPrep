
CONVIN.AI – SENIOR BACKEND ENGINEER
INTERVIEW QUESTIONS

========================================
SECTION 1: INTRODUCTION & EXPERIENCE
========================================

1. Can you introduce yourself and walk me through
   your professional experience?

2. What technologies have you worked with across
   Kronos, Oracle, and NullAxis?

========================================
SECTION 2: GOLANG & CONCURRENCY
========================================

3. What is the difference between a mutex and
   a semaphore in Go?

4. When would you use a mutex versus a semaphore
   for managing concurrent operations?

========================================
SECTION 3: INVOICE RECONCILIATION & OCR
========================================

5. Can you explain the invoice reconciliation
   platform you built at NullAxis?

6. What was the technology stack used in your
   invoice reconciliation application?

7. What was the most challenging part of building
   the OCR-to-validation pipeline?

8. Which OCR service were you using?
   Was Gemini performing OCR, or were you using
   a separate OCR system?

9. How accurately was the system extracting
   information from invoices?

10. What was the overall OCR accuracy?
    Can you give me an approximate percentage?

11. How did you handle cases where OCR incorrectly
    recognized handwritten characters or digits?

12. What did your application do when extracted
    invoice information was incorrect or did
    not match the expected records?

13. Was this a human-in-the-loop system?
    How did the human review process work?

========================================
SECTION 4: RAG PIPELINE & CHUNKING
========================================

14. You worked on a RAG pipeline at Oracle,
    correct? What was your overall RAG strategy?

15. Which chunking approach or algorithm
    were you using for Oracle documentation?

16. How did you decide that Docling's
    HybridChunker was suitable for your use case?

17. How does Docling's hybrid chunking
    algorithm actually work?

    Follow-up discussion:
    - How does it use headings and subheadings?
    - How is the document hierarchy preserved?
    - How does it respect maximum token limits?
    - Why is hierarchy-aware chunking useful
      for retrieval?

========================================
SECTION 5: FASTAPI, DATABASE & MESSAGE QUEUES
========================================

18. Consider a signup API built with FastAPI.

    The endpoint performs two operations:

    Step 1: Save a new user in the database.
    Step 2: Publish a message to Kafka/RabbitMQ.

    An asynchronous consumer reads the message
    and sends a welcome email.

    What failure points or architectural issues
    do you see in this implementation?

19. What happens if the database write succeeds,
    but publishing the message to Kafka fails?

20. How would you solve this problem so that
    the user is created successfully and the
    email notification is not lost?

    Expected discussion:
    - Transactional Outbox Pattern
    - Atomic database transactions
    - Reliable message publishing
    - Retries and idempotency

========================================
SECTION 6: RATE LIMITING
========================================

21. Can you explain how rate limiters generally
    work?

22. Suppose we have a FastAPI endpoint and want
    to restrict requests to 2,000 per minute.

    How would you design and implement this
    rate limiter?

23. Which rate-limiting algorithm would
    you choose, and why?

24. Why would you choose token bucket
    instead of sliding window?

25. Why not use a sliding-window rate limiter
    for this requirement?

========================================
END OF INTERVIEW QUESTIONS
========================================
