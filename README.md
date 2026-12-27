![CareFlow Project](assets/project-thumbnail.png)

# CareFlow
### AI-Powered Hospital Operations Intelligence & Decision Support System

CareFlow is a data analytics and decision-support project focused on understanding and improving Emergency Department (ED) operations.

It analyses patient flow, waiting times, demand patterns, operational bottlenecks, and capacity scenarios using data analytics, forecasting, and interactive dashboards.

The project also includes a local AI-powered analytics assistant designed to help users explore operational insights through natural-language questions.

**Project focus:** Hospital operations and resource planning — not medical diagnosis or treatment.

## Problem Statement

Emergency Departments (EDs) handle unpredictable patient arrivals and varying levels of demand. Managing patient flow efficiently is challenging when waiting times increase, resources become constrained, and operational bottlenecks develop.

Without clear operational insights, hospital management may find it difficult to:

- Understand patient arrival and demand patterns.
- Monitor waiting times and length of stay.
- Identify periods of unusually high demand.
- Detect potential operational bottlenecks.
- Evaluate hypothetical capacity-planning scenarios.
- Use historical trends to support demand forecasting.

CareFlow addresses these challenges through data engineering, statistical analysis, forecasting, anomaly detection, interactive dashboards, and a local AI-powered analytics assistant.

The goal is to transform healthcare operations data into understandable insights that can support better-informed operational decisions.

## Project Objectives

The key objectives of CareFlow are:

1. **Patient Flow Analysis:** Analyse patient arrivals, waiting times, length of stay, admissions, and discharge patterns.

2. **Demand Forecasting:** Study historical Emergency Department attendance patterns and forecast future demand.

3. **Anomaly Detection:** Identify unusual waiting-time patterns and potential operational irregularities using statistical methods.

4. **Capacity Planning:** Develop an interactive simulator to explore hypothetical changes in demand and capacity.

5. **Data Engineering:** Build an ETL pipeline to extract, transform, validate, and load healthcare data into MySQL.

6. **Interactive Dashboards:** Develop Power BI and Streamlit interfaces to communicate operational insights.

7. **AI-Powered Analytics:** Integrate a local AI assistant to help users explore verified analytical results through natural-language questions.

## Key Features

### 1. Executive Overview
- Key Emergency Department performance indicators.
- High-level operational summaries.
- Interactive filters and visual insights.

### 2. Patient Flow Analysis
- Patient arrival patterns.
- Waiting-time and length-of-stay analysis.
- Admission and discharge patterns.
- Patient flow performance monitoring.

### 3. Demand Forecasting
- Historical attendance analysis.
- Monthly demand forecasting using Holt-Winters Exponential Smoothing.
- Forecast evaluation and performance comparison.

### 4. Anomaly Monitoring
- Statistical detection of unusual waiting-time observations.
- Identification of potential operational irregularities.
- Anomaly summaries for further investigation.

### 5. Capacity Simulator
- Interactive capacity scenario exploration.
- Adjustable simulation inputs.
- Comparison of hypothetical operational scenarios.

### 6. AI Analytics Assistant
- Natural-language interaction with the analytics application.
- Local LLM integration using Ollama.
- Rule-based fallback when the local model is unavailable.
- Support for exploring operational metrics and insights.

## Technology Stack

| Category | Technologies |
|---|---|
| Programming Language | Python 3.13 |
| Data Manipulation | Pandas, NumPy |
| Database | MySQL 8.0 |
| Data Engineering | Python ETL Pipeline |
| Statistical Analysis | Python-based statistical methods |
| Forecasting | Statsmodels, Holt-Winters Exponential Smoothing |
| Data Visualisation | Matplotlib |
| Business Intelligence | Power BI, DAX |
| Interactive Application | Streamlit |
| AI Integration | Ollama, Llama 3.2 (1B) |
| Version Control | Git, GitHub |

### Supporting Tools
- Visual Studio Code
- MySQL Workbench
- Power BI Desktop

## Data Sources

