#!/bin/bash

set -e

# automate venv + jupyter setup

PROJECT_NAME=$1

echo "Creating virtual environment: $PROJECT_NAME..."
python -m venv "$PROJECT_NAME"

source "$PROJECT_NAME/bin/activate"

echo "Upgrading pip..."
$PROJECT_NAME/bin/pip install --upgrade pip

echo "Installing jupyter and common packages..."
$PROJECT_NAME/bin/pip install jupyter ipykernel

echo "Registering kernel with Jupyter..."
$PROJECT_NAME/bin/python -m ipykernel install --user --name="$PROJECT_NAME" --display-name "Python ($PROJECT_NAME)"

echo $PROJECT_NAME >> .gitignore
ln -s $PROJECT_NAME/bin/activate activate 2> /dev/null

echo "Setup complete!"
echo "To activate the environment later, run: source activate"

