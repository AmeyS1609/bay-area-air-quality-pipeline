# Bay Area Air Quality & Weather Pipeline

A Python-based data engineering project for collecting, processing, analyzing, and visualizing weather and air-quality data across the San Francisco Bay Area.

## Project Status

🚧 In development — Winter Break 2026–2027

**Current milestone:** Initial weather and air-quality data ingestion implemented for San Jose, California.

## Overview

This project aims to build an end-to-end data pipeline that retrieves weather and air-quality information, validates and cleans the data, stores historical records, and makes the results accessible for analysis.

The project is being developed incrementally as part of my preparation for CS 122, software engineering, and data engineering work.

## Implemented Features

- Retrieve one day of hourly weather forecast data for San Jose using Open-Meteo.
- Retrieve hourly air-quality forecast data using the Open-Meteo Air Quality API.
- Construct HTTP GET requests using query parameter dictionaries.
- Configure request timeouts and check HTTP response status.
- Deserialize JSON responses into Python dictionaries.
- Represent geographic coordinates using tuples.
- Track unique cities using sets.
- Extract hourly measurements into Python lists.
- Manage dependencies using pip, virtual environments, and requirements.txt.
- Verify initial ingestion functionality through manual testing.

## Currently Supported Data

| Measurement | Unit | Source |
|---|---|---|
| Hourly timestamps | ISO 8601 | Open-Meteo |
| Temperature | °C | Weather API |
| Relative humidity | % | Weather API |
| PM2.5 | µg/m³ | Air Quality API |
| PM10 | µg/m³ | Air Quality API |
| US Air Quality Index | Unitless | Air Quality API |

The current implementation retrieves 24 hourly readings for a normal forecast day using the America/Los_Angeles time zone.

## Planned Features

- Expand data collection to multiple Bay Area cities.
- Integrate EPA AirNow sensor observations.
- Clean, validate, and transform raw data.
- Export results to JSON and CSV.
- Store historical records in PostgreSQL.
- Implement safe-to-rerun ETL operations.
- Add automated data-quality checks.
- Implement exception handling and request retries.
- Build a Python command-line interface.
- Develop a Flask API and dashboard.
- Analyze historical trends with NumPy and pandas.
- Visualize findings with Matplotlib.
- Train and evaluate a PyTorch forecasting model.
- Automate daily ingestion with GitHub Actions.
- Add automated tests, containerization, and deployment support.

## Technology Stack

### Currently Used

| Technology | Purpose |
|---|---|
| Python 3 | Core programming language |
| requests | HTTP requests and API consumption |
| Open-Meteo | Weather and air-quality forecast data |
| JSON | Structured data exchange |
| pip | Dependency management |
| venv | Python dependency isolation |
| Git and GitHub | Version control and feature development |

### Planned Technologies

| Technology | Purpose |
|---|---|
| EPA AirNow | Additional sensor observations |
| PostgreSQL | Persistent data storage |
| NumPy and pandas | Data processing and analysis |
| Matplotlib | Data visualization |
| Flask | Web API and dashboard |
| pytest | Automated testing |
| PyTorch | Machine learning and forecasting |
| GitHub Actions | CI/CD and scheduled ingestion |
| Docker | Containerization |

Technologies will be introduced progressively as the project develops.

## Project Structure

```text
bay-area-air-quality-pipeline/
├── src/
│   └── ingest.py
├── main.py
├── requirements.txt
├── .gitignore
└── README.md
```

The `src/ingest.py` script contains the initial weather and air-quality data ingestion implementation.

The directory structure will evolve as the project introduces functions, modules, tests, persistent storage, and additional features.

## Getting Started

### Prerequisites

- Python 3
- Git
- Internet connection

The current Open-Meteo integration does not require an API key for its public noncommercial endpoints.

### 1. Clone the Repository

Clone this repository using GitHub and navigate to the project directory.

### 2. Create a Virtual Environment

```bash
python3 -m venv .venv
```

### 3. Activate the Virtual Environment

macOS/Linux:

```bash
source .venv/bin/activate
```

Windows PowerShell:

```powershell
.venv\Scripts\Activate.ps1
```

### 4. Install Dependencies

