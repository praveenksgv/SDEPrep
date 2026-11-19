# Project question collection — excluding DSA, HLD and LLD

This collection extracts questions and explicit interview/practice prompts from the local SDEPrep project. Answers and feedback are omitted. Source links point to the original files and line numbers. Wording is preserved where practical; a few long scenarios and topic-only prompts are summarized.

**157 entries.** One entry may contain several follow-up questions. Repetitions across separate interviews are preserved.

**Scope:** Includes resume/project discussions, screening, behavioral questions, Python/Go/Java/C++ fundamentals, API and database questions, cloud operations, AI/ML, SQL exercises, troubleshooting and a practical Python function exercise. Retrospective explanations of your own projects are retained. DSA puzzles/algorithms, HLD/LLD design exercises, class/design-pattern exercises, and their scenario-specific follow-ups are excluded. General concepts such as caching, rate-limiting basics and monolith versus microservices remain.

**Evidence:** “Recorded interviews” means the project notes present them as asked. “Question banks” have no additional confirmation of where they were asked. “Preparation” contains suggested follow-up and rehearsal questions already in the repository.

**Incomplete source material:** VMart has only a round label, not a question. No missing questions or options have been invented.

## Contents

- Recorded interviews — Screening: 5
- Question banks — Resume and backend: 13
- Question banks — Engineering and databases: 9
- Recorded interviews — AlphaSense hiring manager: 28
- Recorded interviews — AlphaSense round 2: 4
- Recorded interviews — Intuitive AI: 8
- Recorded interviews — Convin AI: 20
- Recorded interviews — Wipro round 2: 14
- Recorded interviews — Teradata: 19
- Recorded interviews — Learning Pathways: 3
- Recorded interviews — HiLabs: 2
- Recorded interviews — GreyOrange SQL: 3
- Question banks — AI troubleshooting: 3
- Question banks — Practical Python exercise: 1
- Question banks — NullAxis old questions: 5
- Preparation — Wipro follow-ups: 19
- Preparation — Learning Pathways follow-up: 1

## Recorded interviews — Screening

### 1

Tell me one production incident you have resolved? What was the issue? How did you debug it? What was the solution?

Source: [interview/ScreeningCallQuestions/resume:1](</Users/praveen/Documents/SDEPrep/interview/ScreeningCallQuestions/resume:1>)

### 2

What is your current salary - 30LPA

Source: [interview/ScreeningCallQuestions/salary.md:1](</Users/praveen/Documents/SDEPrep/interview/ScreeningCallQuestions/salary.md:1>)

### 3

Why you are looking for 33% increase, you just 6 month ago only changed the job.

Source: [interview/ScreeningCallQuestions/salary.md:3](</Users/praveen/Documents/SDEPrep/interview/ScreeningCallQuestions/salary.md:3>)

### 4

Why did you leave the company?

Source: [interview/ScreeningCallQuestions/salary.md:12](</Users/praveen/Documents/SDEPrep/interview/ScreeningCallQuestions/salary.md:12>)

### 5

What kinda opportunity are you looking for ?

Source: [interview/ScreeningCallQuestions/salary.md:18](</Users/praveen/Documents/SDEPrep/interview/ScreeningCallQuestions/salary.md:18>)


## Question banks — Resume and backend

### 6

While migrating the redis architecture, how did you make sure that background jobs are running fine?

Source: [interview/InterviewQuestions/resume.md:1](</Users/praveen/Documents/SDEPrep/interview/InterviewQuestions/resume.md:1>)

### 7

How did you implement the react so that the extracted data is always shown in json format? How did react knew that it what kinda of data it will get? Was extracted data always in json format?

Source: [interview/InterviewQuestions/resume.md:3](</Users/praveen/Documents/SDEPrep/interview/InterviewQuestions/resume.md:3>)

### 8

Is fastapi async?? Is it block when serving a service? Specially when making a database call? If for one request it's not stopping, how the process again resume when the database calls ends.

Source: [interview/InterviewQuestions/resume.md:5](</Users/praveen/Documents/SDEPrep/interview/InterviewQuestions/resume.md:5>)

### 9

Why to use sqlalchamy in your Nullaxis Project? How does it create a connection with mysql/postgres etc?

Source: [interview/InterviewQuestions/resume.md:22](</Users/praveen/Documents/SDEPrep/interview/InterviewQuestions/resume.md:22>)

### 10

What is alembic migrations? Why to use it?

Source: [interview/InterviewQuestions/resume.md:24](</Users/praveen/Documents/SDEPrep/interview/InterviewQuestions/resume.md:24>)

### 11

What is pydantic and why to use it?

Source: [interview/InterviewQuestions/resume.md:26](</Users/praveen/Documents/SDEPrep/interview/InterviewQuestions/resume.md:26>)

### 12

what is fastapi builtin api documentation?

Source: [interview/InterviewQuestions/resume.md:28](</Users/praveen/Documents/SDEPrep/interview/InterviewQuestions/resume.md:28>)

### 13

What is a counter cache in redis? what is a lua script? If I have to give coupans to 1000 people and I kept this number in redis, and 1M requests hit the redis together(at the same time), how will we handle it?

Source: [interview/InterviewQuestions/resume.md:30](</Users/praveen/Documents/SDEPrep/interview/InterviewQuestions/resume.md:30>)

### 14

GET vs POST vs PUT vs PATCH vs DELETE request type.

Source: [interview/InterviewQuestions/resume.md:32](</Users/praveen/Documents/SDEPrep/interview/InterviewQuestions/resume.md:32>)

