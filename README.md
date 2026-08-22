# GitHub Repository Explainer Agent

A local AI agent that scans a repository folder and explains its purpose, structure, technology stack, execution flow, strengths, and potential improvements.

The project combines deterministic file scanning with a LangChain agent and a locally running Qwen model through Ollama. Repository code is read as text and is never executed.

## Key Features

- Analyze a repository stored on the local computer
- Scan commonly used source-code and documentation formats
- Ignore common dependency, build, environment, and secret files
- Limit file size, file count, and preview length
- Explain the likely project purpose and architecture
- Identify important files and technologies
- Suggest practical improvements
- Run the language model locally through Ollama
- Use a Streamlit interface
- Avoid paid API dependencies

## Architecture

```text
Local Repository Path
          |
          v
   Streamlit Interface
          |
          v
    LangChain Agent
          |
          v
 Repository Scanner Tool
          |
          +-- Validate directory
          +-- Ignore sensitive/build files
          +-- Filter supported extensions
          +-- Read limited text previews
          |
          v
    Ollama + Qwen3:8B
          |
          v
 Repository Explanation
```

## Technology Stack

- Python
- LangChain
- LangChain Ollama
- Ollama
- Qwen3:8B
- Streamlit
- pathlib

## Supported File Types

```text
.py, .js, .jsx, .ts, .tsx, .md, .txt, .json,
.yaml, .yml, .toml, .html, .css, .scss, .sql
```

## Scan Limits

To keep prompts manageable, the scanner uses these default limits:

- Maximum files: 20
- Maximum preview per file: 1,000 characters
- Maximum accepted file size: 200 KB

These values can be changed in `main.py`.

## Project Structure

```text
github-repo-explainer-agent/
├── agent.py
├── app.py
├── main.py
├── requirements.txt
├── .gitignore
└── README.md
```

## Local Setup

### Prerequisites

- Python 3.12 or newer
- Git
- Ollama
- A repository cloned onto the local computer

Download Ollama from:

```text
https://ollama.com/download
```

### 1. Clone This Repository

```bash
git clone https://github.com/Diptonil-das/github-repo-explainer-agent.git
cd github-repo-explainer-agent
```

### 2. Create a Virtual Environment

```bash
python3 -m venv .venv
source .venv/bin/activate
```

Windows PowerShell users can activate it with:

```powershell
.venv\Scripts\Activate.ps1
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

### 4. Download the Local Model

```bash
ollama pull qwen3:8b
```

Ensure Ollama is running. If necessary, start it with:

```bash
ollama serve
```

### 5. Start the Application

```bash
streamlit run app.py
```

Open the local address displayed by Streamlit, normally:

```text
http://localhost:8501
```

## How to Use

1. Clone the repository you want to analyze onto your computer.
2. Start Ollama and the Streamlit application.
3. Enter the repository folder path.
4. Select **Explain Repository**.
5. Review the explanation and recommendations.

Example paths:

```text
/Users/your-name/projects/example-repository
```

```text
~/projects/example-repository
```

## Privacy and Safety

- The application analyzes local repository folders only.
- Repository code is read as text and is not executed.
- Common environment files, private-key formats, credentials files, dependency folders, and build folders are ignored.
- File previews are sent only to the locally running Ollama model.
- The ignore rules reduce risk but cannot guarantee that every possible secret filename will be detected. Review a repository before scanning it.

## What This Project Demonstrates

- Building a tool-using AI agent with LangChain
- Integrating a local LLM through Ollama
- Creating deterministic repository-scanning tools
- Applying file filtering and input limits
- Separating scanner, agent, and interface code
- Building interactive AI applications with Streamlit
- Combining structured tool output with LLM explanations

## Current Limitations

- GitHub URLs are not cloned automatically
- Repositories must already exist on the local computer
- Only the first 20 supported files are included
- Only the first 1,000 characters of each file are provided
- Binary files and unsupported formats are skipped
- Explanation quality depends on the available previews and local model
- The application is not a security scanner or complete code-review tool
- Automated tests have not yet been added

## Planned Improvements

- Accept public GitHub repository URLs
- Add repository-tree summaries before content selection
- Rank files by architectural importance
- Add chunking for larger repositories
- Generate downloadable Markdown reports
- Add automated scanner tests
- Support selectable Ollama models
- Add analysis history

## Author

**Diptonil Das**  
Backend & Applied AI Engineer

- [GitHub](https://github.com/Diptonil-das)
- [LinkedIn](https://www.linkedin.com/in/diptonil-das-ai)

---

Built as a portfolio project demonstrating local AI agents, repository analysis, and safe tool-based workflows.
