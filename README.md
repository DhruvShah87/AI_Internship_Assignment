# AI_Internship_Assignment [Dhruv Shah]

# Bugs Fixed

## 1) Basic
1. **Dependency Conflicts**  
   **Issue:** The `requirements.txt` file listed many packages with strict version numbers, which caused conflicts during installation.  
   **Fix:** Removed unnecessary version constraints and retained only the main packages. Allowed `pip` to manage compatible versions of dependencies automatically.

## 2) Tools (tools.py)
1. **Incorrect Import**  
   **Issue:** The code attempted to import `SerperDevTool` using `from crewai_tools.tools.serper_dev_tool import SerperDevTool`, which caused import errors.  
   **Fix:** Updated the import statement to `from crewai_tools import SerperDevTool`, which correctly references the package structure.

2. **Incorrect PDF Loader**  
   **Issue:** The code used `PDFLoader` for extracting data from PDFs, which was incorrect and caused runtime errors. Additionally, the import for the correct loader was missing.  
   **Fix:** Replaced `PDFLoader` with `PyPDFLoader` and added the necessary import statement to ensure proper PDF data extraction.

3. **Tool Class Structure**  
   **Issue:** Tools in CrewAI are required to inherit from `BaseTool`, and implement the `_run` method. Our tools did not follow this structure, leading to inconsistencies and potential runtime issues.  
   **Fix:** Updated all tools to inherit from `BaseTool`, and implemented the `_run` method, ensuring alignment with CrewAI standards and industry best practices.

## 3) Agents (agents.py)
1. **LLM Initialization**  
   **Issue:** The `llm` object was not properly initialized, and the necessary import was missing, which caused errors when agents tried to use the language model.  
   **Fix:** Added the missing import and correctly initialized the `llm` object using the Gemini Flash model to ensure proper functionality.
   
2. **Incorrect Agent Import**  
   **Issue:** The code attempted to import `Agent` using `from crewai.agents import Agent`, which caused import errors.  
   **Fix:** Updated the import statement to `from crewai import Agent` to correctly reference the package structure.
   
3. **Misleading Agent Metadata**  
   **Issue:** The `role`, `goal`, and `backstory` of each agent were misleading, which caused agents to produce inaccurate or irrelevant outputs.  
   **Fix:** Updated the `role`, `goal`, and `backstory` for each agent to be accurate and meaningful, ensuring that users receive correct and relevant results.

4. **Incorrect Delegation Setting**  
   **Issue:** The `allow_delegation` attribute was set to `True` for some agents, which could cause unintended behavior since each agent has a distinct functionality.  
   **Fix:** Updated `allow_delegation` to `False` for all agents to ensure they operate independently according to their specific roles.
   
5. **Tool Functionality Placement**  
   **Issue:** The code was using tool functionalities directly within the Tasks module, which was not appropriate and caused structural inconsistencies.  
   **Fix:** Moved the sections where tool functionalities were being used from Tasks to Agents, ensuring proper separation of responsibilities and a cleaner project structure.
   
6. **Incorrect Tool Assignment**  
   **Issue:** Tools were incorrectly attached to agents, causing agents to have functionalities they shouldn't have and not have functionalities they need.  
   **Fix:** Reviewed and reassigned tools to ensure each agent has the correct set of tools corresponding to its intended functionality.

## 4) Tasks (tasks.py)
1. **Misleading Task Descriptions and Expected Output**  
   **Issue:** The `description` and `expected_output` for tasks were misleading, which caused tasks to execute incorrectly or produce unexpected results.  
   **Fix:** Updated the `description` and `expected_output` fields to be query oriented and clear, ensuring that each task executes as intended.
   
2. **Incorrect Agent Assignment to Tasks**  
   **Issue:** Tasks were assigned to agents that did not have the capability to perform them, resulting in failures or incorrect outputs.  
   **Fix:** Reassigned tasks to the correct agents, ensuring that each task is handled by an agent with the appropriate capabilities.

## 5) Main (main.py)
1. **Incomplete Crew Initialization**  
   **Issue:** The `Crew` object for financial tasks was initialized with only a single agent and task, which prevented other agents and tasks from being included in the workflow.  
   **Fix:** Added the remaining agents and tasks to the `Crew` initialization to ensure that the full workflow executes as intended.
   