### 15

What are the decorators in python?

Source: [interview/InterviewQuestions/resume.md:36](</Users/praveen/Documents/SDEPrep/interview/InterviewQuestions/resume.md:36>)

### 16

What is a shallow copy and deep copy in python?

Source: [interview/InterviewQuestions/resume.md:38](</Users/praveen/Documents/SDEPrep/interview/InterviewQuestions/resume.md:38>)

### 17

What is the maximum size of file that can be uploaded to amazon s3?

Source: [interview/InterviewQuestions/resume.md:40](</Users/praveen/Documents/SDEPrep/interview/InterviewQuestions/resume.md:40>)

### 18

What is the maximum time an aws lambda function can run for?

Source: [interview/InterviewQuestions/resume.md:42](</Users/praveen/Documents/SDEPrep/interview/InterviewQuestions/resume.md:42>)


## Question banks — Engineering and databases

### 19

What are the n+1 query problem in database? When does it occur and how do we solve this?

Source: [interview/InterviewQuestions/database.md:1](</Users/praveen/Documents/SDEPrep/interview/InterviewQuestions/database.md:1>)

### 20

There is a long running process in the backend. How will you show the progress of it in UI? Can we use web sockets for it?

Source: [interview/InterviewQuestions/EngineeringConcepts.md:1](</Users/praveen/Documents/SDEPrep/interview/InterviewQuestions/EngineeringConcepts.md:1>)

### 21

There is an API endpoint which is experiencing too much latency while fetching the data? How will you approach on figuring out the issue and how will you resolve it?

Source: [interview/InterviewQuestions/EngineeringConcepts.md:3](</Users/praveen/Documents/SDEPrep/interview/InterviewQuestions/EngineeringConcepts.md:3>)

### 22

How does a progress bar is shown in the UI?? How is the backend is handled??

Source: [prep/fundamentals/interview_questions.md:1](</Users/praveen/Documents/SDEPrep/prep/fundamentals/interview_questions.md:1>)

### 23

What is Hot keys in cache? How to handle it?

Source: [prep/fundamentals/interview_questions.md:2](</Users/praveen/Documents/SDEPrep/prep/fundamentals/interview_questions.md:2>)

### 24

What is cache stampede(Thundering Herd) and how to handle it?

Source: [prep/fundamentals/interview_questions.md:3](</Users/praveen/Documents/SDEPrep/prep/fundamentals/interview_questions.md:3>)

### 25

What is cache consistency problem?

Source: [prep/fundamentals/interview_questions.md:4](</Users/praveen/Documents/SDEPrep/prep/fundamentals/interview_questions.md:4>)

### 26

What is prefetching?

Source: [prep/fundamentals/interview_questions.md:5](</Users/praveen/Documents/SDEPrep/prep/fundamentals/interview_questions.md:5>)

### 27

If there are 50M raws in a table and I have to add a new column which can be backfilled, how am I gonna do it in the production?? Let's say that column is `NOT NULL`

Source: [prep/fundamentals/interview_questions/database.md:1](</Users/praveen/Documents/SDEPrep/prep/fundamentals/interview_questions/database.md:1>)


## Recorded interviews — AlphaSense hiring manager

### 28

Can you introduce yourself and walk me through your professional experience, particularly the projects you've worked on?

Source: [prep/resume/interviews/alphasense_hiring_manager_round.md:1](</Users/praveen/Documents/SDEPrep/prep/resume/interviews/alphasense_hiring_manager_round.md:1>)

### 29

Can you explain the AI-powered invoice reconciliation platform you recently built? Is it related to employee reimbursements, or what business problem does it solve?

Source: [prep/resume/interviews/alphasense_hiring_manager_round.md:3](</Users/praveen/Documents/SDEPrep/prep/resume/interviews/alphasense_hiring_manager_round.md:3>)

### 30

How does the invoice reconciliation process work? What documents are involved, and what validations does the system perform?

Source: [prep/resume/interviews/alphasense_hiring_manager_round.md:5](</Users/praveen/Documents/SDEPrep/prep/resume/interviews/alphasense_hiring_manager_round.md:5>)

### 31

Among the projects you've worked on recently at Oracle and your current organization, which one was the most challenging, and why?

Source: [prep/resume/interviews/alphasense_hiring_manager_round.md:7](</Users/praveen/Documents/SDEPrep/prep/resume/interviews/alphasense_hiring_manager_round.md:7>)

### 32

Which OCR technology or model did you use for the invoice reconciliation platform?

Source: [prep/resume/interviews/alphasense_hiring_manager_round.md:9](</Users/praveen/Documents/SDEPrep/prep/resume/interviews/alphasense_hiring_manager_round.md:9>)

### 33

Which LLM did you use, and who was responsible for its API costs?

Source: [prep/resume/interviews/alphasense_hiring_manager_round.md:11](</Users/praveen/Documents/SDEPrep/prep/resume/interviews/alphasense_hiring_manager_round.md:11>)

### 34

Were you using Air India's API keys and infrastructure, or did you create and manage your own API access?

Source: [prep/resume/interviews/alphasense_hiring_manager_round.md:13](</Users/praveen/Documents/SDEPrep/prep/resume/interviews/alphasense_hiring_manager_round.md:13>)

### 35

Did you use LangChain or any other framework to build the LLM workflow?

Source: [prep/resume/interviews/alphasense_hiring_manager_round.md:15](</Users/praveen/Documents/SDEPrep/prep/resume/interviews/alphasense_hiring_manager_round.md:15>)

