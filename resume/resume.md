# Srinivaas Vallabhaneni

sv05013@uga.edu · 470-416-6828 · linkedin.com/in/srinivaas-vallabhaneni-025b11265 · github.com/SriniV-1

## Education

**University of Georgia, School of Computing** — Athens, GA — *May 2028*
Combined B.S. + M.S. in Computer Science, Concentration in Applied Data Science · GPA: 3.8/4.0
Certificate: Data Analytics in Public Policy

**Relevant coursework:** Data Structures and Algorithms, Data Science + Applied Machine Learning, Database Management, Computer Architecture, Computer Networks, Systems Programming, Software Engineering, Evolutionary Computing

## Work Experience

**Incoming Software Engineering Intern — CME Group** — Chicago, IL — *June 2026 – August 2026*
- Joining the cybersecurity and analytics team to build detection tooling and real-time data pipelines over telemetry from CME's exchange infrastructure.

**Undergraduate ML Researcher — UGA VIPR Lab, AI4STEM Research Group** — Athens, GA — *August 2025 – Present*
- Built a multi-agent LLM pipeline in LangGraph (GPT-4o planner/critic, Llama 3.1 content agents) generating STEM learning materials grounded in cognitive-load theory; presented at UGA CURO Symposium 2026.
- Designed a 6-dimension evaluation rubric and benchmarked single-pass vs. critic-loop generation across 180 prompts; the critic-loop architecture scored ~20% higher on the rubric-weighted aggregate.
- Ran a blind pairwise expert study against human-authored materials (3 reviewers, 42 comparisons); multi-agent outputs preferred in the majority of pairings with substantial inter-rater agreement (Fleiss kappa = 0.68).
- Built experiment-orchestration tooling for reproducible evaluation runs, versioning prompt variants, rubric scores, and model outputs across automated benchmark pipelines.

**Software Engineering Intern — iCode** — Alpharetta, GA — *September 2023 – July 2025*
- Developed features for a Python/Flask + React education platform serving ~200 daily sessions across 8 course tracks; owned Docker containerization, unifying dev and staging environments.
- Cut p50 lesson-load latency ~60% (~410ms -> ~165ms) by profiling endpoints with cProfile, diagnosing an N+1 query in the content-fetch path, and adding a Redis read-through cache.

**Data Science Intern — ISM Edutech** — Remote — *July 2023 – August 2024*
- Built Python automation and SQL pipelines to clean, normalize, and transform multi-source education datasets (5–10K records), cutting processing time 15%; collaborated with a 6-person team in Agile sprints.

## Projects

**Cortex — Real-Time NBA Analytics Engine** · C++20, PostgreSQL, Redis, gRPC, ONNXRuntime, CMake · *March 2026*
- Built a real-time C++20 analytics engine ingesting 4.7M play-by-play events across 8,400+ NBA games, served by a hand-written HTTP/1.1 + WebSocket server on an edge-triggered kqueue/epoll event loop at sub-20ms p99 latency.
- Designed a cache-line-padded lock-free SPSC ring buffer sustaining 8.7M events/sec, with SIMD (ARM NEON) nearest-neighbor search over 4.7M game-state vectors at ~6ms p99; hand-rolled an HNSW index reaching >95% recall@10 at sub-1ms.
- Engineered a distributed stream-processing cluster (coordinator + workers over gRPC) using a 150-virtual-node consistent hash ring and epoch-fenced failure recovery — detecting dead workers within 6s and rebuilding reassigned state in <1s.
- Trained a 7-feature Elo-enhanced win-probability model (0.837 AUC) served via ONNXRuntime at ~0.1ms per event; hardened with 43+ gtest suites, RapidCheck property tests, libFuzzer parser fuzzing, and AddressSanitizer-clean CI.

**ALRM (Automated Legal Risk Monitor)** · Python, FastAPI, React, scikit-learn, pgvector, Docker · *Jan 2026 – Present*
- Engineered a legal contract analysis platform classifying clauses across 5 risk categories with an ensemble of 5 Logistic-Regression classifiers over MiniLM sentence embeddings, averaging 0.965 detection F1 under 5-fold cross-validation.
- Scraped an 18,001-chunk corpus from 116 SEC EDGAR contracts and built RAG-based market benchmarking with pgvector (MRR@5 0.917, NDCG@5 0.987 at ~243ms), powering redline suggestions constrained to cite real market statistics.
- Designed 6 Pydantic extraction schemas enforcing verbatim source-text grounding (0.76–0.97 per-field F1); shipped a hardened FastAPI backend (JWT auth, rate limiting, LLM circuit breaker, prompt-injection tests) with 49 pytest suites in CI.

**ArtGuard AI — Distributed Surveillance Backend** · Java 21, Spring Boot, Apache Kafka, gRPC · *November 2025*
- Architected a distributed surveillance backend using Spring Boot, Kafka, and gRPC to ingest concurrent RTSP camera streams with backpressure handling, fanning frames out to a Python/YOLOv8 inference service via Java Virtual Threads.
- Implemented a PostgreSQL persistence layer with Redis caching for incident state, achieving <200ms end-to-end alert latency from frame capture to React WebSocket dashboard.

## Skills

**Languages:** Python, Java, C/C++, JavaScript, TypeScript, SQL, Bash, R
**Frameworks & Libraries:** React, Next.js, Node.js, Spring Boot, FastAPI, Flask, TensorFlow, scikit-learn, Pandas, NumPy, Pydantic, OpenCV
**Tools & Software:** PostgreSQL, pgvector, Apache Kafka, Redis, Docker, ONNX Runtime, GitHub Actions, Linux, REST/gRPC, WebSockets
