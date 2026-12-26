# Fusion Analytics

## Project Overview

Fusion Analytics is a business intelligence platform being developed for Luminaire Fusion, a modular kitchen business.

The long-term objective is to build an AI-powered decision support system that transforms validated sales, purchase, customer and inventory data into actionable business insights.

## Current Features

- CSV-based sales data ingestion.
- Revenue, gross profit, gross margin and sales volume analysis.
- Product and category-level performance analysis.
- Interactive Streamlit dashboard with category filtering.
- Data schema and quality validation.
- Exception handling for invalid data.
- Modular Python architecture.
- Automated testing using Pytest.

## Technologies Used

Python, Pandas, NumPy, Matplotlib, Plotly, Streamlit, Pytest and Git.

## Installation and Execution

Create and activate a Python environment:

```bash
conda create -n fusion-analytics python=3.12
conda activate fusion-analytics
```

Install dependencies:

```bash
pip install -r requirements.txt
```

Launch the application:

```bash
streamlit run app.py
```

## Automated Testing

Run the test suite from the project root:

```bash
python -m pytest -v
```

## Future Development Roadmap

- SQL database integration and relational data modelling.
- Backend API development.
- Automated data ingestion and processing.
- AI-powered invoice extraction and generation.
- Natural language business analytics assistant.
- Demand forecasting and inventory optimisation.
- Retrieval-Augmented Generation (RAG).
- AI accuracy evaluation and reliability testing.
- Cloud deployment and production monitoring.

The ultimate goal is to enable business owners to ask questions in natural language and receive accurate, evidence-backed insights derived from validated business data.