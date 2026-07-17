FROM python:3.11-slim-bookworm@sha256:7c03637e4bb1be86c21d0952359f43b04ef55a63ac3fffa2a9d0aad008d69673

WORKDIR /app

# Install test dependencies
RUN pip install --no-cache-dir pytest==8.3.4 pytest-json-ctrf==0.2.1

# Copy verifier tests
COPY tests/ /app/tests/

# Copy oracle solution (only used when running with -a oracle)
COPY solution/ /app/solution/
RUN chmod +x /app/solution/solve.sh
