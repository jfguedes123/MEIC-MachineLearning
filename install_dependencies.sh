#!/bin/bash

set -e
if [ -f requirements.txt ]; then $1/bin/pip install -r requirements.txt; fi

