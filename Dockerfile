
FROM python:3.13-slim 

WORKDIR /app

COPY servidor.py .

EXPOSE 8080

CMD ["python", "-u", "servidor.py"]
