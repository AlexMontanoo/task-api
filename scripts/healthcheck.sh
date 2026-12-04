#!/bin/bash

URL="${1:-http://localhost:5000}/health"

if curl -s -f -o /dev/null "$URL"; then
    echo "OK: la API está arriba"
    exit 0
else
    echo "ERROR: la API no responde"
    exit 1
fi
