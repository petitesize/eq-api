FROM python:3.12-slim
WORKDIR /app

# ① 의존성 먼저: requirements.txt가 그대로면 이 두 줄은 캐시를 재사용
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# ② 소스는 나중에: app.py만 바뀌면 여기부터 다시 빌드
COPY app.py .

# ③ root 대신 일반 사용자로 실행
RUN useradd -m appuser
USER appuser

EXPOSE 8000
CMD ["uvicorn", "app:app", "--host", "0.0.0.0", "--port", "8000"]