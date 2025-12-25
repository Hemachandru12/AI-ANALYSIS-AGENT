import os
import csv
from src import load_local_reviews, TopicAgent, ReportProcessor

class AppConfig:
    """Manages application settings without load_dotenv magic."""
    @staticmethod
    def get_api_key():
        # Retrieves from OS environment directly
        key = os.environ.get("GEMINI_API_KEY")
        if not key:
            raise ValueError("CRITICAL: GEMINI_API_KEY is not set in the environment.")
        return key

def run_pipeline():
    os.makedirs('output', exist_ok=True)
    
    # Validation at startup - Fail Fast principle
    api_key = AppConfig.get_api_key()
    
    # 1. Ingest Data
    reviews = load_local_reviews('swiggy_reviews_june_2024.csv')
    if not reviews:
        return

    # 2. Agentic AI Classification
    agent = TopicAgent(api_key=api_key)
    print("AI Agent is analyzing trends...")
    for row in reviews:
        row['topic'] = agent.classify_review(row['content'])

    # 3. Process Sliding Window
    processor = ReportProcessor(reviews)
    matrix, dates = processor.get_trend_data('2024-06-30')

    # 4. Save Final CSV
    output_path = 'output/trend_analysis_report.csv'
    with open(output_path, 'w', newline='', encoding='utf-8') as f:
        writer = csv.writer(f)
        writer.writerow(['Topic'] + dates)
        for topic, counts in matrix.items():
            writer.writerow([topic] + [counts[d] for d in dates])

    print(f"SUCCESS: Report saved to {output_path}")

if __name__ == "__main__":
    run_pipeline()