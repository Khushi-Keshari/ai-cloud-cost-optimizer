# AI-Powered Cloud Cost Optimizer

An AI-powered, budget-aware cloud cost optimization tool that analyzes synthetic cloud billing data and generates actionable recommendations to reduce infrastructure expenses.

## Project Overview

The AI-Powered Cloud Cost Optimizer helps developers and organizations understand their estimated cloud infrastructure expenses and identify opportunities for cost savings.

Users provide a plain-English project description, including the application requirements, technology stack, and monthly budget.

The system uses a Large Language Model (LLM) through the Groq API to generate a structured project profile and realistic synthetic cloud billing records. It then analyzes the billing data and generates a detailed cost optimization report with actionable recommendations.

## Key Features

- **Project Profile Generation:** Converts plain-English project descriptions into structured JSON profiles.
- **Synthetic Billing Generation:** Generates realistic, budget-aware cloud billing records.
- **Cost Analysis:** Calculates total monthly expenses, service-wise costs, and budget variance.
- **AI-Powered Recommendations:** Generates actionable recommendations with estimated savings, risk levels, and implementation steps.
- **Budget Monitoring:** Identifies whether estimated cloud spending exceeds the defined monthly budget.
- **JSON Validation:** Uses Pydantic to validate generated data.
- **Project Management:** Supports creating new projects and archiving previous project data.
- **Menu-Driven CLI:** Provides an interactive command-line interface.

## Technology Stack

| Technology | Purpose |
|---|---|
| Python 3.12 | Core programming language |
| Groq API | LLM integration |
| GPT-OSS 120B | Configured language model |
| Pydantic | Data validation |
| Requests | API communication |
| Python-dotenv | Environment variable management |
| Pytest | Automated testing |
| JSON | Structured data storage |

## Project Architecture

```text
ai-cloud-cost-optimizer/
│
├── archive/
│   └── Previous project data
│
├── data/
│   ├── project_description.txt
│   ├── project_profile.json
│   ├── mock_billing.json
│   └── cost_optimization_report.json
│
├── src/
│   ├── llm/
│   │   └── client.py
│   │
│   ├── models/
│   │   └── schemas.py
│   │
│   ├── modules/
│   │   ├── profile_generator.py
│   │   ├── billing_generator.py
│   │   ├── cost_analyzer.py
│   │   └── project_manager.py
│   │
│   ├── utils/
│   │   ├── file_handler.py
│   │   └── logger.py
│   │
│   ├── cli.py
│   ├── config.py
│   └── main.py
│
├── tests/
│   ├── test_billing_generator.py
│   ├── test_cli.py
│   ├── test_cost_analyzer.py
│   ├── test_profile_generator.py
│   ├── test_project_manager.py
│   └── test_schemas.py
│
├── .env.example
├── .gitignore
├── requirements.txt
├── test.py
└── README.md
```

## Installation and Setup

### 1. Clone the repository

```bash
git clone https://github.com/Khushi-Keshari/ai-cloud-cost-optimizer.git
cd ai-cloud-cost-optimizer
```

### 2. Create a virtual environment

```bash
python -m venv venv
```

### 3. Activate the virtual environment

For Windows PowerShell:

```powershell
.\venv\Scripts\Activate.ps1
```

### 4. Install dependencies

```bash
pip install -r requirements.txt
```

### 5. Configure environment variables

Create a `.env` file in the project root using `.env.example` as a template.

Add your Groq API key locally:

```env
LLM_API_KEY=your_groq_api_key_here
LLM_MODEL=openai/gpt-oss-120b
```

Never upload your actual `.env` file or API key to GitHub.

### 6. Run the application

From the project root:

```bash
python -m src.main
```

## Application Workflow

The application provides an interactive command-line menu:

1. Enter New Project Description
2. Generate Project Profile
3. Generate Synthetic Billing Data
4. Generate Complete Cost Optimization Report
5. Exit

### Complete Workflow

1. User enters a project description.
2. The LLM generates a structured project profile.
3. Synthetic cloud billing records are generated.
4. The cost analyzer calculates total expenses and service-wise costs.
5. The LLM generates cost optimization recommendations.
6. The final report is saved as a JSON file.

## Generated Output Files

The application generates the following files in the `data/` directory:

| File | Description |
|---|---|
| `project_description.txt` | User-provided project description |
| `project_profile.json` | Structured project profile |
| `mock_billing.json` | Synthetic cloud billing records |
| `cost_optimization_report.json` | Detailed cost analysis and recommendations |

## Cost Optimization Report

The report includes:

- Project name and billing month
- Total monthly cloud cost
- Monthly budget
- Budget variance
- Budget status
- Service-wise cost breakdown
- High-cost services
- AI-generated optimization recommendations
- Estimated monthly savings
- Risk levels
- Implementation steps
- Applicable cloud providers
- Optimization summary

## Testing

Automated tests are implemented using Pytest.

Run the complete test suite:

```bash
python -m pytest .\tests\ -v
```

The project has successfully passed **22 automated tests** during development.

Tests cover:

- Project profile validation
- Billing record validation
- Cost calculation and report generation
- Invalid LLM responses
- Project management operations
- CLI workflow validation

The automated tests use mocks where appropriate, avoiding unnecessary real API calls.

## Important Notes and Limitations

- Billing records are synthetic and do not represent actual cloud provider invoices.
- Cost optimization savings are estimates and should be validated before implementing infrastructure changes.
- The application currently uses the Groq API.
- API availability and usage limits depend on the provider's service terms.
- Recommendations should be reviewed by an engineer before applying them to production infrastructure.

## Future Enhancements

- Integration with real AWS, Azure, and Google Cloud billing APIs.
- Interactive cost visualization dashboards.
- Historical cost analysis and forecasting.
- Automated cost anomaly detection.
- Advanced multi-cloud optimization strategies.

## Tools Used

- Python and Visual Studio Code
- Groq API
- Git and GitHub

## Sample Outputs

This section demonstrates the application's actual execution and generated outputs.

### 1. CLI Main Menu

![CLI Main Menu](screenshots/cli_menu.png)

### 2. Generated Project Profile

![Generated Project Profile](screenshots/project_profile.png)

### 3. Synthetic Billing Data

![Synthetic Billing Data](screenshots/billing_data.png)

### 4. Cost Optimization Report

![Cost Optimization Report](screenshots/cost_report.png)

## Author

**Khushi Keshari**

GitHub: [Khushi-Keshari](https://github.com/Khushi-Keshari)

Project Repository: [AI-Powered Cloud Cost Optimizer](https://github.com/Khushi-Keshari/ai-cloud-cost-optimizer)
