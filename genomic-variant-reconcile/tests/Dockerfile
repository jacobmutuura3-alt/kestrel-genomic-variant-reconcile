FROM python:3.11-slim@sha256:673719e071ecf27434fd2635bbd8d00f49f4fdd81f243143438a42ced8bedf60
WORKDIR /
RUN pip install --no-cache-dir pandas==2.1.0 && mkdir -p /workspace/output /logs/verifier
COPY tests/ /tests/
RUN chmod +x /tests/test.sh
CMD ["bash", "/tests/test.sh"]