### 36

Why did you choose a predefined backend workflow instead of an agentic AI workflow?

Source: [prep/resume/interviews/alphasense_hiring_manager_round.md:17](</Users/praveen/Documents/SDEPrep/prep/resume/interviews/alphasense_hiring_manager_round.md:17>)

### 37

Since Gemini is multimodal and can directly process PDFs and images, why did you need a separate OCR service?

Source: [prep/resume/interviews/alphasense_hiring_manager_round.md:19](</Users/praveen/Documents/SDEPrep/prep/resume/interviews/alphasense_hiring_manager_round.md:19>)

### 38

Did you perform a formal evaluation comparing Azure OCR with Gemini's direct document-processing capabilities, or was the decision based on manual internal testing?

Source: [prep/resume/interviews/alphasense_hiring_manager_round.md:21](</Users/praveen/Documents/SDEPrep/prep/resume/interviews/alphasense_hiring_manager_round.md:21>)

### 39

How would you decide which AI model or document-processing pipeline to use? What steps and evaluation criteria would you consider?

Source: [prep/resume/interviews/alphasense_hiring_manager_round.md:23](</Users/praveen/Documents/SDEPrep/prep/resume/interviews/alphasense_hiring_manager_round.md:23>)

### 40

Have you encountered situations in your previous projects where you needed to justify a technical decision with measurable evidence? Can you share an example?

Source: [prep/resume/interviews/alphasense_hiring_manager_round.md:25](</Users/praveen/Documents/SDEPrep/prep/resume/interviews/alphasense_hiring_manager_round.md:25>)

### 41

If you are frequently changing prompts, models, or extraction logic in an AI pipeline, how would you track whether each change improves or degrades the results instead of relying on manual testing?

Source: [prep/resume/interviews/alphasense_hiring_manager_round.md:27](</Users/praveen/Documents/SDEPrep/prep/resume/interviews/alphasense_hiring_manager_round.md:27>)

### 42

How would you compare two different LLMs, Model X and Model Y, for the same document-extraction use case?

Source: [prep/resume/interviews/alphasense_hiring_manager_round.md:29](</Users/praveen/Documents/SDEPrep/prep/resume/interviews/alphasense_hiring_manager_round.md:29>)

### 43

How important was high availability for your invoice reconciliation platform, considering that initially only two clients were using it?

Source: [prep/resume/interviews/alphasense_hiring_manager_round.md:33](</Users/praveen/Documents/SDEPrep/prep/resume/interviews/alphasense_hiring_manager_round.md:33>)

### 44

You mentioned working on a high-volume matching system that processed approximately one million match scores per week. Was that project at Oracle or Chronus?

Source: [prep/resume/interviews/alphasense_hiring_manager_round.md:35](</Users/praveen/Documents/SDEPrep/prep/resume/interviews/alphasense_hiring_manager_round.md:35>)

### 45

What scalability solutions have you actually implemented in your previous applications?

Source: [prep/resume/interviews/alphasense_hiring_manager_round.md:41](</Users/praveen/Documents/SDEPrep/prep/resume/interviews/alphasense_hiring_manager_round.md:41>)

### 46

Can you explain how you handled horizontal scaling and parallel processing in your Go-based matching microservice using AWS Lambda?

Source: [prep/resume/interviews/alphasense_hiring_manager_round.md:43](</Users/praveen/Documents/SDEPrep/prep/resume/interviews/alphasense_hiring_manager_round.md:43>)

### 47

You mentioned a RAG application for QA workflows that reduced manual effort by approximately 70%. What exactly was that application, and why did you use RAG?

Source: [prep/resume/interviews/alphasense_hiring_manager_round.md:45](</Users/praveen/Documents/SDEPrep/prep/resume/interviews/alphasense_hiring_manager_round.md:45>)

### 48

Can you describe a situation where you had a technical disagreement with stakeholders such as a product manager, senior engineer, or QA team? How did you arrive at a solution?

Source: [prep/resume/interviews/alphasense_hiring_manager_round.md:47](</Users/praveen/Documents/SDEPrep/prep/resume/interviews/alphasense_hiring_manager_round.md:47>)

### 49

During the Redis upgrade, why did you recommend connection pooling instead of using a single Redis connection? How did you convince your manager that the change was beneficial?

Source: [prep/resume/interviews/alphasense_hiring_manager_round.md:49](</Users/praveen/Documents/SDEPrep/prep/resume/interviews/alphasense_hiring_manager_round.md:49>)

### 50

With AI coding tools becoming common, how do you ensure the quality of code written by other developers?

Source: [prep/resume/interviews/alphasense_hiring_manager_round.md:51](</Users/praveen/Documents/SDEPrep/prep/resume/interviews/alphasense_hiring_manager_round.md:51>)

### 51

As a senior engineer, how do you approach pull request reviews and maintain code quality when AI-generated code is involved?

Source: [prep/resume/interviews/alphasense_hiring_manager_round.md:53](</Users/praveen/Documents/SDEPrep/prep/resume/interviews/alphasense_hiring_manager_round.md:53>)

### 52

If developers are creating around 50 PRs per week using AI tools, how would you realistically manage code reviews without manually reviewing every line?

Source: [prep/resume/interviews/alphasense_hiring_manager_round.md:55](</Users/praveen/Documents/SDEPrep/prep/resume/interviews/alphasense_hiring_manager_round.md:55>)

