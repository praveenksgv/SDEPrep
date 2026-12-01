1. Introduce yourself and explain your professional experience.
   How many years of hands-on experience do you have with Python?

2. What is the difference between a list and a tuple in Python?
   Explain the differences in mutability, memory consumption,
   and supported operations.

3. How does memory management work in Python?
   Explain reference counting, garbage collection, and
   Python's internal memory allocation mechanism.

4. What is the difference between multithreading and
   multiprocessing in Python?

5. DSA — Top K Frequent Elements

   Given an integer array nums and an integer k, return
   the k most frequent elements. You may return the
   answer in any order.

   Example:
   Input: nums = [1, 1, 1, 2, 2, 3], k = 2
   Output: [1, 2]

   Explain your approach, the data structures you would use,
   and the time complexity of your solution. Implement the
   solution and validate it against different test cases.

6. Have you worked on any project where you were involved
   in end-to-end development, from requirement gathering
   to delivery?

   Explain the project, your individual responsibilities,
   your involvement in technical decision-making, and the
   team composition. Were there dedicated developers,
   QA engineers, and project managers?

7. Have you encountered any live production issues in
   any of the applications you developed?

   Explain the production issue, how you investigated it,
   identified the root cause, and resolved it.

8. How do you manage testing in your application?

   Do you write test cases yourself? How do you ensure
   sufficient test coverage for critical functionalities
   and prevent regressions before deploying new features
   to production?

9. Do you use AI coding assistants such as Claude,
   Cursor, or Codex in your daily development workflow?

   Suppose you provide instructions to Claude at the
   beginning of a conversation, but after some time,
   it stops following those instructions, provides
   outdated information, or generates irrelevant answers.

   What are the technical reasons behind this behavior?

10. Have you worked with microservices architecture?

    Explain the microservices you have developed and
    why you chose a microservices-based architecture.

11. What are the different ways in which microservices
    communicate with each other?

    Explain how synchronous and asynchronous communication
    work and how you manage data when different
    microservices have independent databases and
    different technology stacks.

12. How do you handle distributed transactions and partial
    failures across multiple microservices?

    Consider three independent microservices:

    - Order Service
    - Inventory Service
    - User Service

    Each service has its own database and technology stack.

    Whenever a user places an order, the system must:

    - Create the order in the Order Service.
    - Update the inventory in the Inventory Service.
    - Update the user-order mapping in the User Service.

    Suppose the order is successfully created, but the
    inventory update or user update fails.

    How would you handle such failures and ensure data
    consistency across all three microservices?
    How would you recover from these failures?

13. System Design — Scaling an Authentication Service

    Suppose you have a dedicated microservice responsible
    for authentication and authorization.

    The application provides access to security-critical
    resources, such as payment services or infrastructure
    services.

    Due to strict security requirements, users are logged
    out after a very short period and must log in frequently.

    This results in a significant increase in authentication
    requests, with peak traffic ranging from 1,000 to
    100,000 requests per second.

    How would you handle this high volume of traffic?
    What architectural decisions, optimizations, and scaling
    strategies would you implement to handle this load
    while maintaining security and performance?

14. Do you have any questions for me?