FROM python:3.13.7-slim

# PREVENT FROM WRITING PYC FILES (CACHED BYTE CODE)
ENV PYTHONDONTWRITEBYTECODE=1 

#ENABLE UNBUFFERED OUTPUT TO VIEW LOGS IN REALTIME
ENV PYTHONUNBUFFERED=1

WORKDIR /app

COPY requirements.txt /app

RUN pip install --upgrade pip
RUN pip install -r requirements.txt

COPY . .

EXPOSE 8000

CMD ["uvicorn", "ecommerce.asgi:application", "--host", "0.0.0.0", "--port", "8000"]   