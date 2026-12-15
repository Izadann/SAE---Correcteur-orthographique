#!/bin/bash

if [ -f "$(dirname "$0")/application.py" ]; then
    python3 "$(dirname "$0")/application.py"
else
    echo "-1"
fi