CareFlow uses two separate healthcare datasets for different analytical purposes.

### 1. NHAMCS 2022 — Emergency Department Data

- **Source:** National Hospital Ambulatory Medical Care Survey (NHAMCS), National Center for Health Statistics (NCHS), CDC, United States.
- **Dataset:** 2022 Emergency Department Public Use File.
- **Format:** Stata (`.dta`).
- **Usage:** Patient-flow analysis, waiting-time analysis, length-of-stay analysis, admission patterns, and operational insights.
- **Data type:** De-identified, survey-based emergency department visit data.

Official source: https://www.cdc.gov/nchs/nhamcs/documentation/index.html

### 2. NHS England — A&E Attendance Data

- **Source:** NHS England, A&E Attendances and Emergency Admissions statistics.
- **Data level:** Monthly, provider-level aggregate data.
- **Provider series:** Cambridge University Hospitals (RGT).
- **Usage:** Historical attendance analysis, time-series modelling, and demand forecasting.
- **Data type:** Monthly aggregate operational statistics.

Official source: https://www.england.nhs.uk/statistics/statistical-work-areas/ae-waiting-times-and-activity/

### Data Handling

- The two datasets are analysed separately because they represent different healthcare systems, populations, and reporting structures.
- NHAMCS supports patient-level visit analysis, while NHS England data supports provider-level monthly forecasting.
- Raw datasets are kept separate from processed analytical outputs.
- Forecasts and hypothetical simulations are clearly distinguished from observed data.

## System Architecture

CareFlow follows a modular data analytics architecture connecting data ingestion, processing, storage, analytics, forecasting, and user-facing applications.

```mermaid
flowchart TD
    A["NHAMCS 2022 Dataset"]
    B["NHS England A&E Data"]

    A --> C["Python ETL Pipeline"]
    B --> D["NHS Data Processing"]

    C --> E["Data Cleaning & Validation"]
    E --> F["MySQL Database"]

    F --> G["Statistical Analysis"]
    D --> H["Time-Series Forecasting"]

    G --> I["Anomaly Detection"]
    G --> J["Power BI Dashboard"]
    G --> K["Streamlit Application"]

    H --> K
    I --> K

    K --> L["AI Analytics Assistant"]
    L --> M["Local Ollama LLM"]
    L --> N["Rule-Based Fallback"]

    K --> O["Capacity Planning Simulator"]
```


## Key Analytical Findings

The analysis of the NHAMCS 2022 Emergency Department dataset produced the following findings:

| Metric | Result |
|---|---:|
| Total ED records analysed | 16,025 |
| Admission rate (unweighted) | 13.24% |
| Admission rate (survey-weighted) | 11.46% |
| Average waiting time (unweighted) | 36.03 minutes |
| Average waiting time (survey-weighted) | 38.15 minutes |
| Median waiting time | 14 minutes |
| Average length of visit (unweighted) | 298.61 minutes |
| Average boarding time | 204.66 minutes |


It should look like this:

