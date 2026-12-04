FROM registry.access.redhat.com/ubi9/python-311:latest

WORKDIR /opt/app-root/src
COPY app.py ./app.py
EXPOSE 8000
CMD ["python", "app.py"]