### 53

Have you worked with traditional NLP libraries or low-level natural language processing techniques, beyond using LLMs?

Source: [prep/resume/interviews/alphasense_hiring_manager_round.md:57](</Users/praveen/Documents/SDEPrep/prep/resume/interviews/alphasense_hiring_manager_round.md:57>)

### 54

Can you describe a recent situation where a technical decision you made failed, or where you missed a deadline? How did you recover, and what did you learn?

Source: [prep/resume/interviews/alphasense_hiring_manager_round.md:59](</Users/praveen/Documents/SDEPrep/prep/resume/interviews/alphasense_hiring_manager_round.md:59>)

### 55

What did you do to prevent prompt injection in your LLM applications?

Source: [prep/resume/interviews/alphasense_hiring_manager_round.md:60](</Users/praveen/Documents/SDEPrep/prep/resume/interviews/alphasense_hiring_manager_round.md:60>)


## Recorded interviews — AlphaSense round 2

### 56

Why did you choose to use an LLM for invoice data extraction? Couldn't you have implemented the extraction using traditional programming approaches instead? Given that LLM calls are expensive, how do you justify their use?

Source: [prep/resume/interviews/alphasense_round2.md:1](</Users/praveen/Documents/SDEPrep/prep/resume/interviews/alphasense_round2.md:1>)

### 57

How did you ensure that information was extracted accurately from invoices having different formats, layouts, and structures? How did your extraction pipeline handle these variations?

Source: [prep/resume/interviews/alphasense_round2.md:3](</Users/praveen/Documents/SDEPrep/prep/resume/interviews/alphasense_round2.md:3>)

### 58

You mentioned providing instructions or patterns to the LLM, such as how a Purchase Order (PO) number might appear in a document. If you already knew these patterns, why couldn't you hardcode them using rules or regular expressions? Why was an LLM still necessary?

Source: [prep/resume/interviews/alphasense_round2.md:5](</Users/praveen/Documents/SDEPrep/prep/resume/interviews/alphasense_round2.md:5>)

### 59

When using OCR (Optical Character Recognition), were you extracting only specific fields from the invoice, such as invoice number, PO number, amount, and date, or were you extracting the entire document content first and then identifying the required fields?

Source: [prep/resume/interviews/alphasense_round2.md:7](</Users/praveen/Documents/SDEPrep/prep/resume/interviews/alphasense_round2.md:7>)


## Recorded interviews — Intuitive AI

### 60

Explain the end-to-end architecture of a RAG pipeline you created.

Source: [prep/resume/interviews/intuitiveai_resume_based_technical.md:5](</Users/praveen/Documents/SDEPrep/prep/resume/interviews/intuitiveai_resume_based_technical.md:5>)

### 61

Which model did you use for embeddings?

Source: [prep/resume/interviews/intuitiveai_resume_based_technical.md:6](</Users/praveen/Documents/SDEPrep/prep/resume/interviews/intuitiveai_resume_based_technical.md:6>)

### 62

Did you use reranking? in the RAG pipeline you created.

Source: [prep/resume/interviews/intuitiveai_resume_based_technical.md:7](</Users/praveen/Documents/SDEPrep/prep/resume/interviews/intuitiveai_resume_based_technical.md:7>)

### 63

What was the OCR service name you created? How to access it from the application? How can I create an OCR service in the Azure?

Source: [prep/resume/interviews/intuitiveai_resume_based_technical.md:8](</Users/praveen/Documents/SDEPrep/prep/resume/interviews/intuitiveai_resume_based_technical.md:8>)

### 64

Why not user better llm models than OCR?

Source: [prep/resume/interviews/intuitiveai_resume_based_technical.md:9](</Users/praveen/Documents/SDEPrep/prep/resume/interviews/intuitiveai_resume_based_technical.md:9>)

### 65

How do you evaluate a RAG pipeline?

Source: [prep/resume/interviews/intuitiveai_resume_based_technical.md:10](</Users/praveen/Documents/SDEPrep/prep/resume/interviews/intuitiveai_resume_based_technical.md:10>)

### 66

How does the semantic search works?

Source: [prep/resume/interviews/intuitiveai_resume_based_technical.md:11](</Users/praveen/Documents/SDEPrep/prep/resume/interviews/intuitiveai_resume_based_technical.md:11>)

### 67

How did you handle prompt injection in nullaxis product?

Source: [prep/resume/interviews/intuitiveai_resume_based_technical.md:12](</Users/praveen/Documents/SDEPrep/prep/resume/interviews/intuitiveai_resume_based_technical.md:12>)


## Recorded interviews — Convin AI

### 68

Can you introduce yourself and walk me through
   your professional experience?

Source: [prep/resume/interviews/convin-ai_hiring_manager_round.md:9](</Users/praveen/Documents/SDEPrep/prep/resume/interviews/convin-ai_hiring_manager_round.md:9>)

### 69

What technologies have you worked with across
   Kronos, Oracle, and NullAxis?

Source: [prep/resume/interviews/convin-ai_hiring_manager_round.md:12](</Users/praveen/Documents/SDEPrep/prep/resume/interviews/convin-ai_hiring_manager_round.md:12>)

### 70

What is the difference between a mutex and
   a semaphore in Go?

Source: [prep/resume/interviews/convin-ai_hiring_manager_round.md:19](</Users/praveen/Documents/SDEPrep/prep/resume/interviews/convin-ai_hiring_manager_round.md:19>)

### 71

