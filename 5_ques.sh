#!/bin/bash

# ፈቃድን ለማረጋገጥ (Root check)
if [ "$EUID" -ne 0 ]; then
  echo "[-] እባክዎ ስክሪፕቱን በ 'sudo' ያሂዱት!"
  exit 1
fi

# 1. የተጠቃሚ ግብዓት (User Input) መቀበል
echo "=================================================="
echo "          NMAP NSE SCRIPT SCANNING TOOL           "
echo "=================================================="

# አይፒ አድራሻ መቀበል
read -p "[+] የላኪውን አይፒ (Target IP) ያስገቡ: " TARGET_IP

# አይፒው ባዶ መሆን አለመሆኑን ማረጋገጥ
if [ -z "$TARGET_IP" ]; then
    echo "[-] ስህተት: አይፒ አድራሻ ባዶ መሆን አይችልም!"
    exit 1
fi

# የNSE ስክሪፕት ስም መቀበል
echo "[*] ለምሳሌ: http-enum, vuln, ftp-anon, ssl-cert"
read -p "[+] የNSE ስክሪፕቱን ስም ያስገቡ: " SCRIPT_NAME

# የስክሪፕት ስሙ ባዶ መሆን አለመሆኑን ማረጋገጥ
if [ -z "$SCRIPT_NAME" ]; then
    echo "[-] ስህተት: የስክሪፕት ስም ማስገባት ግዴታ ነው!"
    exit 1
fi

# 2. የNmap ፍተሻውን መጀመር
echo -e "\n[*] ፍተሻው በመካሄድ ላይ ነው..."
echo "[*] Target: $TARGET_IP"
echo "[*] Script: $SCRIPT_NAME"
echo "--------------------------------------------------"

# Nmap ትዕዛዝ ማሄድ
# -sV (የቨርዥን መለያ)፣ --script (የስክሪፕት ማስገቢያ)
nmap -sV --script="$SCRIPT_NAME" "$TARGET_IP"

echo "--------------------------------------------------"
echo "[*] የNmap ፍተሻ ተጠናቋል።"
