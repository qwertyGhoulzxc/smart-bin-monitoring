#!/bin/bash

# --- CONFIGURATION ---
# Default port. You can also pass it as an argument (e.g., ./deploy.sh /dev/ttyACM0)
PORT=${1:-"/dev/tty.usbserial-0001"} 
REQ_FILE="requirements.txt"

# List of files and directories to upload
FILES_TO_UPLOAD=(
	"api"
    "lib"
	"sensors"
	".env"
	"config.py"
	"constants.py"
	"get_id_and_location.py"
	"wifi.py"
	
	#TODO: in the final app should be added main.py and boot.py
	#now for testing using app.py
	"app.py"
    # "boot.py"
    # "main.py"
)

# Stop script on critical errors (e.g., if pip fails)
set -e

echo "========================================"
echo "📦 1. Setting up Environment"
echo "========================================"

# Check if pip is installed
if ! command -v pip &> /dev/null; then
    echo "❌ Error: pip is not installed. Please install Python/pip."
    exit 1
fi

# Install dependencies
if [ -f "$REQ_FILE" ]; then
    echo "📥 Installing dependencies from $REQ_FILE..."
    # -q runs pip in quiet mode
    pip install -q -r "$REQ_FILE"
else
    echo "⚠️ $REQ_FILE not found, installing ampy manually..."
    pip install -q adafruit-ampy
fi

echo "✅ Environment ready."
echo ""

echo "========================================"
echo "🚀 2. Uploading to $PORT"
echo "========================================"

# Function to handle upload logic
upload_item() {
    local item=$1

    # IF IT IS A DIRECTORY
    if [ -d "$item" ]; then
        echo "📂 Directory: $item"

        # 1. Recreate folder structure on the board
        # 'find' lists all subdirectories
        find "$item" -type d | while read -r dir; do
            echo "   [MKDIR] $dir"
            # 2>/dev/null || true -> suppresses error if folder already exists
            ampy --port "$PORT" mkdir "$dir" 2>/dev/null || true
        done

        # 2. Upload files within the directory
        # 'find' lists all files
        find "$item" -type f | while read -r file; do
            echo "   [PUT]   $file"
            # Usage: ampy put LOCAL_PATH REMOTE_PATH
            ampy --port "$PORT" put "$file" "$file"
        done

    # IF IT IS A FILE
    elif [ -f "$item" ]; then
        echo "📄 File: $item"
        ampy --port "$PORT" put "$item"
    
    else
        echo "⚠️  Item $item not found locally, skipping."
    fi
}

# Run the upload loop
for ENTRY in "${FILES_TO_UPLOAD[@]}"; do
    upload_item "$ENTRY"
done

echo ""
echo "========================================"
echo "🎉 3. Finish"
echo "========================================"

# Soft reset the board to apply changes
echo "🔄 Resetting the board..."
ampy --port "$PORT" reset || true

echo "Success!"