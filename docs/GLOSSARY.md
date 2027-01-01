# Glossary

154 terms used in this project, each in a sentence or two. The link goes to the section that covers
the idea, sometimes in other words.

- To find a term in VS Code, press `Cmd+F`.
- To learn the concepts in order, start with the [Master Learning Guide](MASTER_LEARNING_GUIDE.md).
- To tell similar terms apart, see [Distinctions worth memorizing](MASTER_LEARNING_GUIDE.md#distinctions-worth-memorizing).

**Jump to:** [A](#a) · [B](#b) · [C](#c) · [D](#d) · [E](#e) · [F](#f) · [G](#g) · [H](#h) · [I](#i) · [J](#j) · [K](#k) · [L](#l) · [M](#m) · [N](#n) · [O](#o) · [P](#p) · [R](#r) · [S](#s) · [T](#t) · [U](#u) · [V](#v)

## A

| Term | Meaning | More |
|---|---|---|
| **Agent** | A program in which a model chooses the next step, and code carries it out inside limits. | [13. AI agents](MASTER_LEARNING_GUIDE.md#13-ai-agents) |
| **Agent memory** | Information the application saves and puts back into the prompt when it is useful. The model itself remembers nothing. | [18. Agent memory](MASTER_LEARNING_GUIDE.md#18-agent-memory) |
| **Agentic workflow** | A process whose path is fixed in code, with a model making decisions at chosen points. | [14. Agentic workflows](MASTER_LEARNING_GUIDE.md#14-agentic-workflows) |
| **Answer relevancy** | A score for whether an answer addresses the question that was asked. It does not check that the answer is true. | [20. RAGAS](MASTER_LEARNING_GUIDE.md#20-ragas) |
| **API (application programming interface)** | A defined way for one program to use another. | [Phase 1](lessons/PHASE_01_LLM_FUNDAMENTALS.md) |
| **API key** | A secret that identifies you to a service and lets it bill you. Keep it out of code and out of Git. | [Phase 1](lessons/PHASE_01_LLM_FUNDAMENTALS.md) |
| **Approximate search** | Finding *almost certainly* the closest vectors without checking all of them. Much faster, and may miss one. | [4. Vector databases](MASTER_LEARNING_GUIDE.md#4-vector-databases) |
| **Attention** | The part of a model that lets each token use information from other tokens in the input. | [2. Context windows](MASTER_LEARNING_GUIDE.md#2-context-windows) |

## B

| Term | Meaning | More |
|---|---|---|
| **Baseline** | The score you compare a change against. Without one, you cannot tell whether you improved anything. | [19. LLM evaluations](MASTER_LEARNING_GUIDE.md#19-llm-evaluations) |
| **Benchmark** | A standard test that compares models in general. It does not tell you how well *your* application works. | [19. LLM evaluations](MASTER_LEARNING_GUIDE.md#19-llm-evaluations) |
| **Bi-encoder** | A model that turns each text into a vector separately. Passages can be prepared in advance, so search is fast. | [9. Reranking](MASTER_LEARNING_GUIDE.md#9-reranking) |
| **BM25** | A classic way to rank keyword matches. Rare words count for more, and long documents do not win just by being long. | [8. Hybrid search](MASTER_LEARNING_GUIDE.md#8-hybrid-search) |
| **BPE (byte pair encoding)** | The method used to build many token vocabularies: keep joining the pairs of characters that appear together most often. | [1. Tokens](MASTER_LEARNING_GUIDE.md#1-tokens) |
| **Brute-force search** | Comparing the question with every stored vector. Exact and simple, but slower as data grows. | [4. Vector databases](MASTER_LEARNING_GUIDE.md#4-vector-databases) |

## C

| Term | Meaning | More |
|---|---|---|
| **Candidates** | The first search results, before reranking picks the best of them. | [9. Reranking](MASTER_LEARNING_GUIDE.md#9-reranking) |
| **Checkpointer** | The part of LangGraph that saves state, so a run can pause and continue later. | [15. LangGraph](MASTER_LEARNING_GUIDE.md#15-langgraph) |
| **Chunk** | A piece of a document that is stored, found and cited on its own. | [6. Chunking](MASTER_LEARNING_GUIDE.md#6-chunking) |
| **Chunking** | Splitting documents into chunks. | [6. Chunking](MASTER_LEARNING_GUIDE.md#6-chunking) |
| **CI (continuous integration)** | Running the tests automatically each time code is pushed. | [Engineering topics](MASTER_LEARNING_GUIDE.md#engineering-topics-around-the-ai) |
| **Citation** | The source shown next to a claim, so a reader can check it. It does not prove that the claim is right. | [7. RAG](MASTER_LEARNING_GUIDE.md#7-rag) |
| **Commit** | A saved version of the project in Git, with a message that says what changed. | [Phase 0](lessons/PHASE_00_ENGINEERING_FOUNDATIONS.md) |
| **Conditional edge** | In LangGraph, a function that looks at the state and chooses which node runs next. | [15. LangGraph](MASTER_LEARNING_GUIDE.md#15-langgraph) |
| **Constrained decoding** | Letting the model pick only tokens that fit a required format. This is how structured outputs can guarantee their shape. | [11. Structured outputs](MASTER_LEARNING_GUIDE.md#11-structured-outputs) |
| **Container** | A running copy of an application packaged with everything it needs. | [Engineering topics](MASTER_LEARNING_GUIDE.md#engineering-topics-around-the-ai) |
| **Context** | All the text a model is given for one request: rules, sources, earlier messages and the question. | [2. Context windows](MASTER_LEARNING_GUIDE.md#2-context-windows) |
| **Context precision** | A score for whether the relevant chunks are near the top of the search results. | [20. RAGAS](MASTER_LEARNING_GUIDE.md#20-ragas) |
| **Context recall** | A score for whether search found all the information the answer needed. | [20. RAGAS](MASTER_LEARNING_GUIDE.md#20-ragas) |
| **Context window** | The most tokens a model can handle in one request, input and output together. | [2. Context windows](MASTER_LEARNING_GUIDE.md#2-context-windows) |
| **Contrastive learning** | Training an embedding model by pulling related texts together and pushing unrelated ones apart. | [3. Embeddings](MASTER_LEARNING_GUIDE.md#3-embeddings) |
| **Cosine similarity** | A score for how closely two vectors point the same way: 1 is the same direction, 0 is unrelated, -1 is opposite. | [3. Embeddings](MASTER_LEARNING_GUIDE.md#3-embeddings) |
| **Cross-encoder** | A model that reads the question and one passage together and scores the match. More accurate than comparing vectors, and much slower. | [9. Reranking](MASTER_LEARNING_GUIDE.md#9-reranking) |

## D

| Term | Meaning | More |
|---|---|---|
| **Dataset** | In evaluation, a fixed set of example questions, ideally with the expected answers. | [19. LLM evaluations](MASTER_LEARNING_GUIDE.md#19-llm-evaluations) |
| **Dependency** | A package that your project needs in order to run. | [Phase 0](lessons/PHASE_00_ENGINEERING_FOUNDATIONS.md) |
| **Deployment** | Putting the application on a server so that it runs without your laptop. | [Engineering topics](MASTER_LEARNING_GUIDE.md#engineering-topics-around-the-ai) |
| **Deterministic** | Gives the same result every time for the same input. Ordinary code usually is, and model output usually is not. | [14. Agentic workflows](MASTER_LEARNING_GUIDE.md#14-agentic-workflows) |
| **Dimensions** | How many numbers a vector has. Our embeddings have 1,536. | [3. Embeddings](MASTER_LEARNING_GUIDE.md#3-embeddings) |
| **Docker** | A tool that packages an application with everything it needs, so it runs the same everywhere. | [Engineering topics](MASTER_LEARNING_GUIDE.md#engineering-topics-around-the-ai) |

## E

| Term | Meaning | More |
|---|---|---|
| **Edge** | In a graph, the connection that says which node runs next. | [15. LangGraph](MASTER_LEARNING_GUIDE.md#15-langgraph) |
| **Embedding** | A list of numbers that represents the meaning of a text. Similar meanings get similar numbers. | [3. Embeddings](MASTER_LEARNING_GUIDE.md#3-embeddings) |
| **Endpoint** | One address of an API that does one job. Ours is `POST /ask`. | [Phase 3: HTTP API](lessons/PHASE_03_RAG.md#35-http-api) |
| **Environment variable** | A setting given to a program from outside its code. We use one for the API key. | [Phase 1](lessons/PHASE_01_LLM_FUNDAMENTALS.md) |
| **Evaluation (eval)** | A repeatable test that scores the system's output on a fixed set of examples. | [19. LLM evaluations](MASTER_LEARNING_GUIDE.md#19-llm-evaluations) |

## F

| Term | Meaning | More |
|---|---|---|
| **Faithfulness** | A score for whether every claim in an answer is supported by the retrieved text. The text itself could still be wrong. | [20. RAGAS](MASTER_LEARNING_GUIDE.md#20-ragas) |
| **Fake (in tests)** | A simple stand-in for something slow or paid. Our tests use a fake model, so they are free. | [Phase 1](lessons/PHASE_01_LLM_FUNDAMENTALS.md) |
| **FastAPI** | A Python library for building HTTP APIs. It checks the shape of requests and creates a test page. | [Phase 3: HTTP API](lessons/PHASE_03_RAG.md#35-http-api) |
| **Fine-tuning** | Training an existing model further on your own examples. Good for style and behaviour, and a poor way to add facts. | [7. RAG](MASTER_LEARNING_GUIDE.md#7-rag) |
| **Framework** | Ready-made structure that you build your code inside, such as LangChain. | [16. LangChain](MASTER_LEARNING_GUIDE.md#16-langchain) |
| **Full-text search** | Keyword search built into a database. It has an index of words, and matches different forms of a word. | [8. Hybrid search](MASTER_LEARNING_GUIDE.md#8-hybrid-search) |
| **Function calling** | A model asking your program to run a named function. The model only asks. Your code decides and runs it. | [12. Function calling](MASTER_LEARNING_GUIDE.md#12-function-calling) |
| **Fusion** | Merging two or more rankings into one. | [8. Hybrid search](MASTER_LEARNING_GUIDE.md#8-hybrid-search) |

## G

| Term | Meaning | More |
|---|---|---|
| **Generation** | The step in which the model writes text, one token at a time. | [7. RAG](MASTER_LEARNING_GUIDE.md#7-rag) |
| **Git** | Keeps the history of your files, so you can see and undo changes. | [Phase 0](lessons/PHASE_00_ENGINEERING_FOUNDATIONS.md) |
| **GitHub Actions** | GitHub's service for running jobs, such as tests, when code is pushed. | [Engineering topics](MASTER_LEARNING_GUIDE.md#engineering-topics-around-the-ai) |
| **Grounding** | Making a model answer from supplied sources instead of from its general knowledge. RAG is one way to do it. | [7. RAG](MASTER_LEARNING_GUIDE.md#7-rag) |
| **Guardrail** | A check that blocks, changes or escalates unsafe input, output or actions. | [21. Guardrails](MASTER_LEARNING_GUIDE.md#21-guardrails) |

## H

| Term | Meaning | More |
|---|---|---|
| **Hallucination** | Model output that sounds right but is false or unsupported. | [7. RAG](MASTER_LEARNING_GUIDE.md#7-rag) |
| **HNSW** | A popular vector index that links each vector to its neighbours, so a search can hop towards the answer. It is approximate. | [4. Vector databases](MASTER_LEARNING_GUIDE.md#4-vector-databases) |
| **HTTP** | The set of rules that browsers, servers and APIs use to exchange requests and responses. | [Phase 3: HTTP API](lessons/PHASE_03_RAG.md#35-http-api) |
| **HTTP status code** | A number that says how a request went. 200 is success, 4xx means the request was wrong, 5xx means the server had a problem. | [Phase 3: HTTP API](lessons/PHASE_03_RAG.md#35-http-api) |
| **Hybrid search** | Running keyword search and semantic search together, then merging the results. | [8. Hybrid search](MASTER_LEARNING_GUIDE.md#8-hybrid-search) |

## I

| Term | Meaning | More |
|---|---|---|
| **Index** | Extra structure that makes searching faster. In this project, "to index" also means to chunk, embed and save the documents. | [4. Vector databases](MASTER_LEARNING_GUIDE.md#4-vector-databases) |
| **Iteration** | One trip around a loop. | [10. Loop engineering](MASTER_LEARNING_GUIDE.md#10-loop-engineering) |
| **IVFFlat** | A vector index that sorts vectors into groups and searches only the nearest groups. It is approximate. | [4. Vector databases](MASTER_LEARNING_GUIDE.md#4-vector-databases) |

## J

| Term | Meaning | More |
|---|---|---|
| **JSON** | A common text format for structured data, made of names and values. | [11. Structured outputs](MASTER_LEARNING_GUIDE.md#11-structured-outputs) |
| **JSON mode** | A model setting that guarantees valid JSON, but not the fields you asked for. | [11. Structured outputs](MASTER_LEARNING_GUIDE.md#11-structured-outputs) |
| **JSON Schema** | A standard way to describe which fields a piece of JSON must have, and their types. | [11. Structured outputs](MASTER_LEARNING_GUIDE.md#11-structured-outputs) |

## K

| Term | Meaning | More |
|---|---|---|
| **Keyword search** | Finding texts that contain the same words as the question. | [8. Hybrid search](MASTER_LEARNING_GUIDE.md#8-hybrid-search) |

## L

| Term | Meaning | More |
|---|---|---|
| **LangChain** | A library with ready-made agents and connections to many models and tools. | [16. LangChain](MASTER_LEARNING_GUIDE.md#16-langchain) |
| **LangGraph** | A framework for building AI workflows as a graph, with saved state and pauses. | [15. LangGraph](MASTER_LEARNING_GUIDE.md#15-langgraph) |
| **Latency** | How long a request takes. Each model call adds to it. | [22. LLM observability](MASTER_LEARNING_GUIDE.md#22-llm-observability) |
| **Least privilege** | Giving each part of a system only the access it needs, and no more. | [21. Guardrails](MASTER_LEARNING_GUIDE.md#21-guardrails) |
| **LLM API** | A service that runs a model for you. You send text over the internet and pay by the token. | [Phase 1](lessons/PHASE_01_LLM_FUNDAMENTALS.md) |
| **LLM (large language model)** | A model trained on a great deal of text to predict the next token. That skill lets it answer, summarize and write code. | [1. Tokens](MASTER_LEARNING_GUIDE.md#1-tokens) |
| **LLMOps** | The practices for releasing, running and changing an LLM application safely. | [23. LLMOps](MASTER_LEARNING_GUIDE.md#23-llmops) |
| **Lockfile** | A record of the exact version of every package, so each install is the same. Ours is `uv.lock`. | [Phase 0](lessons/PHASE_00_ENGINEERING_FOUNDATIONS.md) |
| **Log** | A record of a single event, such as "query refused". | [22. LLM observability](MASTER_LEARNING_GUIDE.md#22-llm-observability) |
| **Long-term memory** | Saved information that lasts across conversations. | [18. Agent memory](MASTER_LEARNING_GUIDE.md#18-agent-memory) |
| **Loop engineering** | Designing the cycle of act, check, and continue or stop, with limits so that it always ends. | [10. Loop engineering](MASTER_LEARNING_GUIDE.md#10-loop-engineering) |

## M

| Term | Meaning | More |
|---|---|---|
| **MCP client** | The part of an AI application that talks to one MCP server. | [17. MCP](MASTER_LEARNING_GUIDE.md#17-mcp) |
| **MCP host** | The AI application that the person uses. It contains the clients. | [17. MCP](MASTER_LEARNING_GUIDE.md#17-mcp) |
| **MCP (Model Context Protocol)** | An open standard for connecting AI applications to tools and data. | [17. MCP](MASTER_LEARNING_GUIDE.md#17-mcp) |
| **MCP server** | A program that offers tools or data to AI applications through MCP. | [17. MCP](MASTER_LEARNING_GUIDE.md#17-mcp) |
| **Metadata** | Facts about a piece of data, such as the file and heading a chunk came from. | [6. Chunking](MASTER_LEARNING_GUIDE.md#6-chunking) |
| **Metric** | A number that measures something, such as an evaluation score or the average response time. | [19. LLM evaluations](MASTER_LEARNING_GUIDE.md#19-llm-evaluations) |
| **Middleware** | Your own code that runs before or after an agent's steps, for example to add a limit. | [16. LangChain](MASTER_LEARNING_GUIDE.md#16-langchain) |
| **MLflow** | A tool that records experiments and traces, so you can compare versions and look inside requests. | [22. LLM observability](MASTER_LEARNING_GUIDE.md#22-llm-observability) |
| **MLOps** | The practices for running machine learning models in production. LLMOps is the version for LLM applications. | [23. LLMOps](MASTER_LEARNING_GUIDE.md#23-llmops) |

## N

| Term | Meaning | More |
|---|---|---|
| **Nearest-neighbour search** | Finding the stored vectors closest to a given one. | [4. Vector databases](MASTER_LEARNING_GUIDE.md#4-vector-databases) |
| **Node** | In a graph, one step: a function that reads the state and returns an update. | [15. LangGraph](MASTER_LEARNING_GUIDE.md#15-langgraph) |

## O

| Term | Meaning | More |
|---|---|---|
| **Observability** | Recording enough about each request to explain what happened and why. | [22. LLM observability](MASTER_LEARNING_GUIDE.md#22-llm-observability) |
| **Ollama** | A program that runs models on your own computer. Planned for later as a second option beside OpenAI. | [Open decisions](MASTER_LEARNING_GUIDE.md#open-decisions) |
| **OpenTelemetry** | An open standard for recording traces, metrics and logs, supported by many tools. | [22. LLM observability](MASTER_LEARNING_GUIDE.md#22-llm-observability) |
| **Output limit** | The most tokens the model may write in one reply. Ours is 10,000. A reply that reaches it is cut off. | [Phase 1](lessons/PHASE_01_LLM_FUNDAMENTALS.md) |
| **Overlap** | Repeating the end of one chunk at the start of the next, so an idea at the boundary stays whole. | [6. Chunking](MASTER_LEARNING_GUIDE.md#6-chunking) |

## P

| Term | Meaning | More |
|---|---|---|
| **Package** | Python code organised so that it can be installed and imported. | [Phase 0](lessons/PHASE_00_ENGINEERING_FOUNDATIONS.md) |
| **pgvector** | An extension that lets PostgreSQL store and search vectors. | [4. Vector databases](MASTER_LEARNING_GUIDE.md#4-vector-databases) |
| **PostgreSQL** | A full database server. We can use it for vectors and keyword search, and plan to use it for analytics. | [Engineering topics](MASTER_LEARNING_GUIDE.md#engineering-topics-around-the-ai) |
| **Prompt** | The text you send to a model. | [7. RAG](MASTER_LEARNING_GUIDE.md#7-rag) |
| **Prompt chaining** | Using the output of one model call as the input of the next. | [14. Agentic workflows](MASTER_LEARNING_GUIDE.md#14-agentic-workflows) |
| **Prompt injection** | Text that tricks a model into following an attacker's instructions. It can be hidden in a document. | [21. Guardrails](MASTER_LEARNING_GUIDE.md#21-guardrails) |
| **Protocol** | An agreed set of rules for how programs talk to each other. | [17. MCP](MASTER_LEARNING_GUIDE.md#17-mcp) |
| **Pydantic** | A Python library that checks data against the types you declare. FastAPI uses it. | [11. Structured outputs](MASTER_LEARNING_GUIDE.md#11-structured-outputs) |
| **pytest** | The tool that runs our automated tests. | [Phase 0](lessons/PHASE_00_ENGINEERING_FOUNDATIONS.md) |

## R

| Term | Meaning | More |
|---|---|---|
| **RAG (retrieval-augmented generation)** | Finding relevant text first, then asking a model to answer using that text. | [7. RAG](MASTER_LEARNING_GUIDE.md#7-rag) |
| **RAGAS** | An open-source library of ready-made scores for RAG and other LLM applications. | [20. RAGAS](MASTER_LEARNING_GUIDE.md#20-ragas) |
| **Rate limit** | The most requests or tokens a service accepts in a given time. Going over it returns an error. | [21. Guardrails](MASTER_LEARNING_GUIDE.md#21-guardrails) |
| **ReAct** | An agent pattern that repeats three steps: reason, act, observe. | [13. AI agents](MASTER_LEARNING_GUIDE.md#13-ai-agents) |
| **Reasoning tokens** | Tokens some models use to think before answering. You do not see them, but you pay for them as output. | [1. Tokens](MASTER_LEARNING_GUIDE.md#1-tokens) |
| **Recall** | Of everything that should have been found, the share that was found. | [4. Vector databases](MASTER_LEARNING_GUIDE.md#4-vector-databases) |
| **Reducer** | In LangGraph, the rule for merging a node's update into the state: replace, or for example append. | [15. LangGraph](MASTER_LEARNING_GUIDE.md#15-langgraph) |
| **Repository (repo)** | A project folder whose history is tracked by Git. | [Phase 0](lessons/PHASE_00_ENGINEERING_FOUNDATIONS.md) |
| **Reranking** | A second, more careful pass that reorders the first search results. | [9. Reranking](MASTER_LEARNING_GUIDE.md#9-reranking) |
| **Retrieval** | Finding the stored text that may answer a question. It writes nothing new. | [7. RAG](MASTER_LEARNING_GUIDE.md#7-rag) |
| **Rollback** | Going back to the last version that worked. | [23. LLMOps](MASTER_LEARNING_GUIDE.md#23-llmops) |
| **Routing** | Classifying a request, then sending it down one of several fixed paths. | [14. Agentic workflows](MASTER_LEARNING_GUIDE.md#14-agentic-workflows) |
| **RRF (reciprocal rank fusion)** | Merging rankings by position instead of by score. A result that several lists rank highly rises to the top. | [8. Hybrid search](MASTER_LEARNING_GUIDE.md#8-hybrid-search) |

## S

| Term | Meaning | More |
|---|---|---|
| **Schema** | A description of the shape data must have. For a database, its tables and columns. | [11. Structured outputs](MASTER_LEARNING_GUIDE.md#11-structured-outputs) |
| **Score cutoff** | The lowest similarity we accept. Ours is 0.3, which is still a guess. | [5. Semantic search](MASTER_LEARNING_GUIDE.md#5-semantic-search) |
| **Semantic search** | Finding text by meaning instead of by matching words. | [5. Semantic search](MASTER_LEARNING_GUIDE.md#5-semantic-search) |
| **Short-term memory** | What the application keeps during one conversation, such as earlier messages. | [18. Agent memory](MASTER_LEARNING_GUIDE.md#18-agent-memory) |
| **Softmax** | The calculation that turns a model's raw scores into probabilities that add up to 1. | [1. Tokens](MASTER_LEARNING_GUIDE.md#1-tokens) |
| **Span** | One step inside a trace, with a start, an end and details. | [22. LLM observability](MASTER_LEARNING_GUIDE.md#22-llm-observability) |
| **SQL** | The language used to ask questions of a database. | [Engineering topics](MASTER_LEARNING_GUIDE.md#engineering-topics-around-the-ai) |
| **SQL injection** | An attack in which input text is run as part of a database command. We prevent it by keeping values separate from the SQL. | [`store.py`](../src/knowledge_assistant/store.py) |
| **SQLite** | A database in a single file, with no server to run. Our default. | [4. Vector databases](MASTER_LEARNING_GUIDE.md#4-vector-databases) |
| **State** | The data a workflow or agent carries from one step to the next. | [15. LangGraph](MASTER_LEARNING_GUIDE.md#15-langgraph) |
| **Stateless** | Keeps nothing between requests. Model calls are stateless unless the application or service stores the conversation. | [18. Agent memory](MASTER_LEARNING_GUIDE.md#18-agent-memory) |
| **Stemming** | Reducing words to a common root, so that "returned" matches "returns". | [Phase 3](lessons/PHASE_03_RAG.md) |
| **Stop words** | Very common words, such as "the" and "how", that keyword search ignores. | [Phase 3](lessons/PHASE_03_RAG.md) |
| **Structured outputs** | Making a model's reply follow your schema exactly. The shape is guaranteed, and the facts are not. | [11. Structured outputs](MASTER_LEARNING_GUIDE.md#11-structured-outputs) |
| **Super-step** | One round in LangGraph. Nodes in the same round run in parallel. | [15. LangGraph](MASTER_LEARNING_GUIDE.md#15-langgraph) |

## T

| Term | Meaning | More |
|---|---|---|
| **Temperature** | A setting for how much randomness goes into choosing tokens. Lower is more predictable, not more truthful. | [1. Tokens](MASTER_LEARNING_GUIDE.md#1-tokens) |
| **Termination condition** | A rule that ends a loop, such as "goal reached" or "10 steps used". | [10. Loop engineering](MASTER_LEARNING_GUIDE.md#10-loop-engineering) |
| **Text-to-SQL** | Having a model turn a question into a database query. "Safe" means code and the database limit what may run. | [Engineering topics](MASTER_LEARNING_GUIDE.md#engineering-topics-around-the-ai) |
| **Thread ID** | The label under which LangGraph saves one conversation. | [15. LangGraph](MASTER_LEARNING_GUIDE.md#15-langgraph) |
| **tiktoken** | OpenAI's library for splitting text into tokens. We use it to estimate size before sending. | [Phase 1](lessons/PHASE_01_LLM_FUNDAMENTALS.md) |
| **Token** | The unit of text a model reads and writes. It can be a word, part of a word, or punctuation. | [1. Tokens](MASTER_LEARNING_GUIDE.md#1-tokens) |
| **Token budget** | How many tokens you allow for each part of a request. Ours accepts up to 8,000 tokens of input. | [2. Context windows](MASTER_LEARNING_GUIDE.md#2-context-windows) |
| **Token ID** | The number that stands for a token in the vocabulary. It has no meaning of its own. | [1. Tokens](MASTER_LEARNING_GUIDE.md#1-tokens) |
| **Tokenizer** | The program that turns text into tokens, and back. | [1. Tokens](MASTER_LEARNING_GUIDE.md#1-tokens) |
| **Tool** | A function you describe to a model so that it can ask for it to be run. | [12. Function calling](MASTER_LEARNING_GUIDE.md#12-function-calling) |
| **Tool call** | The model's request to run a tool, with the arguments it chose. | [12. Function calling](MASTER_LEARNING_GUIDE.md#12-function-calling) |
| **Tool result** | What your code sends back to the model after running a tool. | [12. Function calling](MASTER_LEARNING_GUIDE.md#12-function-calling) |
| **Top-k** | The k best results. "Top 3" is top-k with k = 3. | [4. Vector databases](MASTER_LEARNING_GUIDE.md#4-vector-databases) |
| **Trace** | The record of everything that happened in one request, step by step. | [22. LLM observability](MASTER_LEARNING_GUIDE.md#22-llm-observability) |
| **Training** | The process that sets a model's internal numbers by showing it huge numbers of examples. Using a model does not train it. | [7. RAG](MASTER_LEARNING_GUIDE.md#7-rag) |
| **`ts_rank`** | PostgreSQL's built-in score for keyword matches. Simpler than BM25, because it ignores how rare a word is. | [8. Hybrid search](MASTER_LEARNING_GUIDE.md#8-hybrid-search) |

## U

| Term | Meaning | More |
|---|---|---|
| **uv** | The tool we use to install Python, manage packages and run commands. | [Phase 0](lessons/PHASE_00_ENGINEERING_FOUNDATIONS.md) |
| **Uvicorn** | The server program that runs our FastAPI application. | [Phase 3](lessons/PHASE_03_RAG.md) |

## V

| Term | Meaning | More |
|---|---|---|
| **Validation** | Checking that data has the right shape and sensible values before using it. | [11. Structured outputs](MASTER_LEARNING_GUIDE.md#11-structured-outputs) |
| **Vector** | A list of numbers. An embedding is a vector. | [3. Embeddings](MASTER_LEARNING_GUIDE.md#3-embeddings) |
| **Vector database** | Storage that can find the vectors closest to a given one. | [4. Vector databases](MASTER_LEARNING_GUIDE.md#4-vector-databases) |
| **Virtual environment** | A private set of packages for one project, so that projects do not affect each other. | [Phase 0](lessons/PHASE_00_ENGINEERING_FOUNDATIONS.md) |
| **Vocabulary** | The fixed list of all tokens a model knows. | [1. Tokens](MASTER_LEARNING_GUIDE.md#1-tokens) |
