from datetime import datetime, timedelta

class ReportProcessor:
    """
    Handles data aggregation and sliding window logic for the 30-day report.
    This class converts raw review lists into a frequency matrix.
    """
    def __init__(self, data):
        self.data = data

    def get_trend_data(self, end_date_str):
        """
        Creates a dictionary where keys are topics and values are 
        dictionaries mapping dates to the count of reviews for that topic.
        """
        # 1. Parse the end date (T)
        try:
            end_date = datetime.strptime(end_date_str, '%Y-%m-%d')
        except ValueError:
            print(f"Error: Invalid date format {end_date_str}. Use YYYY-MM-DD.")
            return {}, []

        # 2. Generate the 30-day window (T-29 to T)
        # We use a list to maintain chronological order in the final CSV columns
        dates = []
        for i in range(29, -1, -1):
            date_obj = end_date - timedelta(days=i)
            dates.append(date_obj.strftime('%Y-%m-%d'))
        
        # 3. Initialize the Matrix
        matrix = {}

        # 4. Aggregate counts
        for row in self.data:
            review_date = row.get('date')
            topic = row.get('topic', 'Unclassified')
            
            # Only count if the review falls within our 30-day window
            if review_date in dates:
                if topic not in matrix:
                    # Pre-fill all dates with 0 for this topic to ensure a full matrix
                    matrix[topic] = {d: 0 for d in dates}
                
                matrix[topic][review_date] += 1
        
        return matrix, dates