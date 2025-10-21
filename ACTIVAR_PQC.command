#!/bin/bash
# Script de activación PQC - Hacer doble clic

# Get the directory where this script is located
SCRIPT_DIR="$( cd "$( dirname "${BASH_SOURCE[0]}" )" && pwd )"

# Change to PQC_SYSTEM directory
cd "$SCRIPT_DIR/PQC_SYSTEM"

# Clear screen and run Python script
clear
echo "Iniciando sistema PQC..."
python3 pqc_auto_folder.py
