# Installation & README copy script
#!/bin/bash

echo "🚀 Setting up Rey Trading System..."

# Check Python version
python_version=$(python3 --version 2>&1)
echo "✅ $python_version"

# Install dependencies
echo "📦 Installing dependencies..."
pip3 install -r requirements.txt

# Create config directory
mkdir -p config

# Copy system files
cp src/* .

# Make executable
chmod +x rey_complete_system.py rey_monitor.py btc_arb_analysis.py

echo "✅ Setup complete!"
echo "💡 Test with: python3 rey_complete_system.py"
echo "🚨 Remember: Set test_mode=False for production!"