2. **Function Name Conflict**  
   **Issue:** The function `analyze_financial_document` had the same name as an agent, which caused naming conflicts and potential runtime errors.  
   **Fix:** Renamed the function to avoid overlap, ensuring clear distinction between agent names and function names.
   
3. **Missing Parameter in Crew Kickoff**  
   **Issue:** The `kickoff` method was called as `financial_crew.kickoff({'query': query})` without including the `file_path` parameter, which caused incomplete execution of tasks requiring the file path.  
   **Fix:** Updated the call to include `file_path` as a parameter, ensuring that all required data is passed correctly during execution.

4. **Missing APIs for Investment Advice and Risk Assessment**  
   **Issue:** The project did not include dedicated APIs for providing investment advice and risk assessment, limiting the functionality of the application.  
   **Fix:** Implemented new API endpoints for **Investment Advice** and **Risk Assessment**, enabling users to query financial insights through the system.

# API Documentation

## 1) Analyze Document

**Endpoint:**  
`POST /analyze`

**Description:**  
Uploads and analyzes a financial document (PDF) to provide comprehensive investment insights and recommendations.

**Request Parameters:**

- **Form Data**
  - `file` (UploadFile, required): The PDF document to be analyzed.  
  - `query` (string, optional): A custom query or instruction for analysis.  
    - Default: `"Analyze this financial document for investment insights"`

**Response (200 OK):**
```json
{
  "status": "success",
  "query": "Analyze this financial document for investment insights",
  "analysis": "Detailed analysis and recommendations text here",
  "file_processed": "yourfile.pdf"
}
```

**Response (500 Error):**
```json
{
  "detail": "Error processing financial document: <error_message>"
}
```

## 2) Investment Advice

**Endpoint:**  
`POST /advice`

**Description:**  
Provides tailored investment advice by analyzing the uploaded financial document. The endpoint uses the investment advisor agent to extract actionable recommendations.

**Request Parameters:**

- **Form Data**
  - `file` (UploadFile, required): The PDF document to be analyzed.  
  - `query` (string, optional): A custom query or instruction for analysis.  
    - Default: `"Review the financial document in detail and provide structured investment advice, including potential opportunities, risks, and a recommended course of action."`

**Response (200 OK):**
```json
{
  "status": "success",
  "query": "Review the financial document in detail and provide structured investment advice, including potential opportunities, risks, and a recommended course of action.s",
  "analysis": "Detailed investment advice",
  "file_processed": "yourfile.pdf"
}
```

**Response (500 Error):**
```json
{
  "detail": "Error processing financial document: <error_message>"
}
```

## 3) Risk Assessment

**Endpoint:**  
`POST /assess`

**Description:**  
This endpoint analyzes a financial document to identify and assess potential risks that may impact financial stability or decision-making.

**Request Parameters:**

- **Form Data**
  - `file` (UploadFile, required): The PDF document to be analyzed.  
  - `query` (string, optional): A custom query or instruction for analysis.  
    - Default: `"Based on the information provided in the financial document, analyze and assess the potential risks that may impact financial stability or decision-making."`

**Response (200 OK):**
```json
{
  "status": "success",
  "query": "Based on the information provided in the financial document, analyze and assess the potential risks that may impact financial stability or decision-making.",
  "analysis": "Detailed risk assessment",
  "file_processed": "yourfile.pdf"
}
```

**Response (500 Error):**
```json
{
  "detail": "Error processing financial document: <error_message>"
}
```

# How to Run

Follow these steps to set up and run the project locally.

### 1) Clone the repository
```bash
git clone https://github.com/DhruvShah87/Wingify_AI_Internship_Assignment
```

### 2) Create and activate a virtual environment
**macOS/Linux**
```bash
python3 -m venv .venv
source .venv/bin/activate
```

**Windows** (powershell)
```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
```

### 3) **Install dependencies**
   ```bash
   pip install -r requirements.txt

```

### 4) **Configure environment variables**
   - Create a `.env` file in the project root with:
     ```env
     GEMINI_API_KEY=your_gemini_api_key_here
     ```
   - To use another LLM, update the initialization in the `agents` file and add the relevant API key(s) in `.env`.

### 5) **Start the server**
   ```bash
   uvicorn main:app --reload --port 8000
```

### 6) **Access the API**
   - Open [http://localhost:8000/docs](http://localhost:8000/docs) in your browser.
   - Go to any POST API.  
   - Upload a **PDF file**.  
   - Enter your **query**.
   - Execute the request to see the results.













