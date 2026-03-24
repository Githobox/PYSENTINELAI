import pandas as pd
import re

def parse_logs(file_path):
    print(f"📊 Analisi di {file_path} in corso...")
    
    # Regex per estrarre IP e Status Code dai log
    log_pattern = r'(?P<ip>\d+\.\d+\.\d+\.\d+).*?"\w+ (?P<resource>.*?) HTTP/1.1" (?P<status>\d+)'
    
    data = []
    with open(file_path, "r") as f:
        for line in f:
            match = re.search(log_pattern, line)
            if match:
                data.append(match.groupdict())
    
    # Creazione DataFrame
    df = pd.DataFrame(data)
    df['status'] = df['status'].astype(int)
    
    # Feature Engineering: raggruppiamo per IP
    features = df.groupby('ip').agg(
        total_requests=('ip', 'count'),
        error_401=('status', lambda x: (x == 401).sum()),
        unique_resources=('resource', 'nunique')
    ).reset_index()
    
    print("✅ Tabella Features creata:")
    print(features.head())
    return features

if __name__ == "__main__":
    features_df = parse_logs("access.log")
    # Salviamo i dati pronti per l'AI di domani
    features_df.to_csv("features.csv", index=False)