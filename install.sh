#!/bin/bash

# HEX FRAMEWORK X Installation Script
# Compatible with Kali Linux and Termux

echo "╔════════════════════════════════════════════════════════════╗"
echo "║     HEX FRAMEWORK X - Installation Script                  ║"
echo "║     New Year Intelligence Suite 2026 🎆                    ║"
echo "╚════════════════════════════════════════════════════════════╝"
echo ""

# Check if running as root (for Kali Linux)
if [ "$EUID" -ne 0 ]; then
    echo "⚠️  Note: Not running as root. Some features may require sudo."
fi

# Detect OS
if [[ "$OSTYPE" == "linux-android"* ]]; then
    OS="termux"
    PKG_MANAGER="pkg"
    echo "📱 Detected: Termux on Android"
elif [[ "$OSTYPE" == "linux-gnu"* ]]; then
    OS="kali"
    PKG_MANAGER="apt-get"
    echo "💻 Detected: Kali Linux"
else
    echo "❌ Unsupported OS: $OSTYPE"
    exit 1
fi

echo ""
echo "🔧 Installing system dependencies..."

# Install system packages
if [ "$OS" == "termux" ]; then
    $PKG_MANAGER update -y
    $PKG_MANAGER upgrade -y
    $PKG_MANAGER install -y python git curl wget python-pip
elif [ "$OS" == "kali" ]; then
    sudo $PKG_MANAGER update -y
    sudo $PKG_MANAGER upgrade -y
    sudo $PKG_MANAGER install -y python3 python3-pip python3-dev git curl wget
fi

echo ""
echo "🐍 Installing Python dependencies..."

# Install Python packages
pip3 install --upgrade pip
pip3 install -r requirements.txt

echo ""
echo "📁 Setting up directories..."

# Create necessary directories
mkdir -p logs
mkdir -p output
mkdir -p cache
mkdir -p modules

echo ""
echo "✅ Installation completed successfully!"
echo ""
echo "🚀 To run HEX FRAMEWORK X:"
echo "   python3 hex_framework.py"
echo ""
echo "📖 For usage information:"
echo "   python3 hex_framework.py --help"
echo ""
echo "🎆 Happy New Year 2026!"