```bash
python -m pip install -r requirements.txt
```

### 5. Run the Data Ingestion Program

From the project root:

```bash
python src/ingest.py
```

The program retrieves hourly weather and air-quality forecast data for San Jose and extracts the requested measurements into Python collections.

### 6. Deactivate the Environment

```bash
deactivate
```

## Data Pipeline Architecture

Current implementation:

```text
Weather API          Air Quality API
     |                      |
     +----------+-----------+
                |
          HTTP Requests
                |
          JSON Responses
                |
       Python Dictionaries
                |
       Hourly Reading Lists
```

Future architecture:

```text
External Data Sources
         |
     Extraction
         |
Cleaning and Validation
         |
   Transformation
         |
 PostgreSQL Storage
         |
    +----+-----+
    |          |
 Analysis    Flask API
    |          |
    +----+-----+
         |
    Visualization
         |
Machine Learning and Forecasting
```

## Testing and Validation

The initial implementation has passed the following manual verification checks.

| Test | Status |
|---|---|
| Program executes without errors | Passed |
| Both API requests return HTTP 200 | Passed |
| JSON responses deserialize into dictionaries | Passed |
| Weather lists contain 24 hourly elements | Passed |
| Air-quality lists contain 24 hourly elements | Passed |
| Weather and air-quality timestamps match | Passed |
| Measurements are extracted from the correct keys | Passed |
| Repeated program execution succeeds | Passed |
| Virtual environment and credentials are excluded from Git | Passed |

**Manual verification: 9/9 checks passed.**

Automated unit tests, integration tests, missing-value handling, and retry mechanisms will be introduced in subsequent development milestones.

## Data Sources

### Open-Meteo

- Website: https://open-meteo.com/
- Weather API documentation: https://open-meteo.com/en/docs
- Air Quality API documentation: https://open-meteo.com/en/docs/air-quality-api

Currently used endpoints:

```text
https://api.open-meteo.com/v1/forecast

https://air-quality-api.open-meteo.com/v1/air-quality
```

The current implementation uses Open-Meteo forecast and model-based data rather than direct observations from individual monitoring stations.

Weather data is provided by Open-Meteo. Air-quality forecast data is provided through Open-Meteo using Copernicus Atmosphere Monitoring Service (CAMS) data.

Applicable data licensing, attribution requirements, and usage conditions must be respected.

### EPA AirNow — Planned Integration

- Website: https://www.airnow.gov/

AirNow sensor observations will be integrated in a future development milestone.

## Development Approach

The project follows incremental development and feature-based Git workflows:

1. Learn the required Python and engineering concepts.
2. Create a dedicated feature branch.
3. Independently implement the assigned feature.
4. Perform testing and verification.
5. Review code quality and edge cases.
6. Make small, meaningful Git commits.
7. Create and review a pull request.
8. Merge completed functionality into the main branch.

The main branch is intended to contain stable, working functionality.

## Engineering Principles

- Incremental development
- Dependency isolation
- Reproducible environments
- Separation of concerns
- Readable and maintainable code
- Appropriate data structures
- Reliable API communication
- Data validation and quality
- Meaningful version control
- Secure credential management

## Roadmap

- [x] Initial Python setup
- [x] Virtual environment and dependency management
- [x] Weather API integration
- [x] Air-quality API integration
- [x] Initial Python data organization
- [x] Manual ingestion verification
- [ ] Modular architecture and reusable functions
- [ ] Data cleaning and unit conversion
- [ ] JSON and CSV export
- [ ] CLI and automated tests
- [ ] Exception handling and retries
- [ ] Multi-city data collection
- [ ] PostgreSQL data storage
- [ ] Safe-to-rerun ETL operations
- [ ] Data-quality reporting
- [ ] EPA AirNow integration
- [ ] Flask API and dashboard
- [ ] Historical data analysis and visualization
- [ ] Automated daily ingestion
- [ ] PyTorch forecasting model
- [ ] Docker and deployment

## Author

**Amey Sirdeshpande**

Computer Science — San José State University

## Disclaimer

This is an educational software engineering and data engineering project.

The system is not intended to provide official health guidance or replace authoritative air-quality monitoring services. Forecast data may differ from actual environmental conditions.