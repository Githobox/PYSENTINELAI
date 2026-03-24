import random
import os
from datetime import datetime

LOG_FILE = "access.log"

def generate_fake_logs(num_lines=1000):
    ips = ["192.168.1.10", "192.168.1.15", "10.0.0.5", "172.16.0.2"]
    attack_ips = ["185.22.45.1", "92.112.33.4"] # IP "sospetti"
    
    print(f"🚀 Generazione di {num_lines} righe di log in corso...")
    
    with open(LOG_FILE, "w") as f:
        for _ in range(num_lines):
            # 90% traffico normale, 10% attacchi simulati
            is_attack = random.random() < 0.1
            ip = random.choice(attack_ips if is_attack else ips)
            dt = datetime.now().strftime('%d/%b/%Y:%H:%M:%S')
            
            if is_attack:
                method = "POST"
                resource = "/admin/login"
                status = 401 # Unauthorized
            else:
                method = "GET"
                resource = random.choice(["/home", "/products", "/about", "/contact"])
                status = 200 # OK
            
            size = random.randint(150, 5000)
            log_line = f'{ip} - - [{dt}] "{method} {resource} HTTP/1.1" {status} {size}\n'
            f.write(log_line)
            
    print(f"✅ Fatto! Creato il file: {os.path.abspath(LOG_FILE)}")

if __name__ == "__main__":
    generate_fake_logs()