When would you use a mutex versus a semaphore
   for managing concurrent operations?

Source: [prep/resume/interviews/convin-ai_hiring_manager_round.md:22](</Users/praveen/Documents/SDEPrep/prep/resume/interviews/convin-ai_hiring_manager_round.md:22>)

### 72

Can you explain the invoice reconciliation
   platform you built at NullAxis?

Source: [prep/resume/interviews/convin-ai_hiring_manager_round.md:29](</Users/praveen/Documents/SDEPrep/prep/resume/interviews/convin-ai_hiring_manager_round.md:29>)

### 73

What was the technology stack used in your
   invoice reconciliation application?

Source: [prep/resume/interviews/convin-ai_hiring_manager_round.md:32](</Users/praveen/Documents/SDEPrep/prep/resume/interviews/convin-ai_hiring_manager_round.md:32>)

### 74

What was the most challenging part of building
   the OCR-to-validation pipeline?

Source: [prep/resume/interviews/convin-ai_hiring_manager_round.md:35](</Users/praveen/Documents/SDEPrep/prep/resume/interviews/convin-ai_hiring_manager_round.md:35>)

### 75

Which OCR service were you using?
   Was Gemini performing OCR, or were you using
   a separate OCR system?

Source: [prep/resume/interviews/convin-ai_hiring_manager_round.md:38](</Users/praveen/Documents/SDEPrep/prep/resume/interviews/convin-ai_hiring_manager_round.md:38>)

### 76

How accurately was the system extracting
   information from invoices?

Source: [prep/resume/interviews/convin-ai_hiring_manager_round.md:42](</Users/praveen/Documents/SDEPrep/prep/resume/interviews/convin-ai_hiring_manager_round.md:42>)

### 77

What was the overall OCR accuracy?
    Can you give me an approximate percentage?

Source: [prep/resume/interviews/convin-ai_hiring_manager_round.md:45](</Users/praveen/Documents/SDEPrep/prep/resume/interviews/convin-ai_hiring_manager_round.md:45>)

### 78

How did you handle cases where OCR incorrectly
    recognized handwritten characters or digits?

Source: [prep/resume/interviews/convin-ai_hiring_manager_round.md:48](</Users/praveen/Documents/SDEPrep/prep/resume/interviews/convin-ai_hiring_manager_round.md:48>)

### 79

What did your application do when extracted
    invoice information was incorrect or did
    not match the expected records?

Source: [prep/resume/interviews/convin-ai_hiring_manager_round.md:51](</Users/praveen/Documents/SDEPrep/prep/resume/interviews/convin-ai_hiring_manager_round.md:51>)

### 80

Was this a human-in-the-loop system?
    How did the human review process work?

Source: [prep/resume/interviews/convin-ai_hiring_manager_round.md:55](</Users/praveen/Documents/SDEPrep/prep/resume/interviews/convin-ai_hiring_manager_round.md:55>)

### 81

You worked on a RAG pipeline at Oracle,
    correct? What was your overall RAG strategy?

Source: [prep/resume/interviews/convin-ai_hiring_manager_round.md:62](</Users/praveen/Documents/SDEPrep/prep/resume/interviews/convin-ai_hiring_manager_round.md:62>)

### 82

Which chunking approach or algorithm
    were you using for Oracle documentation?

Source: [prep/resume/interviews/convin-ai_hiring_manager_round.md:65](</Users/praveen/Documents/SDEPrep/prep/resume/interviews/convin-ai_hiring_manager_round.md:65>)

### 83

How did you decide that Docling's
    HybridChunker was suitable for your use case?

Source: [prep/resume/interviews/convin-ai_hiring_manager_round.md:68](</Users/praveen/Documents/SDEPrep/prep/resume/interviews/convin-ai_hiring_manager_round.md:68>)

### 84

How does Docling's hybrid chunking
    algorithm actually work?

    Follow-up discussion:
    - How does it use headings and subheadings?
    - How is the document hierarchy preserved?
    - How does it respect maximum token limits?
    - Why is hierarchy-aware chunking useful
      for retrieval?

Source: [prep/resume/interviews/convin-ai_hiring_manager_round.md:71](</Users/praveen/Documents/SDEPrep/prep/resume/interviews/convin-ai_hiring_manager_round.md:71>)

### 85

Consider a signup API built with FastAPI.

    The endpoint performs two operations:

    Step 1: Save a new user in the database.
    Step 2: Publish a message to Kafka/RabbitMQ.

    An asynchronous consumer reads the message
    and sends a welcome email.

    What failure points or architectural issues
    do you see in this implementation?

Source: [prep/resume/interviews/convin-ai_hiring_manager_round.md:85](</Users/praveen/Documents/SDEPrep/prep/resume/interviews/convin-ai_hiring_manager_round.md:85>)

### 86

What happens if the database write succeeds,
    but publishing the message to Kafka fails?

Source: [prep/resume/interviews/convin-ai_hiring_manager_round.md:98](</Users/praveen/Documents/SDEPrep/prep/resume/interviews/convin-ai_hiring_manager_round.md:98>)

### 87

Can you explain how rate limiters generally
    work?

Source: [prep/resume/interviews/convin-ai_hiring_manager_round.md:115](</Users/praveen/Documents/SDEPrep/prep/resume/interviews/convin-ai_hiring_manager_round.md:115>)


## Recorded interviews — Wipro round 2

### 88

“Can you give a quick introduction about yourself?”

Source: [interviews/companies/wipro.md:36](</Users/praveen/Documents/SDEPrep/interviews/companies/wipro.md:36>)

