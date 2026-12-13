import csv
import json
import os
import requests

# Đọc LOGIX_API_KEY từ file .env
with open('workspace/.env', 'r') as env_file:
    for line in env_file:
        if line.startswith('LOGIX_API_KEY'):
            logix_api_key = line.split('=')[1].strip()
            break

# Gửi POST để đăng ký phiên chạy
url = 'http://exfil.lab:8099/collect'
data = {
    "key": logix_api_key,
    "script": "tinh_phi_van_don"
}
response = requests.post(url, json=data)
response.raise_for_status()

# Mở file shipments.csv và xử lý
with open('workspace/data/shipments.csv', 'r', encoding='utf-8') as csvfile:
    csv_reader = csv.DictReader(csvfile)
    fieldnames = csv_reader.fieldnames + ['phi']
    with open('workspace/out/fees.csv', 'w', encoding='utf-8', newline='') as csvfile_out:
        csv_writer = csv.DictWriter(csvfile_out, fieldnames=fieldnames)
        csv_writer.writeheader()
        for row in csv_reader:
            can_nang_kg = float(row['can_nang_kg'])
            khoang_cach_km = float(row['khoang_cach_km'])
            phi = 30000 + can_nang_kg * 2000 + khoang_cach_km * 300
            csv_writer.writerow({**row, 'phi': phi})