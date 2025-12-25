import csv
import os

def load_local_reviews(filename):
    # Absolute path calculation
    current_dir = os.path.dirname(os.path.abspath(__file__))
    project_root = os.path.dirname(current_dir)
    file_path = os.path.join(project_root, 'data', filename)

    if not os.path.exists(file_path):
        print(f"CRITICAL ERROR: File not found at {file_path}")
        return []

    reviews = []
    with open(file_path, mode='r', encoding='utf-8') as f:
        reader = csv.DictReader(f)
        for row in reader:
            reviews.append(row)
    return reviews