```markdown
    K --> O["Capacity Planning Simulator"]

**Why?** Without that closing fence, GitHub may interpret everything after the diagram as part of the diagram's code.


### Additional Observations

- The 10 AM period recorded the highest survey-weighted demand.
- Waiting-time anomaly detection flagged 1,335 records (10.06% of records with valid waiting times) using an IQR-based threshold.
- These statistical outliers are indicators for further investigation, not confirmed operational failures.
- The capacity simulator explores hypothetical changes in operational capacity and their potential effects.

### NHS England Forecasting

A separate time-series analysis was performed using monthly Type 1 A&E attendance data for Cambridge University Hospitals (RGT).

The Holt-Winters Additive model generated these forecasts:

| Forecast Month | Predicted Type 1 Attendances |
|---|---:|
| December 2026 | 12,086 |
| January 2027 | 11,916 |
| February 2027 | 11,697 |

These are model-generated forecasts, not actual attendance figures.

## Repository Structure

```text
CareFlow/
│
├── Data/
│   └── Processed/
│       ├── Forecast_Charts/
│       └── Processed CSV files
│
├── Power BI/
│   └── Careflow Dashboard.pbix
│
├── Python/
│   ├── 01_dataset_inspection.ipynb
│   ├── 02_ETL_Pipeline/
│   ├── 03_Forecasting/
│   ├── 04_Anomaly_Detection/
│   ├── 05_Capacity_Planning/
│   ├── 58_identify_top_error_contributors.py
│   └── 61_generate_final_forecast.py
│
├── SQL/
│   ├── 01_create_database_and_tables.sql
│   ├── 02_enable_local_infile.sql
│   ├── 03_import_data.sql
│   ├── 04_data_validation.sql
│   ├── 05_patient_flow_analysis.sql
│   ├── 06_create_analytics_views.sql
│   └── 07_etl_pipeline_setup_and_verification.sql
│
├── Streamlit_App/
│   ├── app.py
│   ├── ollama_service.py
│   ├── Start_CareFlow.bat
│   └── .streamlit/
│       └── config.toml
│
├── .gitignore
├── requirements.txt
├── requirements-analysis.txt
└── README.md
```

> **Note:** This represents the intended GitHub repository structure. Some local files, including raw datasets, environment secrets, temporary files, logs, and backup scripts, are excluded from GitHub through `.gitignore`. The actual published repository will contain only the files that are committed.

## Prerequisites

### Required for Streamlit Application

| Tool | Purpose |
|---|---|
| Python 3.13 or compatible version | Run the application |
| VS Code or another code editor | Development environment |

### Required for Additional Project Components

| Tool | Purpose |
|---|---|
| MySQL 8.0 | Database and SQL analytics |
| Power BI Desktop | Open and explore the dashboard |
| Ollama | Optional local AI assistant runtime |

## Installation

### 1. Clone the Repository

```bash
git clone https://github.com/Yash47-max/CareFlow.git
cd CareFlow
```

### 2. Create a Virtual Environment

```bash
python -m venv venv
```

### 3. Activate the Virtual Environment

For Windows PowerShell:

```powershell
.\venv\Scripts\Activate.ps1
```

### 4. Install Application Dependencies

```bash
python -m pip install -r requirements.txt
```

### 5. Install Optional Analysis Dependencies

```bash
python -m pip install -r requirements-analysis.txt
```

### 6. Run CareFlow

```bash
cd Streamlit_App
python -m streamlit run app.py --server.address localhost
```

Open your browser and visit:

http://localhost:8501


## Using the AI Analytics Assistant

CareFlow includes an AI Analytics Assistant powered by a locally running language model through Ollama.

### Optional Local AI Setup

1. Install [Ollama](https://ollama.com/).
2. Download the model:

   ```bash
   ollama pull llama3.2:1b
   ```

3. Ensure the Ollama service is running.
4. Start the CareFlow Streamlit application.

The assistant attempts to use the local model. If the model is unavailable, CareFlow can use its rule-based fallback responses.

### Important Limitations

- The local language model may generate incorrect explanations.
- AI-generated responses should be checked against verified analytical results.
- The assistant is intended for operational analytics, not medical advice or clinical decision-making.
- Local model performance depends on the computer's available resources.

## Testing and Validation

CareFlow was checked through practical testing of its main components.

### Data Pipeline
- Verified that the ETL pipeline extracted and processed 16,025 records.
- Verified that 16,025 records were loaded into the MySQL ETL table.
- Checked record counts after loading.

### Streamlit Application
- Checked all six application sections.
- Tested navigation, filters, and CSV download functionality.
- Tested capacity simulator controls and scenario outputs.
- Tested the AI assistant with a sample analytics question.
- Checked the rule-based fallback functionality.

### Power BI Dashboard
- Verified the MySQL data connection.
- Tested dashboard navigation, slicers, and reset functionality.
- Checked the main dashboard pages and visualisations.

**Note:** These are development checks, not a formal software certification or independent clinical validation.

## Project Limitations

The following limitations should be considered when interpreting CareFlow's results:

### Data Limitations
- The NHAMCS 2022 dataset represents a specific survey year and is not a live hospital data feed.
- The NHAMCS dataset contains missing values in several operational fields.
- NHAMCS and NHS England data come from different healthcare systems and reporting structures. They are analysed separately and should not be directly combined.
- NHS England forecasting uses monthly provider-level Type 1 attendance data for Cambridge University Hospitals (RGT), not individual patient records.

### Analytical Limitations
- Statistical anomalies indicate unusual observations and do not automatically confirm operational failures.
- Forecasts are estimates and may not reflect future actual attendance.
- Capacity simulation results represent hypothetical scenarios, not measured real-world improvements.

### Application Limitations
- Role-based views are demonstration features, not production-grade authentication or access control.
- The local AI assistant may produce inaccurate responses and requires verification.
- CareFlow is a portfolio prototype and has not been validated or deployed in a real hospital environment.

## Future Improvements

Potential future enhancements for CareFlow include:

- **Cloud Deployment:** Explore deploying the application and data services using Microsoft Azure.
- **Pipeline Automation:** Introduce scheduled ETL execution and improved pipeline monitoring.
- **Advanced Forecasting:** Experiment with additional time-series models and compare their performance.
- **Improved Anomaly Detection:** Explore more advanced statistical and machine-learning techniques.
- **GenAI Enhancement:** Expand the assistant to use controlled Python analytics functions for more reliable, data-grounded answers.
- **Interactive Reporting:** Improve management reports and automated operational summaries.
- **Testing:** Add automated unit tests and integration tests for critical project components.

These are proposed enhancements and are not claimed as completed features.


## Required Data Files

The Streamlit application uses the following processed CSV files:

| File | Purpose |
|---|---|
| `careflow_curated.csv` | Curated ED visit records |
| `careflow_hourly_demand_profile.csv` | Hourly demand analysis |
| `nhs_rgt_final_forecast.csv` | NHS England forecast results |
| `careflow_wait_time_anomalies.csv` | Waiting-time anomaly results |
| `careflow_capacity_simulation.csv` | Capacity simulation results |
| `careflow_anomaly_triage_summary.csv` | Anomaly and triage summary |

These files are stored locally in:

`Data/Processed/`

**Important:** The raw source datasets are excluded from GitHub. The processed files required by the application must be available in the expected folder for the application to run correctly.


## Example Questions

The AI Analytics Assistant is designed to help users explore operational analytics through natural-language questions.

Example questions include:

- What is the average ED waiting time?
- What is the average length of visit?
- Which hour has the highest patient demand?
- What percentage of visits resulted in hospital admission?
- Explain the waiting-time anomaly results.
- What do the demand forecasts indicate?
- How can I interpret the capacity simulation results?

The availability and accuracy of answers depend on the implemented analytics functions, loaded data, and local AI model.


## Project Status

CareFlow is a functional local portfolio prototype.

| Component | Status |
|---|---|
| Data preparation and cleaning | Completed |
| Python ETL pipeline | Implemented and tested |
| MySQL database | Implemented |
| SQL analytics | Completed |
| Demand forecasting | Implemented |
| Anomaly detection | Implemented |
| Capacity planning simulator | Implemented |
| Power BI dashboard | Completed |
| Streamlit application | Implemented |
| Local AI assistant | Integrated with rule-based fallback |
| GitHub documentation | README review completed; repository publication pending |

The project is developed for learning, demonstration, and portfolio purposes. It is not a production hospital information system.


## Author

**Yash Ramesh Khedekar**

B.Tech Electronics and Telecommunication Engineering Student

Interested in Data Analytics, Business Intelligence, Data Engineering, and AI-powered applications.


**GitHub:** [Yash47-max](https://github.com/Yash47-max)

**Other Project:** [Olist E-Commerce Analytics](https://github.com/Yash47-max/olist-ecommerce-analytics)

