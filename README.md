\# AI Question Answering API



A backend application built using \*\*FastAPI, Python, PostgreSQL, and Google Gemini API\*\* that allows users to ask questions, receive AI-generated answers, manage chat history, and analyze application usage.



The project demonstrates REST API development, database integration, AI model integration, request validation, error handling, and performance monitoring.



\## Features



\### 1. AI Question Answering

\- Accepts user questions through a REST API.

\- Generates answers using Google Gemini API.

\- Validates incoming requests.



\### 2. Chat History Management

\- Stores questions and AI-generated answers in PostgreSQL.

\- Retrieves chat history with pagination.

\- Searches conversations by keyword.

\- Filters conversations by date.

\- Retrieves individual conversations by ID.

\- Supports updating and deleting conversations.



\### 3. Usage Analytics

\- Tracks total questions and questions asked today.

\- Calculates average and longest answer lengths.

\- Identifies frequently asked questions.

\- Analyzes daily question trends.

\- Categorizes answers by length.



\### 4. Performance Monitoring

\- Measures Gemini answer generation time.

\- Measures backend request processing time.

\- Calculates average generation and response times.



\### 5. Error Handling

\- Validates incoming requests.

\- Handles missing chat records.

\- Returns appropriate HTTP status codes.

\- Logs unexpected errors for debugging.



\## Technology Stack



| Technology | Purpose |

|---|---|

| Python | Backend programming language |

| FastAPI | REST API development |

| PostgreSQL | Relational database |

| Psycopg | Python-PostgreSQL connectivity |

| Google Gemini API | AI-powered answer generation |

| Pydantic | Request validation and data schemas |

| Uvicorn | ASGI server |

| python-dotenv | Environment variable management |

| Postman | API testing |



\## System Architecture



The application follows a modular architecture by separating API routes, business logic, database operations, and configuration.



\### Project Structure



```text

FastAPI\_learning/

│

├── main.py

├── config.py

├── schemas.py

├── db\_connection.py

│

├── routers/

│   ├── ask.py

│   ├── history.py

│   └── analytics.py

│

├── services/

│   └── gemini\_service.py

│

├── .env

├── .gitignore

└── README.md

```



\### Request Flow



1\. The client sends an HTTP request to a FastAPI endpoint.

2\. FastAPI validates the incoming request using Pydantic schemas.

3\. The appropriate router handles the request.

4\. For question-answering requests, the router calls the Gemini service.

5\. The Gemini service communicates with Google Gemini API and receives an answer.

6\. Database functions store the question and generated answer in PostgreSQL.

7\. FastAPI returns the result to the client in JSON format.



For history and analytics requests, the respective routers interact with PostgreSQL through database functions.



\## API Endpoints



Base URL (local development):



```text

http://127.0.0.1:8000

```



\### Question Answering



| Method | Endpoint | Description |

|---|---|---|

| POST | `/ask` | Submit a question and generate an AI answer |



\### Chat History



| Method | Endpoint | Description |

|---|---|---|

| GET | `/history` | Retrieve chat history with pagination and sorting |

| GET | `/history/search` | Search conversations by keyword |

| GET | `/history/by-date` | Filter conversations by date |

| GET | `/history/{chat\_id}` | Retrieve a conversation by ID |

| PATCH | `/history/{chat\_id}` | Update a conversation |

| DELETE | `/history/{chat\_id}` | Delete a conversation |



\### Analytics



| Method | Endpoint | Description |

|---|---|---|

| GET | `/analytics/total-questions` | Get total number of questions |

| GET | `/analytics/questions-today` | Get questions asked today |

| GET | `/analytics/average-answer-length` | Calculate average answer length |

| GET | `/analytics/longest-answer-length` | Get maximum answer length |

| GET | `/analytics/summary` | Retrieve combined analytics |

| GET | `/analytics/most-frequent-questions` | Identify frequently asked questions |

| GET | `/analytics/daily-trends` | Analyze daily question trends |

| GET | `/analytics/answer-length-distribution` | Categorize answers by length |

| GET | `/analytics/average-response-times` | Calculate average generation and response times |



\### Interactive API Documentation



FastAPI automatically generates interactive API documentation.



Open the following URL after starting the application:



```text

http://127.0.0.1:8000/docs

```



\## Database Design



The application uses PostgreSQL to persist conversation history and performance metrics.



\### Table: `chat\_history`



| Column | Data Type | Description |

|---|---|---|

| id | SERIAL PRIMARY KEY | Unique identifier for each conversation |

| question | TEXT NOT NULL | User's question |

| answer | TEXT NOT NULL | AI-generated answer |

| created\_at | TIMESTAMPTZ | Timestamp when the conversation was created |

| generation\_time | DOUBLE PRECISION | Time taken by Gemini to generate an answer |

| response\_time | DOUBLE PRECISION | Measured backend request processing time |



\### Database Features



\- Automatically generated unique IDs using `SERIAL PRIMARY KEY`.

\- Stores timestamps with timezone information.

\- Uses parameterized SQL queries to help prevent SQL injection.

\- Uses PostgreSQL aggregate functions for analytics.

\- Supports searching, filtering, pagination, and sorting.



\## Installation and Setup



\### 1. Clone the repository



```bash

git clone https://github.com/<your-username>/ai-question-answering-api.git

cd ai-question-answering-api

```



\### 2. Create a virtual environment



```bash

python -m venv venv

```



\### 3. Activate the virtual environment



\*\*Windows PowerShell:\*\*



```powershell

.\\venv\\Scripts\\Activate.ps1

```



\### 4. Install dependencies



```bash

pip install fastapi "uvicorn\[standard]" psycopg\[binary] google-genai python-dotenv

```



\### 5. Configure environment variables



Create a `.env` file in the project root:



```env

GEMINI\_API\_KEY=your\_gemini\_api\_key

DATABASE\_URL=postgresql://username:password@localhost:5432/ai\_qa\_db

```



Replace the example values with your actual credentials.



\### 6. Create the PostgreSQL database



Create a PostgreSQL database named `ai\_qa\_db` and create the `chat\_history` table using the schema documented above.



\### 7. Start the application



```bash

python -m uvicorn main:app --reload

```



\### 8. Open API documentation



Visit:



```text

http://127.0.0.1:8000/docs

```



You can now test the API using Swagger UI or Postman.



\## Performance Monitoring



The application tracks two important performance metrics:



\### 1. Generation Time



Measures the time taken by the Google Gemini API to generate an answer.



\### 2. Response Time



Measures the backend endpoint's processing time, including AI generation and the initial database save.



Both metrics are measured using Python's `time.perf\_counter()` for high-resolution elapsed-time measurement.



The application stores these measurements in PostgreSQL and provides an analytics endpoint to calculate average generation and response times.



\### Why Performance Tracking?



\- Understand AI generation latency.

\- Monitor backend processing time.

\- Identify performance bottlenecks.

\- Evaluate application responsiveness.



\## Future Improvements



\- Develop a frontend interface for interacting with the AI assistant.

\- Implement user authentication and authorization.

\- Add document upload and question answering using Retrieval-Augmented Generation (RAG).

\- Introduce automated testing using Pytest.

\- Deploy the application to a cloud platform.

\- Improve API monitoring and performance analytics.



\## Author



Developed as a hands-on project to explore backend development, REST APIs, AI integration, PostgreSQL, and application performance monitoring.

