# Customer Feedback Classifier

A Python-based customer feedback classification pipeline powered by Google's Gemini API. It processes customer feedback, classifies sentiment and priority, generates structured JSON responses, validates the results using Pydantic, and exports the classified data to CSV.

## Project Overview

Customer feedback often contains valuable information about delivery issues, payment problems, product quality, and customer support experiences.

This project uses an LLM to automatically analyse customer feedback and transform unstructured text into structured, actionable data.

### Key Features

- Load customer feedback from CSV files using Pandas.
- Clean and preprocess input data.
- Integrate Google's Gemini API for AI-powered classification.
- Generate structured JSON responses using a defined schema.
- Validate AI-generated responses using Pydantic.
- Classify sentiment, category, and priority.
- Flag feedback requiring human review.
- Export classified results into a CSV file.

## Architecture
![Customer Feedback Classifier Architecture](Architecture.png)


```text
Customer Feedback CSV
        |
        v
Data Loading & Cleaning
      (Pandas)
        |
        v
Prompt Construction
        |
        v
Google Gemini API
        |
        v
Structured JSON Response
        |
        v
Pydantic Validation
        |
        v
Python Data Processing
        |
        v
Classified Output CSV
```

## Classification Fields

| Field | Description |
|---|---|
| sentiment | Positive, Negative, Neutral |
| category | Delivery, Payment, Product, Support |
| priority | Low, Medium, High |
| summary | Short summary of customer feedback |
| human_review | Whether human intervention is required |

## Tech Stack

- **Python 3.10**
- **Google Gemini API**: LLM integration
- **Google Gen AI SDK**: API communication
- **Pandas**: Data loading and processing
- **Pydantic**: Structured output validation
- **python-dotenv**: Environment variable management

## Project Structure

```text
customer-feedback-classifier/
│
├── data/
│   ├── input/
│   │   └── feedback.csv
│   └── output/
│       └── classified_feedback.csv
│
├── src/
│   ├── __init__.py
│   ├── classifier.py
│   ├── data_loader.py
│   ├── llm_client.py
│   └── schemas.py
│
├── .env.example
├── .gitignore
├── main.py
├── requirements.txt
└── README.md
```

## Getting Started

### 1. Clone the repository

```bash
git clone https://github.com/YOUR_USERNAME/customer-feedback-classifier.git

cd customer-feedback-classifier
```

### 2. Create a virtual environment

```bash
python3.10 -m venv .venv

source .venv/bin/activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure the Gemini API key

Create an API key through [Google AI Studio](https://aistudio.google.com/apikey).

Create a `.env` file in the project root:

```env
GEMINI_API_KEY=your_api_key_here
```

Never commit your actual API key to GitHub.

### 5. Prepare input data

Place your customer feedback CSV file at:

```text
data/input/feedback.csv
```

The input CSV should contain:

```csv
customer_id,feedback
101,"The delivery was very fast and the product quality is excellent."
102,"My payment was deducted but I never received an order confirmation."
```

### 6. Run the application

```bash
python main.py
```

### 7. View the results

The classified results are saved to:

```text
data/output/classified_feedback.csv
```

## Example Classification

**Input:**

> My payment was deducted but I never received an order confirmation.

**Structured AI Output:**

```json
{
  "sentiment": "Negative",
  "category": "Payment",
  "priority": "High",
  "summary": "Payment deducted without order confirmation",
  "human_review": true
}
```

## Future Improvements

- Add retry logic and exponential backoff for API failures.
- Introduce structured logging and error tracking.
- Add batch processing and controlled concurrency.
- Track API token usage and processing costs.
- Add automated tests for classification and validation.
- Build a dashboard for customer feedback analytics.
- Introduce configurable business rules for priority assignment.

## Security

- API credentials are managed through environment variables.
- `.env` is excluded from Git using `.gitignore`.
- Synthetic customer feedback is used for development and testing.

## License

This project is available for educational and demonstration purposes.