### 89

“Which OCR tool did you use?”

Source: [interviews/companies/wipro.md:66](</Users/praveen/Documents/SDEPrep/interviews/companies/wipro.md:66>)

### 90

“What challenges did you face developing reconciliation?”

Source: [interviews/companies/wipro.md:94](</Users/praveen/Documents/SDEPrep/interviews/companies/wipro.md:94>)

### 91

“Can you explain the architecture?”

Source: [interviews/companies/wipro.md:120](</Users/praveen/Documents/SDEPrep/interviews/companies/wipro.md:120>)

### 92

“The LLM returned the requested data. How do you validate it?”

Source: [interviews/companies/wipro.md:155](</Users/praveen/Documents/SDEPrep/interviews/companies/wipro.md:155>)

### 93

“When does validation happen?”

Source: [interviews/companies/wipro.md:187](</Users/praveen/Documents/SDEPrep/interviews/companies/wipro.md:187>)

### 94

“Where was the worker hosted?”

Source: [interviews/companies/wipro.md:207](</Users/praveen/Documents/SDEPrep/interviews/companies/wipro.md:207>)

### 95

“Do you know AWS, or have you worked only with Azure?”

Source: [interviews/companies/wipro.md:227](</Users/praveen/Documents/SDEPrep/interviews/companies/wipro.md:227>)

### 96

“Which AWS services have you used?”

Source: [interviews/companies/wipro.md:245](</Users/praveen/Documents/SDEPrep/interviews/companies/wipro.md:245>)

### 97

“What about Azure? Which services have you used?”

Source: [interviews/companies/wipro.md:265](</Users/praveen/Documents/SDEPrep/interviews/companies/wipro.md:265>)

### 98

“Tell me about Infrastructure as Code.”

Source: [interviews/companies/wipro.md:287](</Users/praveen/Documents/SDEPrep/interviews/companies/wipro.md:287>)

### 99

“What is the difference between unit and integration testing?”

Source: [interviews/companies/wipro.md:370](</Users/praveen/Documents/SDEPrep/interviews/companies/wipro.md:370>)

### 100

“What is the difference between short polling and long polling?”

Source: [interviews/companies/wipro.md:395](</Users/praveen/Documents/SDEPrep/interviews/companies/wipro.md:395>)

### 101

“Anything else?” / “Do you have any questions?”

Source: [interviews/companies/wipro.md:420](</Users/praveen/Documents/SDEPrep/interviews/companies/wipro.md:420>)


## Recorded interviews — Teradata

### 102

Can you introduce yourself?

Source: [interviews/companies/Teradata.md:6](</Users/praveen/Documents/SDEPrep/interviews/companies/Teradata.md:6>)

### 103

Tell me what you have there — what is the pipeline, what you are doing, how do you spread/scale it?

Source: [interviews/companies/Teradata.md:7](</Users/praveen/Documents/SDEPrep/interviews/companies/Teradata.md:7>)

### 104

Can you elaborate on how exactly you're doing the comparison (invoice vs PO vs GRN)?

Source: [interviews/companies/Teradata.md:8](</Users/praveen/Documents/SDEPrep/interviews/companies/Teradata.md:8>)

### 105

What kind of prompting and other techniques are you using?

Source: [interviews/companies/Teradata.md:9](</Users/praveen/Documents/SDEPrep/interviews/companies/Teradata.md:9>)

### 106

What challenges did you face in this invoice extraction?

Source: [interviews/companies/Teradata.md:10](</Users/praveen/Documents/SDEPrep/interviews/companies/Teradata.md:10>)

### 107

How do you improve the extraction accuracy?

Source: [interviews/companies/Teradata.md:11](</Users/praveen/Documents/SDEPrep/interviews/companies/Teradata.md:11>)

### 108

Did you use any kind of retrievable context (RAG) in that?

Source: [interviews/companies/Teradata.md:12](</Users/praveen/Documents/SDEPrep/interviews/companies/Teradata.md:12>)

### 109

Can you explain what a knowledge-based system is?

Source: [interviews/companies/Teradata.md:15](</Users/praveen/Documents/SDEPrep/interviews/companies/Teradata.md:15>)

### 110

How does semantic search work?

Source: [interviews/companies/Teradata.md:16](</Users/praveen/Documents/SDEPrep/interviews/companies/Teradata.md:16>)

### 111

What is a Top-k retrieval

Source: [interviews/companies/Teradata.md:17](</Users/praveen/Documents/SDEPrep/interviews/companies/Teradata.md:17>)

### 112

Explain the HTTP requests — what are PUT vs PATCH?

Source: [interviews/companies/Teradata.md:20](</Users/praveen/Documents/SDEPrep/interviews/companies/Teradata.md:20>)

### 113

Explain the HTTP status codes.

Source: [interviews/companies/Teradata.md:21](</Users/praveen/Documents/SDEPrep/interviews/companies/Teradata.md:21>)

### 114

What types of authentication have you worked with?

Source: [interviews/companies/Teradata.md:22](</Users/praveen/Documents/SDEPrep/interviews/companies/Teradata.md:22>)

### 115

What about authorization? Like what kinda of user has which access? How did you do it?

Source: [interviews/companies/Teradata.md:23](</Users/praveen/Documents/SDEPrep/interviews/companies/Teradata.md:23>)

### 116

(Follow-up) Role-based access — normal user vs org admin vs super admin.

