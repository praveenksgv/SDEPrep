1. Create a coupon system - Zluri Second Round


2. Uber SWE 3 LLD [Round](https://leetcode.com/discuss/post/8473417/uber-freight-swe3-interview-experience-b-mzfs/) - File system 

Learning resource - [link](https://officialcto.com/interview-section/lld/file-system)

```
Design a basic file system supporting operations such as:

mkdir
ls

The interviewer was mainly interested in the design and approach, rather than implementation.
We discussed:
File and directory entities
Directory hierarchy
How to represent parent-child relationships
How mkdir would create a directory
How ls would traverse/list the contents
Entity/class relationships
We were expected to draw the entity/class diagram and explain the design.

Working code was not expected.

```

3. Paribus.ai - First round
```

Problem: Design and Implement an Elevator Scheduling System
Company: Paribus AI
Round: 1 - Problem Solving
Difficulty: Medium
Language: C++14 (or any language of choice)

PROBLEM STATEMENT

You are given a building with N floors and a single elevator
initially positioned at a particular floor, start_pos.

The elevator receives requests for different floors.
Your task is to implement an elevator scheduling algorithm
that efficiently serves these requests.

Unlike a traditional static scheduling problem, requests
can arrive continuously while the elevator is moving.

The elevator should process incoming requests concurrently
without interrupting its current movement unnecessarily.


FUNCTIONAL REQUIREMENTS

1. Elevator Movement
   - The elevator starts at floor start_pos.
   - It can move UP or DOWN.
   - Moving between two adjacent floors takes 1 second.
   - The elevator can serve requests when it reaches
     their requested floors.

2. Continuous Request Processing
   - Requests can arrive at any point in time.
   - Multiple requests may arrive during the same second.
   - New requests can arrive while the elevator is moving.
   - The system must continue accepting requests without
     waiting for the elevator to finish its current journey.

3. Request Scheduling
   - The elevator should follow an efficient scheduling
     strategy, such as the SCAN (Elevator) algorithm.
   - When idle, the elevator can choose the direction
     of the nearest pending request.
   - Once moving in a direction, it should serve requests
     along that direction before reversing.
   - Requests in the opposite direction should remain
     pending until the elevator reverses.

4. Concurrent Processing
   - Simulate incoming API requests using a producer thread.
   - Use a separate consumer thread to control the elevator.
   - The producer and consumer must operate concurrently.
   - Shared request data must be thread-safe.
   - The elevator should not block incoming requests
     while moving between floors.

5. Idle State
   - When no requests remain, the elevator becomes IDLE.
   - It should wait efficiently for new requests.
   - When a new request arrives, the elevator should
     resume processing.

6. Request Completion
   - Once the elevator reaches a requested floor,
     that request is considered served.
   - The request should be removed from the pending
     requests collection.
   - Multiple requests for the same floor may be
     combined into one elevator stop.


EXAMPLE 1: STATIC REQUESTS

Input:
    N = 10
    start_pos = 5
    requests = [1, 10, 3]

Assumption:
    All requests are available initially.
    Elevator starts in IDLE state.

Expected Scheduling:

    Current floor = 5

    Nearest requested floor = 3

    Move DOWN:
        5 -> 4 -> 3 (Serve)
        3 -> 2 -> 1 (Serve)

    Reverse direction to UP:
        1 -> 2 -> 3 -> 4 -> 5
          -> 6 -> 7 -> 8 -> 9 -> 10 (Serve)

Serving Order:
    3 -> 1 -> 10

Total Floor Movement:
    13 floors

Total Movement Time:
    13 seconds (excluding stopping time)


EXAMPLE 2: STREAMING REQUESTS

Input:
    N = 10
    start_pos = 5

Requests arrive over time:

    Time 0s: Request floor 1
    Time 1s: Request floor 3
    Time 2s: Request floor 6

Expected Behavior:

    Time 0:
        Elevator at floor 5.
        Request for floor 1 arrives.
        Elevator starts moving DOWN.

    Time 1:
        Elevator reaches floor 4.
        Request for floor 3 arrives.
        Add floor 3 to pending requests.

    Time 2:
        Elevator reaches floor 3.
        Serve request for floor 3.
        Request for floor 6 arrives.

    Next:
        Continue DOWN to floor 1.
        Serve request for floor 1.

    Then:
        Reverse direction to UP.
        Move toward floor 6.
        Serve request for floor 6.

Serving Order:
    3 -> 1 -> 6

Note:
    Exact timing of simultaneous arrivals and elevator
    state updates depends on thread scheduling.


TECHNICAL EXPECTATIONS

Implement a normal working solution, not an elaborate
Low-Level Design (LLD).

The solution should demonstrate:

    - Efficient request scheduling
    - Appropriate data structures
    - Multithreading
    - Thread-safe request insertion
    - Mutex-based synchronization
    - Condition variables
    - Dynamic request handling
    - Independent elevator movement
    - Avoiding unnecessary direction changes

You may simulate streaming requests using threads,
delays, or standard input rather than implementing
a real HTTP API server.


COMPLEXITY ANALYSIS

Explain:

1. Time complexity of inserting a new request.
2. Time complexity of finding the next requested floor.
3. Time complexity of removing a completed request.
4. Complexity of moving the elevator D floors.
5. Space complexity for R pending requests.

Where:
    N = Total floors in the building
    R = Number of distinct pending floor requests
    D = Number of floors travelled
```