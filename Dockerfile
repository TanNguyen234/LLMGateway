# Sử dụng base image Python tối giản
FROM python:3.11-slim

# Thiết lập thư mục làm việc
WORKDIR /app

# Copy các file cần thiết vào container
COPY requirements.txt .
COPY config.yaml .

# Cài đặt LiteLLM
RUN pip install --no-cache-dir -r requirements.txt

# Lệnh khởi chạy: Sử dụng biến môi trường $PORT của Render, nếu không có thì mặc định dùng 8000
CMD ["sh", "-c", "litellm --config config.yaml --port ${PORT:-8000} --host 0.0.0.0"]