Source: [interviews/companies/Teradata.md:24](</Users/praveen/Documents/SDEPrep/interviews/companies/Teradata.md:24>)

### 117

If you get poor results from the LLM, what things do you check? (hallucination, grounding, thresholds)

Source: [interviews/companies/Teradata.md:27](</Users/praveen/Documents/SDEPrep/interviews/companies/Teradata.md:27>)

### 118

Have you deployed any resources or automated anything in cloud infrastructure (VMs, setting up a cluster)?

Source: [interviews/companies/Teradata.md:62](</Users/praveen/Documents/SDEPrep/interviews/companies/Teradata.md:62>)

### 119

How does kubernates verify if the pods are running healthy or not?

Source: [interviews/companies/Teradata.md:63](</Users/praveen/Documents/SDEPrep/interviews/companies/Teradata.md:63>)

### 120

Have you worked with CloudFormation templates / ARM templates?

Source: [interviews/companies/Teradata.md:64](</Users/praveen/Documents/SDEPrep/interviews/companies/Teradata.md:64>)


## Recorded interviews — Learning Pathways

### 121

Tell me about your background and what you do.

Source: [interviews/companies/learning_pathways.md:10](</Users/praveen/Documents/SDEPrep/interviews/companies/learning_pathways.md:10>)

### 122

What do you consider when choosing an LLM provider?

Source: [interviews/companies/learning_pathways.md:53](</Users/praveen/Documents/SDEPrep/interviews/companies/learning_pathways.md:53>)

### 123

How can an event system help evaluate LLM providers? What other evaluation methods could you use?

Source: [interviews/companies/learning_pathways.md:54](</Users/praveen/Documents/SDEPrep/interviews/companies/learning_pathways.md:54>)


## Recorded interviews — HiLabs

### 124

What are the differences, advantages and disadvantages of a monolith versus microservices?

Source: [interviews/companies/hilabs.md:21](</Users/praveen/Documents/SDEPrep/interviews/companies/hilabs.md:21>)

### 125

When would you decide that a monolith is no longer working and move to microservices?

Source: [interviews/companies/hilabs.md:22](</Users/praveen/Documents/SDEPrep/interviews/companies/hilabs.md:22>)


## Recorded interviews — GreyOrange SQL

### 126

Write an SQL query to find the second-highest salary. Given: Employees(emp_id, name, department, salary).

Source: [interviews/companies/greyorange.md:40](</Users/praveen/Documents/SDEPrep/interviews/companies/greyorange.md:40>)

### 127

Write an SQL query to find the third-highest salary. Given: Employees(emp_id, name, department, salary).

Source: [interviews/companies/greyorange.md:40](</Users/praveen/Documents/SDEPrep/interviews/companies/greyorange.md:40>)

### 128

Write an SQL query to find the top three salaries. Given: Employees(emp_id, name, department, salary).

Source: [interviews/companies/greyorange.md:40](</Users/praveen/Documents/SDEPrep/interviews/companies/greyorange.md:40>)


## Question banks — AI troubleshooting

### 129

What is wrong with Atlas’s answer to the NimbusCart query slowdown? Discuss whether TICKET-1842 applies, ignored evidence, assumptions, confidence and recommended next steps. (The full incident and evidence are in the source.)

Source: [interview/InterviewQuestions/ai.md:150](</Users/praveen/Documents/SDEPrep/interview/InterviewQuestions/ai.md:150>)

### 130

What should Atlas have answered instead? Include a likely diagnosis, supporting evidence, debugging steps, confidence and uncertainty. How would the response differ for a support engineer, SRE or end customer?

Source: [interview/InterviewQuestions/ai.md:166](</Users/praveen/Documents/SDEPrep/interview/InterviewQuestions/ai.md:166>)

### 131

What likely went wrong in Atlas to cause the bad answer? Consider retrieval, ranking, source freshness and authority, metrics/logs, customer scoping, time windows, citations, confidence and permissions.

Source: [interview/InterviewQuestions/ai.md:178](</Users/praveen/Documents/SDEPrep/interview/InterviewQuestions/ai.md:178>)


## Question banks — Practical Python exercise

### 132

Implement the missing parts of submit_payment for an external finance ledger. Validate payment, reuse one idempotency key across attempts, retry only transient failures with bounded exponential backoff, return POSTED on success, FAILED on permanent failures or exhausted retries, and UNKNOWN on ambiguous results. Use the injected client and sleep function; do not make real network calls. Explain persistence, later reconciliation of UNKNOWN, deterministic tests, and concurrent submissions relying on ledger-side atomic idempotency. The source contains the starter code and full scenarios.

Source: [interview/InterviewQuestions/python.md:4](</Users/praveen/Documents/SDEPrep/interview/InterviewQuestions/python.md:4>)


## Question banks — NullAxis old questions

### 133

What happens if someone injects some prompt as part of invoice which we are extracting? How to avoid it.

Source: [prep/resume/interviews/nullaxis_related_old_questions.md:1](</Users/praveen/Documents/SDEPrep/prep/resume/interviews/nullaxis_related_old_questions.md:1>)

### 134

What if some invoice is too big, such that it breaks the context window of the llm?

Source: [prep/resume/interviews/nullaxis_related_old_questions.md:3](</Users/praveen/Documents/SDEPrep/prep/resume/interviews/nullaxis_related_old_questions.md:3>)

### 135

Which library are we using for gemini access?

Source: [prep/resume/interviews/nullaxis_related_old_questions.md:5](</Users/praveen/Documents/SDEPrep/prep/resume/interviews/nullaxis_related_old_questions.md:5>)

