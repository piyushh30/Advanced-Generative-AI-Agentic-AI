# Bootcamp MCQ Bank – 5 Questions per Session

Use these questions after the teaching segment. Each question has one best answer. The answer key is at the end; trainers may hide it before sharing with students.

## Session 01 – Generative AI and LLM Fundamentals

**1. What is the main purpose of a large language model?**
A. To store every web page permanently  
B. To predict and generate token sequences from learned patterns  
C. To guarantee that every answer is factually correct  
D. To replace databases in all applications

**2. What is a token?**
A. A unit of text processed by a language model  
B. A complete training dataset  
C. A vector database  
D. A user password

**3. What does a context window describe?**
A. The model's screen size  
B. The amount of input and output context the model can handle  
C. The number of users logged in  
D. The model's training duration

**4. In general, what does increasing temperature do?**
A. Makes outputs more deterministic  
B. Increases randomness in token selection  
C. Increases the context window  
D. Removes hallucinations

**5. Why should model outputs be verified?**
A. Models never follow instructions  
B. Outputs can be incorrect, incomplete or fabricated  
C. Verification always improves token speed  
D. It increases the model's training data

## Session 02 – Advanced Prompt Engineering

**6. Which set best represents the anatomy of an effective prompt taught in this course?**
A. Role, Context, Task, Constraints, Output Format  
B. Username, Password, Server, Port, Protocol  
C. Token, Epoch, Batch, Layer, GPU  
D. Search, Sort, Filter, Delete, Save

**7. What is zero-shot prompting?**
A. Prompting with no instructions  
B. Asking the model to perform a task without providing examples  
C. Training a model from scratch  
D. Asking exactly zero questions

**8. What distinguishes few-shot prompting?**
A. It provides examples of the desired task/output  
B. It disables the model's context window  
C. It guarantees perfect accuracy  
D. It requires fine-tuning

**9. Why request structured JSON output?**
A. To make the model train faster  
B. To make the response easier for software to parse and validate  
C. To prevent all prompt injection  
D. To avoid specifying a task

**10. What is prompt injection?**
A. A technique for compressing images  
B. An attempt to manipulate model behavior through untrusted instructions in input/context  
C. A method for increasing GPU memory  
D. A vector search algorithm

## Session 03 – Retrieval-Augmented Generation (RAG)

**11. What is the central purpose of RAG?**
A. To retrieve relevant external/contextual information and use it to ground a response  
B. To retrain an LLM for every user question  
C. To remove the need for documents  
D. To guarantee a response without retrieval

**12. Why are documents divided into chunks?**
A. To delete metadata  
B. To make retrieval operate on smaller, relevant passages  
C. To increase file size  
D. To turn text into images

**13. What is an embedding?**
A. A numerical vector representation of content  
B. A PDF password  
C. A chatbot user interface  
D. A model deployment region

**14. What does top-k retrieval mean?**
A. Retrieve the k most relevant candidates according to the retrieval method  
B. Retrieve every document in alphabetical order  
C. Keep only the k newest users  
D. Generate k different models

**15. Why include source references in a RAG answer?**
A. To make answers longer  
B. To help users inspect the evidence used for the answer  
C. To hide retrieval errors  
D. To avoid document ingestion

## Session 04 – Agentic AI and AI Agents

**16. What makes an AI agent different from a text-only chatbot?**
A. An agent can be designed to select tools and take actions toward a goal  
B. An agent never uses an LLM  
C. A chatbot always has more permissions  
D. An agent cannot use context

**17. In an agent architecture, what is a tool?**
A. An external or local function/API the agent can invoke  
B. A model's temperature setting  
C. A training epoch  
D. A tokenization rule

**18. Which sequence best captures the ReAct idea?**
A. Reason, Act, Observe  
B. Read, Archive, Delete  
C. Retrieve, Encrypt, Compile  
D. Render, Animate, Crop

**19. Why is state useful in an agent workflow?**
A. It records relevant information across workflow steps  
B. It automatically verifies every claim  
C. It replaces all tools  
D. It prevents every error

**20. Which action should normally require human approval?**
A. Formatting a draft response  
B. Reading a public sample text file  
C. Sending an email, spending money or changing an important record  
D. Counting words in a paragraph

## Session 05 – Integrated Project, Deployment and Assessment

**21. In the integrated project, what does RAG contribute?**
A. Retrieval of relevant placement-preparation information with source references  
B. User authentication by itself  
C. Frontend styling only  
D. Automatic deployment

**22. What is FastAPI used for in the project architecture?**
A. Building API endpoints for the backend  
B. Creating vector embeddings only  
C. Editing PDF files  
D. Replacing Python

**23. What is Streamlit used for in the project architecture?**
A. Creating a lightweight interactive user interface  
B. Storing API keys in source code  
C. Training a transformer from scratch  
D. Managing Git branches

**24. Where should API keys be stored?**
A. In a public README  
B. In committed Python source  
C. In environment variables or a local untracked .env file  
D. In a screenshot shared with students

**25. Which is a useful evaluation practice before deployment?**
A. Test representative questions, inspect citations, validate inputs and handle errors  
B. Test only one happy-path question  
C. Remove all logging  
D. Assume generated answers are always correct

## Trainer answer key

| Question | Answer | Question | Answer | Question | Answer |
|---|---|---|---|---|---|
| 1 | B | 10 | B | 19 | A |
| 2 | A | 11 | A | 20 | C |
| 3 | B | 12 | B | 21 | A |
| 4 | B | 13 | A | 22 | A |
| 5 | B | 14 | A | 23 | A |
| 6 | A | 15 | B | 24 | C |
| 7 | B | 16 | A | 25 | A |
| 8 | A | 17 | A |  |  |
| 9 | B | 18 | A |  |  |
