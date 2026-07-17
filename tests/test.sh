#!/bin/bash
set -e

# Run pytest and capture exit code
pytest --json-ctrf=/logs/verifier/ctrf.json /app/tests/
exit_code=$?

# Write reward.txt based on test results
if [ $exit_code -eq 0 ]; then
    echo "1" > /logs/verifier/reward.txt
else
    echo "0" > /logs/verifier/reward.txt
fi

exit $exit_code
