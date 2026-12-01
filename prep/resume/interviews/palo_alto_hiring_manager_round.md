1. Can you walk me through your professional journey so far?
   Tell me about your experience at Chronus, Oracle, and NullAxis,
   the technologies you've worked with, and the major projects
   you've contributed to.

2. Can you explain your career transitions?
   - Why did you move from Chronus to Oracle?
   - What explains the gap between Oracle and NullAxis?
   - Are you currently employed at NullAxis?
   - What was your employment arrangement with Recro and NullAxis?
   - Why did your engagement end, and when was your last working day?
   - What is your current joining availability?

3. What exactly was your role at Oracle?
   - Which team were you part of, and what product or features
     was that team responsible for?
   - What were your primary responsibilities when you joined?
   - Were you hired as a software developer or a QA engineer?
   - How were Active Data Guard and True Cache related to your work?
   - If the primary responsibility was test automation, how did
     you transition into building AI-based applications?
   - Why did you choose to pursue AI development instead of
     continuing with traditional QA automation?

4. How would you classify yourself as a full-stack engineer?
   - What percentage of your experience is backend versus frontend?
   - What are your strongest backend and frontend technologies?
   - Would you prefer a full-stack engineering role or a
     backend-focused engineering role?
   - How comfortable are you taking ownership of frontend work?

5. What are the most complex and high-impact backend projects
   you've worked on in the last 2–3 years?

   For each project, explain:
   - What business problem were you solving?
   - What system did you build?
   - Why was the problem technically challenging?
   - What architectural decisions did you make?
   - What was your specific contribution and ownership?
   - How many engineers were involved?
   - What technical challenges did you encounter?
   - What was the final outcome and measurable impact?

6. Explain the architecture and scaling strategy of the
   Go-based matching microservice you built at Chronus.

   - What was the business use case for matching mentors and mentees?
   - How many matching scores did the service need to calculate?
   - Why was a separate microservice required instead of
     performing matching within the existing monolith?
   - Why did your team choose Go for this service?
   - Where and how was the service deployed?
   - Why did you choose AWS Lambda instead of dedicated servers
     or Kubernetes?
   - How did the monolith trigger the matching service?
   - How did the system handle unpredictable or bursty workloads?
   - If a request involved one million matching combinations,
     how did you divide the workload?
   - Was one Lambda invocation responsible for one mentor-mentee
     combination, or did each Lambda process multiple combinations?
   - How did multiple Lambda invocations work together?
   - How did goroutines improve processing within each Lambda?
   - How did you handle stale matching scores when mentor or
     mentee profiles changed?
   - What was your individual contribution to the implementation?

7. What exactly were the concurrent operations in your
   matching microservice?

   - For each mentor-mentee combination, what operations
     needed to be performed?
   - Were you performing database lookups to retrieve
     profile information and questionnaire answers?
   - Were you writing the calculated matching scores to Redis?
   - Which operations were I/O-bound and which were CPU-bound?
   - Why did using goroutines improve throughput?
   - How did concurrency help when database or Redis operations
     were waiting for network responses?

8. Why did you choose Go over Python for the matching microservice,
   considering that both languages support I/O concurrency?

   - Could Python have handled the same database lookups,
     Redis writes, and match-score calculations?
   - How does concurrency work in Go using goroutines?
   - How does concurrency work in Python using asyncio,
     async/await, or threading?
   - Does the CPU remain idle while Python is waiting for I/O?
   - How does Python's Global Interpreter Lock (GIL)
     affect concurrency?
   - What is the difference between concurrency and parallelism
     in Go and Python?
   - For your specific I/O-heavy workload, would Go actually
     provide an advantage over Python?
   - What technical factors would justify selecting Go
     instead of Python for this system?

9. Explain the survey-response system rearchitecture at Chronus.  

   - What was the original database design?
   - How were surveys and survey answers stored?
   - Why did grouping survey answers by response ID
     cause performance problems?
   - Why did you introduce a separate survey_responses table?
   - How did the new relationship between surveys,
     survey responses, and survey answers work?
   - How did the new data model reduce expensive queries
     against the large survey_answers table?
   - What was your role versus the senior engineer's role?
   - What were the measurable performance and scalability
     improvements after the rearchitecture?