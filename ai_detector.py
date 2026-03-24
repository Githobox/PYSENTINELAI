import pandas as pd
from sklearn.ensemble import IsolationForest
from rich.console import Console
from rich.table import Table

def detect_anomalies():
    console = Console()
    
    # 1. Carichiamo i dati preparati ieri
    df = pd.DataFrame(pd.read_csv("features.csv"))
    
    # Selezioniamo solo le colonne numeriche per l'AI
    X = df[['total_requests', 'error_401', 'unique_resources']]
    
    # 2. Inizializziamo l'Isolation Forest
    # contamination=0.05 significa che ci aspettiamo circa il 5% di anomalie
    model = IsolationForest(contamination=0.05, random_state=42)
    
    # 3. Addestramento e Predizione
    df['anomaly_score'] = model.fit_predict(X)
    
    # Isolation Forest restituisce -1 per le anomalie e 1 per i dati normali
    anomalies = df[df['anomaly_score'] == -1]
    
    # 4. Output professionale con Rich
    table = Table(title="🚨 Rilevamento Anomalie PySentinel AI")
    table.add_column("Indirizzo IP", style="cyan")
    table.add_column("Richieste Totali", style="magenta")
    table.add_column("Errori 401", style="red")
    table.add_column("Stato", style="bold yellow")

    for _, row in anomalies.iterrows():
        table.add_row(
            str(row['ip']), 
            str(row['total_requests']), 
            str(row['error_401']), 
            "⚠️ SOSPETTO ATTACCO"
        )

    console.print(table)
    
    if anomalies.empty:
        console.print("[green]✅ Nessuna anomalia rilevata. Sistema sicuro.[/green]")

if __name__ == "__main__":
    detect_anomalies()