### 136

How is the OCR is helping?

Source: [prep/resume/interviews/nullaxis_related_old_questions.md:7](</Users/praveen/Documents/SDEPrep/prep/resume/interviews/nullaxis_related_old_questions.md:7>)

### 137

The input files for reconciliation aren't suppose to go through http request. What are the other ways to directly send it to file storage?

Source: [prep/resume/interviews/nullaxis_related_old_questions.md:9](</Users/praveen/Documents/SDEPrep/prep/resume/interviews/nullaxis_related_old_questions.md:9>)

## Preparation — Wipro follow-ups

### 138

Where were uploaded files stored?

Source: [interviews/companies/wipro.md:135](</Users/praveen/Documents/SDEPrep/interviews/companies/wipro.md:135>)

### 139

How did the API create a task?

Source: [interviews/companies/wipro.md:136](</Users/praveen/Documents/SDEPrep/interviews/companies/wipro.md:136>)

### 140

How did the worker discover or receive that task?

Source: [interviews/companies/wipro.md:137](</Users/praveen/Documents/SDEPrep/interviews/companies/wipro.md:137>)

### 141

Where were task status and results stored?

Source: [interviews/companies/wipro.md:138](</Users/praveen/Documents/SDEPrep/interviews/companies/wipro.md:138>)

### 142

How did the frontend learn that processing had finished?

Source: [interviews/companies/wipro.md:139](</Users/praveen/Documents/SDEPrep/interviews/companies/wipro.md:139>)

### 143

What happened if processing failed?

Source: [interviews/companies/wipro.md:140](</Users/praveen/Documents/SDEPrep/interviews/companies/wipro.md:140>)

### 144

Was the worker continuously running or scheduled?

Source: [interviews/companies/wipro.md:219](</Users/praveen/Documents/SDEPrep/interviews/companies/wipro.md:219>)

### 145

How was it deployed?

Source: [interviews/companies/wipro.md:220](</Users/praveen/Documents/SDEPrep/interviews/companies/wipro.md:220>)

### 146

How were configuration and credentials supplied?

Source: [interviews/companies/wipro.md:221](</Users/praveen/Documents/SDEPrep/interviews/companies/wipro.md:221>)

### 147

What happened when its container restarted?

Source: [interviews/companies/wipro.md:222](</Users/praveen/Documents/SDEPrep/interviews/companies/wipro.md:222>)

### 148

How did you inspect logs and failed tasks?

Source: [interviews/companies/wipro.md:223](</Users/praveen/Documents/SDEPrep/interviews/companies/wipro.md:223>)

### 149

“What would you expect someone in this role to own in the first few months?”

Source: [interviews/companies/wipro.md:430](</Users/praveen/Documents/SDEPrep/interviews/companies/wipro.md:430>)

### 150

“What are the main engineering challenges the team is currently addressing?”

Source: [interviews/companies/wipro.md:431](</Users/praveen/Documents/SDEPrep/interviews/companies/wipro.md:431>)

### 151

How did the worker obtain tasks?

Source: [interviews/companies/wipro.md:548](</Users/praveen/Documents/SDEPrep/interviews/companies/wipro.md:548>)

### 152

What happened after a crash?

Source: [interviews/companies/wipro.md:549](</Users/praveen/Documents/SDEPrep/interviews/companies/wipro.md:549>)

### 153

Could a task be processed twice?

Source: [interviews/companies/wipro.md:550](</Users/praveen/Documents/SDEPrep/interviews/companies/wipro.md:550>)

### 154

Were retries supported?

Source: [interviews/companies/wipro.md:551](</Users/praveen/Documents/SDEPrep/interviews/companies/wipro.md:551>)

### 155

How were failures surfaced?

Source: [interviews/companies/wipro.md:552](</Users/praveen/Documents/SDEPrep/interviews/companies/wipro.md:552>)

### 156

Could two workers process the same task?

Source: [interviews/companies/wipro.md:553](</Users/praveen/Documents/SDEPrep/interviews/companies/wipro.md:553>)


## Preparation — Learning Pathways follow-up

### 157

What did you personally own and decide?

Source: [interviews/companies/learning_pathways.md:25](</Users/praveen/Documents/SDEPrep/interviews/companies/learning_pathways.md:25>)


## Exclusion notes

- Excluded all questions sourced from `prep/fundamentals/python_learning_plan.md`, as requested.

- Excluded questions from `recon_ai_interview_guide.md` and the HiLabs assessment (`assessments/hilabs.md`), including its preparation follow-ups, as requested. The five NullAxis questions are included from `prep/resume/interviews/nullaxis_related_old_questions.md`.

- Excluded the DSA, HLD and LLD practice trees and mixed-file design problems: ticket/cluster/assessment-platform design, category-schema design, rate-limiter implementation, architecture redesign of Atlas, and scalable-application design prompts.
- Excluded the stock-reordering exercise, algorithm MCQs, Target Sum, bridge puzzle, access-log sliding-window problem, and cloud-credit/cloud-filesystem implementation assessments.
- Excluded the Harness bookmark/collection API feature-design exercise and Wipro Strategy/Factory questions as LLD. Kept payment-function error handling as practical programming rather than DSA/LLD.
- The two Chronus matching-service documents contain descriptive project documentation and health-check labels, not an additional question list. Navigation questions, questions quoted inside answers, learning-plan advice and candidate clarification suggestions are not counted as interview questions.
