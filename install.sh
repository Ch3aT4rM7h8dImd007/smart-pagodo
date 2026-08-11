#!/bin/bash
# Smart Pagodo - Complete Installation Script

echo ""
echo "╔═══════════════════════════════════════════════════════════════╗"
echo "║     SMART PAGODO - COMPLETE EDITION INSTALLATION            ║"
echo "╚═══════════════════════════════════════════════════════════════╝"
echo ""

# Colors
GREEN='\033[92m'
YELLOW='\033[93m'
RED='\033[91m'
BLUE='\033[94m'
CYAN='\033[96m'
RESET='\033[0m'

# Step 1: Update system
echo -e "${CYAN}📦 Updating system packages...${RESET}"
sudo apt update -y

# Step 2: Install dependencies
echo -e "${CYAN}📦 Installing dependencies...${RESET}"
sudo apt install -y python3 python3-pip git

# Step 3: Install Python packages
echo -e "${CYAN}📦 Installing Python packages...${RESET}"
pip3 install -r requirements.txt

# Step 4: Check Pagodo
echo -e "${CYAN}📦 Checking Pagodo...${RESET}"

# Remove old installation
sudo rm -rf /tmp/pagodo
rm -rf /tmp/pagodo

# Clone Pagodo
echo -e "${BLUE}📥 Cloning Pagodo from GitHub...${RESET}"
git clone https://github.com/opsdisk/pagodo.git /tmp/pagodo

if [ $? -eq 0 ]; then
    echo -e "${GREEN}✅ Pagodo cloned successfully${RESET}"
    
    # Install Pagodo requirements
    echo -e "${BLUE}📦 Installing Pagodo requirements...${RESET}"
    cd /tmp/pagodo
    pip3 install -r requirements.txt
    
    # Make executable
    chmod +x /tmp/pagodo/pagodo.py
    
    # Create symlink
    sudo ln -sf /tmp/pagodo/pagodo.py /usr/local/bin/pagodo
    
    echo -e "${GREEN}✅ Pagodo installed successfully${RESET}"
else
    echo -e "${RED}❌ Failed to clone Pagodo${RESET}"
    echo -e "${YELLOW}⚠️ Please install manually:${RESET}"
    echo -e "   git clone https://github.com/opsdisk/pagodo.git /tmp/pagodo"
    echo -e "   cd /tmp/pagodo && pip3 install -r requirements.txt"
fi

# Step 5: Make script executable
echo -e "${CYAN}🔧 Making script executable...${RESET}"
chmod +x smart_pagodo.py

# Step 6: Create results directory
mkdir -p results

echo ""
echo -e "${GREEN}✅ Installation complete!${RESET}"
echo ""
echo -e "${CYAN}🚀 Usage:${RESET}"
echo -e "   python3 smart_pagodo.py example.com"
echo -e "   or"
echo -e "   ./smart_pagodo.py example.com"
echo ""
echo -e "${YELLOW}⚠️ Note:${RESET}"
echo -e "   - First run will test proxies (takes 2-3 minutes)"
echo -e "   - Uses 50+ proxies for rotation"
echo -e "   - Auto-detects site type (WordPress, Joomla, Drupal, etc.)"
echo ""
