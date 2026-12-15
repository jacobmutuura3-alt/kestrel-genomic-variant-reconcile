FROM python:3.11-slim
RUN pip install --no-cache-dir pandas
RUN mkdir -p /tests /logs/verifier
COPY helpers.py /tests/helpers.py
COPY test.sh /tests/test.sh
RUN chmod +x /tests/test.sh
CMD ["bash", "/tests/test.sh"]
