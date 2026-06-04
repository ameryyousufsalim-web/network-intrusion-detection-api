import random
import pandas as pd


def generate_network_traffic_data(rows=1000):
    data = []

    protocols = ["tcp", "udp", "icmp"]
    services = ["http", "ssh", "ftp", "dns", "smtp"]

    for _ in range(rows):
        protocol = random.choice(protocols)
        service = random.choice(services)

        duration = random.randint(0, 500)
        src_bytes = random.randint(0, 10000)
        dst_bytes = random.randint(0, 10000)
        failed_logins = random.randint(0, 8)
        connection_count = random.randint(1, 200)
        same_srv_rate = round(random.uniform(0, 1), 2)

        is_suspicious = 0

        if service == "ssh" and failed_logins >= 4:
            is_suspicious = 1

        if connection_count > 120 and same_srv_rate < 0.3:
            is_suspicious = 1

        if src_bytes > 8000 and dst_bytes < 500:
            is_suspicious = 1

        data.append({
            "duration": duration,
            "protocol": protocol,
            "service": service,
            "src_bytes": src_bytes,
            "dst_bytes": dst_bytes,
            "failed_logins": failed_logins,
            "connection_count": connection_count,
            "same_srv_rate": same_srv_rate,
            "label": is_suspicious
        })

    return pd.DataFrame(data)


if __name__ == "__main__":
    df = generate_network_traffic_data(rows=1000)
    df.to_csv("data/network_traffic.csv", index=False)

    print("Dataset created successfully.")
    print("Saved to: data/network_traffic.csv")
    print(df.head())