# 🔍 Smart Pagodo - Complete Google Dork Scanner

[![Python Version](https://img.shields.io/badge/python-3.8+-blue.svg)](https://python.org)
[![License](https://img.shields.io/badge/license-MIT-green.svg)](LICENSE)
[![Platform](https://img.shields.io/badge/platform-Kali%20Linux%20%7C%20Parrot%20%7C%20Ubuntu-lightgrey)](https://kali.org)
[![Version](https://img.shields.io/badge/version-2.0.0-brightgreen)]()

> **Advanced Automated Google Dork Scanner with Smart Proxy Management**

---

## 📖 What is Smart Pagodo?

**Smart Pagodo** is a powerful, fully automated Google dork scanning tool designed for security researchers, bug bounty hunters, and penetration testers. It combines the popular Pagodo tool with intelligent proxy management, CMS detection, and smart dork generation.

### 🎯 What Can It Do?

| Feature | Description |
|---------|-------------|
| **🔍 Google Dork Scanning** | Automatically searches Google for sensitive information |
| **🔄 Smart Proxy Rotation** | Uses multiple proxies to avoid Google blocking |
| **🎯 CMS Detection** | Identifies WordPress, Joomla, Drupal, and more |
| **📝 Smart Dork Generation** | Creates targeted dorks based on CMS type |
| **📊 Live Progress Tracking** | Shows real-time scanning progress |
| **🔑 Custom Proxy Support** | Use your own proxy list |
| **🚀 Auto Pagodo Install** | Automatically installs Pagodo if missing |

---

## 🚀 Quick Start

```bash
# Clone the repository
git clone [https://github.com/yourusername/smart-pagodo.git](https://github.com/yourusername/smart-pagodo.git)
cd smart-pagodo

# Make executable
chmod +x smart_pagodo.py

# Run with auto proxy discovery
python3 smart_pagodo.py example.com

# Or use your own proxies (recommended)
python3 smart_pagodo.py example.com --proxies my_proxies.txt
```

---

## 📚 Table of Contents

- [What is Smart Pagodo?](#-what-is-smart-pagodo)
- [Quick Start](#-quick-start)
- [Installation](#-installation)
- [Proxy Management (IMPORTANT)](#-proxy-management-important)
- [Usage Guide](#-usage-guide)
- [Understanding Google Dorks](#-understanding-google-dorks)
- [CMS Detection](#-cms-detection)
- [How It Works](#-how-it-works)
- [Output Structure](#-output-structure)
- [Troubleshooting](#-troubleshooting)
- [FAQ](#-faq)
- [Security Tips](#-security-tips)
- [License](#-license)

---

## 📦 Installation

### Prerequisites

```bash
# Required packages
- Python 3.8 or higher
- Git
- pip3
- Internet connection (for Pagodo installation)
```

### Step 1: Install Dependencies

```bash
# Ubuntu/Debian/Kali Linux
sudo apt update
sudo apt install -y python3 python3-pip git

# Install Python packages
pip3 install requests --break-system-packages
```

### Step 2: Clone Repository

```bash
git clone [https://github.com/yourusername/smart-pagodo.git](https://github.com/yourusername/smart-pagodo.git)
cd smart-pagodo
```

### Step 3: Make Executable

```bash
chmod +x smart_pagodo.py
```

### Step 4: Test Installation

```bash
python3 smart_pagodo.py --help
```

---

## 🔑 Proxy Management (IMPORTANT)

### ⚠️ Critical Note About Proxies

The proxy list included in this tool is for **DEMONSTRATION** purposes only.

- 🔴 These proxies may NOT work - they are just examples
- 🔴 Free proxies expire quickly (often within hours)
- 🔴 Google blocks many free proxies
- ✅ You should use your own proxies for reliable scanning
- ✅ Premium proxies work best (Luminati, SmartProxy, Oxylabs)

---

### 📌 Proxy Options

The tool provides **THREE** ways to use proxies:

#### Option 1: Auto Proxy Discovery (Default)

```bash
# Tool automatically finds working proxies
python3 smart_pagodo.py example.com

# Pros: No setup required
# Cons: Proxies may be slow or blocked
```

#### Option 2: Custom Proxy File (Recommended)

```bash
# 1. Create a file with your proxies
nano my_proxies.txt

# 2. Add your proxies (one per line)
http://your-proxy-1:8080
http://your-proxy-2:3128
socks5://your-proxy-3:1080

# 3. Run with your proxies
python3 smart_pagodo.py example.com --proxies my_proxies.txt

# Pros: You control proxy quality
# Cons: You need to maintain proxy list
```

#### Option 3: Direct Proxy List in Code

```python
# Edit the script and add your proxies directly
# In smart_pagodo.py, find get_all_proxies() function

def get_all_proxies(self):
    # Add your proxies here
    my_proxies = [
        "http://your-proxy-1:8080",
        "http://your-proxy-2:3128",
        "socks5://your-proxy-3:1080",
    ]
    return my_proxies  # These will be used
```

---

### 📝 Proxy File Format

```text
# my_proxies.txt - One proxy per line

# HTTP Proxies (Most common)
[http://192.168.1.1:8080](http://192.168.1.1:8080)
[http://proxy.example.com:3128](http://proxy.example.com:3128)
[http://47.89.184.18:3128](http://47.89.184.18:3128)

# HTTPS Proxies (Secure)
[https://proxy.example.com:443](https://proxy.example.com:443)

# SOCKS4 Proxies
socks4://192.168.1.2:1080

# SOCKS5 Proxies (Best for anonymity)
socks5://192.168.1.3:1080
socks5://144.24.111.128:1088

# Authenticated Proxies
[http://username:password@proxy.example.com:8080](http://username:password@proxy.example.com:8080)
```

---

### 🔍 How to Get Working Proxies

#### Method 1: Free Proxy Websites (Not Reliable)

Free proxy websites (proxies may be slow or dead):
1. https://free-proxy-list.net/
2. https://www.sslproxies.org/
3. https://www.socks-proxy.net/
4. https://proxy-list.download/
5. https://www.proxyscan.io/

#### Method 2: Premium Proxy Services (Recommended)

Premium services (reliable, fast, dedicated):
1. **BrightData (formerly Luminati)** - Best quality
2. **SmartProxy** - Good balance of price/quality
3. **Oxylabs** - Residential proxies
4. **GeoSurf** - Geo-targeted proxies
5. **IPRoyal** - Affordable option
6. **Proxy-Seller** - Dedicated proxies

#### Method 3: Build Your Own Proxy Pool

```bash
# Use multiple sources and test them
# Create a script to fetch and test proxies regularly
```

---

### 🧪 How to Test Proxies

```bash
# Test a single proxy
curl -x http://proxy-ip:port -I [https://google.com](https://google.com)

# If you get 200 OK → Proxy works
# If you get timeout → Proxy is dead
# If you get 403 → Proxy is blocked

# Test multiple proxies
python3 -c "
import requests
proxies = ['[http://1.2.3.4:8080](http://1.2.3.4:8080)', '[http://5.6.7.8:3128](http://5.6.7.8:3128)']
for p in proxies:
    try:
        r = requests.get('[https://google.com](https://google.com)', proxies={'http': p, 'https': p}, timeout=5)
        print(f'{p}: {r.status_code}')
    except:
        print(f'{p}: FAILED')
"
```

---

### 💡 Proxy Best Practices

#### ✅ DO's

- ✓ Use one proxy per line in the file
- ✓ Test proxies before scanning
- ✓ Mix HTTP and SOCKS proxies
- ✓ Update proxies regularly (daily)
- ✓ Keep a backup proxy list
- ✓ Use proxies from different countries
- ✓ Monitor proxy performance

#### ❌ DON'Ts

- ✗ Don't use outdated proxies (> 24 hours old)
- ✗ Don't use proxies without testing first
- ✗ Don't use the demo proxies for production
- ✗ Don't forget to update your proxy list
- ✗ Don't use all proxies from same source
- ✗ Don't ignore proxy speed/performance

---

## 🚀 Usage Guide

### Basic Usage

```bash
# Auto proxy discovery mode
python3 smart_pagodo.py example.com

# With custom proxy file
python3 smart_pagodo.py example.com --proxies proxies.txt

# With single proxy
python3 smart_pagodo.py example.com --proxy http://proxy:8080

# With custom dorks
python3 smart_pagodo.py example.com --dorks dorks.txt

# With custom delay (seconds between dorks)
python3 smart_pagodo.py example.com --delay 30

# Disable proxies (direct connection)
python3 smart_pagodo.py example.com --no-proxy
```

### Advanced Usage

```bash
# All options combined
python3 smart_pagodo.py example.com \
    --proxies proxies.txt \
    --dorks custom_dorks.txt \
    --delay 25 \
    --output custom_results

# Scan multiple targets
python3 smart_pagodo.py target1.com
python3 smart_pagodo.py target2.com

# Interactive mode
python3 smart_pagodo.py
# Then enter target when prompted
```

### Command Line Options

| Option | Description | Example |
|--------|-------------|---------|
| `target` | Target domain/IP | `example.com` |
| `--proxies` | Proxy file path | `--proxies proxies.txt` |
| `--proxy` | Single proxy | `--proxy http://proxy:8080` |
| `--dorks` | Custom dorks file | `--dorks dorks.txt` |
| `--delay` | Delay between dorks (seconds) | `--delay 30` |
| `--output` | Custom output directory | `--output results` |
| `--no-proxy` | Disable proxies | `--no-proxy` |
| `--help` | Show help | `--help` |

---

## 📊 Understanding Google Dorks

### What are Google Dorks?

Google dorks are advanced search queries that use Google's search operators to find specific information on websites. They can reveal:

- Sensitive files (`.env`, `.git`, `config.php`)
- Admin panels (`/admin`, `/wp-admin`, `/login`)
- Database dumps (`.sql`, `.bak`)
- Directory listings (`/backup`, `/uploads`)
- API endpoints (`/api`, `/v1`, `/graphql`)

### Common Google Dork Operators

| Operator | Description | Example |
|----------|-------------|---------|
| `site:` | Search within a specific site | `site:example.com` |
| `inurl:` | Search for a term in URL | `inurl:admin` |
| `intitle:` | Search for a term in title | `intitle:"Login"` |
| `filetype:` | Search for specific file types | `filetype:php` |
| `intext:` | Search for a term in page text | `intext:"password"` |
| `"exact phrase"` | Search for exact phrase | `"Index of /"` |

### Example Dorks Generated by Smart Pagodo

#### WordPress Dorks

```text
inurl:/wp-admin site:example.com
inurl:/wp-login.php site:example.com
inurl:/wp-content site:example.com
inurl:/wp-json site:example.com
filetype:php site:example.com
filetype:env site:example.com
intitle:"Index of /" site:example.com
```

#### Joomla Dorks

```text
inurl:/administrator site:example.com
inurl:/components site:example.com
inurl:/modules site:example.com
inurl:/configuration.php site:example.com
filetype:php site:example.com
```

#### Drupal Dorks

```text
inurl:/user/login site:example.com
inurl:/sites/default site:example.com
inurl:/settings.php site:example.com
inurl:/modules site:example.com
```

#### Generic Dorks

```text
inurl:admin site:example.com
inurl:login site:example.com
filetype:env site:example.com
filetype:sql site:example.com
intitle:"Index of /" site:example.com
```

---

## 🎯 CMS Detection

### How CMS Detection Works

The tool automatically detects the CMS type by analyzing the target's HTML source code for specific signatures.

### Supported CMS Types

| CMS | Detection Signatures |
|-----|----------------------|
| **WordPress** | `wp-content`, `wp-includes`, `wp-json` |
| **Joomla** | `joomla`, `com_`, `mod_` |
| **Drupal** | `drupal`, `sites/default`, `core` |
| **Magento** | `magento`, `skin/frontend` |
| **Shopify** | `shopify`, `cdn.shopify` |
| **Laravel** | `laravel`, `illuminate` |
| **Django** | `django`, `csrfmiddlewaretoken` |
| **Rails** | `rails`, `asset_pipeline` |

### Example Detection Output

```bash
📝 Testing target...
   🎯 Detected: WORDPRESS
   ✅ Generated 28 WordPress dorks
```

---

## 🏗️ How It Works

### Complete Flow Diagram

```text
┌─────────────────────────────────────────────────────────────────────┐
│                        START SCAN                                   │
│               User provides target domain                           │
└─────────────────────────────────────────────────────────────────────┘
                                   │
                                   ▼
┌─────────────────────────────────────────────────────────────────────┐
│              PHASE 1: PROXY MANAGEMENT                              │
│                                                                     │
│  ┌─────────────────────┐    ┌─────────────────────┐                 │
│  │  Manual Proxies?    │───▶│  Use Manual Proxies │                 │
│  └─────────────────────┘    └─────────────────────┘                 │
│             │                          │                            │
│             ▼                          ▼                            │
│  ┌─────────────────────────────────────────────────┐                │
│  │         Test Proxies with Google                │                │
│  │  - Check if proxy can reach Google              │                │
│  │  - Remove dead/blocked proxies                  │                │
│  └─────────────────────────────────────────────────┘                │
│                            │                                        │
│                            ▼                                        │
│  ┌─────────────────────────────────────────────────┐                │
│  │         Test Proxies with Target                 │                │
│  │  - Check if proxy can reach target              │                │
│  │  - Collect working proxies                      │                │
│  └─────────────────────────────────────────────────┘                │
│                            │                                        │
│                            ▼                                        │
│  ┌─────────────────────────────────────────────────┐                │
│  │         Detect Site Type (CMS)                  │                │
│  │  - Analyze HTML source                          │                │
│  │  - Identify CMS signatures                      │                │
│  └─────────────────────────────────────────────────┘                │
└─────────────────────────────────────────────────────────────────────┘
                                   │
                                   ▼
┌─────────────────────────────────────────────────────────────────────┐
│              PHASE 2: DORK GENERATION                               │
│                                                                     │
│  ┌─────────────────────────────────────────────────┐                │
│  │         Custom Dorks Provided?                  │                │
│  │  - YES → Use custom dorks                       │                │
│  │  - NO → Generate CMS-specific dorks             │                │
│  └─────────────────────────────────────────────────┘                │
│                                                                     │
│  ┌─────────────────────────────────────────────────┐                │
│  │         Generated Dorks (25-35)                 │                │
│  │  - Admin panel dorks                            │                │
│  │  - Sensitive file dorks                         │                │
│  │  - Directory listing dorks                      │                │
│  │  - Technology-specific dorks                    │                │
│  └─────────────────────────────────────────────────┘                │
└─────────────────────────────────────────────────────────────────────┘
                                   │
                                   ▼
┌─────────────────────────────────────────────────────────────────────┐
│              PHASE 3: SCAN EXECUTION                                │
│                                                                     │
│  For Each Dork:                                                     │
│  ┌─────────────────────────────────────────────────┐                │
│  │  Step 1: Select Proxy (Round-Robin)             │                │
│  │  - Proxy 1 → Dork 1                             │                │
│  │  - Proxy 2 → Dork 2                             │                │
│  │  - Proxy 3 → Dork 3                             │                │
│  └─────────────────────────────────────────────────┘                │
│                            │                                        │
│                            ▼                                        │
│  ┌─────────────────────────────────────────────────┐                │
│  │  Step 2: Send Request to Google                 │                │
│  │  - Use Pagodo to search                         │                │
│  │  - Parse Google results                         │                │
│  └─────────────────────────────────────────────────┘                │
│                            │                                        │
│                            ▼                                        │
│  ┌─────────────────────────────────────────────────┐                │
│  │  Step 3: Handle Response                        │                │
│  │  - Success → Collect URLs                       │                │
│  │  - Blocked → Rotate proxy, retry                │                │
│  │  - Error → Skip dork                            │                │
│  └─────────────────────────────────────────────────┘                │
│                            │                                        │
│                            ▼                                        │
│  ┌─────────────────────────────────────────────────┐                │
│  │  Step 4: Wait (20-30 seconds)                   │                │
│  │  - Avoid Google rate limiting                   │                │
│  │  - Show progress update                         │                │
│  └─────────────────────────────────────────────────┘                │
└─────────────────────────────────────────────────────────────────────┘
                                   │
                                   ▼
┌─────────────────────────────────────────────────────────────────────┐
│              PHASE 4: RESULTS PROCESSING                            │
│                                                                     │
│  ┌─────────────────────────────────────────────────┐                │
│  │         Collect All URLs                        │                │
│  │  - Remove duplicates                            │                │
│  │  - Sort alphabetically                          │                │
│  │  - Save to file                                 │                │
│  └─────────────────────────────────────────────────┘                │
│                            │                                        │
│                            ▼                                        │
│  ┌─────────────────────────────────────────────────┐                │
│  │         Generate Report                         │                │
│  │  - Summary statistics                           │                │
│  │  - URL list                                     │                │
│  │  - Performance metrics                          │                │
│  └─────────────────────────────────────────────────┘                │
└─────────────────────────────────────────────────────────────────────┘
                                   │
                                   ▼
┌─────────────────────────────────────────────────────────────────────┐
│                       SCAN COMPLETE                                 │
│            Results saved to results.txt                             │
└─────────────────────────────────────────────────────────────────────┘
```

### Detailed Process Explanation

#### 1. Proxy Management Phase
- Tests 80+ default proxies with Google
- Tests working proxies with target domain
- Detects CMS type
- Creates a pool of working proxies

#### 2. Dork Generation Phase
- Generates 25-35 CMS-specific dorks
- Includes generic dorks for fallback
- Custom dorks can be provided

#### 3. Scan Execution Phase
- Processes each dork sequentially
- Rotates proxies for each dork
- Handles Google blocks with retry
- Collects discovered URLs

#### 4. Results Processing Phase
- Deduplicates URLs
- Saves to `results.txt`
- Displays statistics

---

## 📁 Output Structure

### Directory Structure

```text
smart_pagodo_results_YYYYMMDD_HHMMSS/
│
├── results.txt                 # All discovered URLs (deduplicated)
├── scan_log.txt                # Detailed scan log
├── proxies_used.txt            # Proxies used during scan
├── dorks_used.txt              # All dorks processed
└── temp_files/                 # Temporary files (auto-cleaned)
    ├── temp_dork_1.txt
    ├── temp_results_1.txt
    └── ...
```

### Output File Details

| File | Description | Format |
|------|-------------|--------|
| `results.txt` | All discovered URLs | URL per line |
| `scan_log.txt` | Complete scan log | Text |
| `proxies_used.txt` | Working proxies | Proxy per line |
| `dorks_used.txt` | All dorks processed | Dork per line |
| `temp_*.txt` | Temporary files | Text (auto-deleted) |

### Example `results.txt`

```text
[https://example.com/wp-admin](https://example.com/wp-admin)
[https://example.com/wp-admin/index.php](https://example.com/wp-admin/index.php)
[https://example.com/wp-login.php](https://example.com/wp-login.php)
[https://example.com/wp-content/uploads/2024/](https://example.com/wp-content/uploads/2024/)
[https://example.com/wp-content/themes/twentyfour/](https://example.com/wp-content/themes/twentyfour/)
[https://example.com/wp-json/wp/v2/posts](https://example.com/wp-json/wp/v2/posts)
[https://example.com/xmlrpc.php](https://example.com/xmlrpc.php)
[https://example.com/backup/wp-config.bak](https://example.com/backup/wp-config.bak)
[https://example.com/config.php](https://example.com/config.php)
[https://example.com/.env](https://example.com/.env)
[https://example.com/phpinfo.php](https://example.com/phpinfo.php)
[https://example.com/admin/](https://example.com/admin/)
[https://example.com/login/](https://example.com/login/)
```

---

## 🔧 Troubleshooting

### Common Issues & Solutions

#### Issue 1: "No working proxies found"

```bash
# Solution 1: Use your own proxies
python3 smart_pagodo.py example.com --proxies my_proxies.txt

# Solution 2: Wait and retry (proxies refresh)
sleep 300  # Wait 5 minutes
python3 smart_pagodo.py example.com

# Solution 3: Use different proxy sources
# Get fresh proxies from free-proxy-list.net

# Solution 4: Disable proxies (direct connection)
python3 smart_pagodo.py example.com --no-proxy
```

#### Issue 2: "Pagodo installation failed"

```bash
# Solution 1: Install manually
git clone [https://github.com/opsdisk/pagodo.git](https://github.com/opsdisk/pagodo.git) /tmp/pagodo
cd /tmp/pagodo
pip3 install -r requirements.txt
sudo ln -sf /tmp/pagodo/pagodo.py /usr/local/bin/pagodo

# Solution 2: Check internet connection
ping google.com

# Solution 3: Install git
sudo apt install git -y
```

#### Issue 3: "All proxies blocked by Google"

```bash
# Solution 1: Use premium proxies
# Premium proxies are less likely to be blocked

# Solution 2: Reduce request speed
python3 smart_pagodo.py example.com --delay 60

# Solution 3: Use SOCKS5 proxies
# SOCKS5 proxies are harder to detect/block

# Solution 4: Use different proxy sources
# Mix proxies from multiple sources
```

#### Issue 4: "No URLs found"

```bash
# Solution 1: Target may be secure
# Some sites don't have exposed files

# Solution 2: Use custom dorks
python3 smart_pagodo.py example.com --dorks custom_dorks.txt

# Solution 3: Try different target
# Start with known vulnerable targets for testing

# Solution 4: Check if target is accessible
curl -I [https://example.com](https://example.com)
```

#### Issue 5: "Connection timeout"

```bash
# Solution 1: Use faster proxies
# Test proxy speed before using

# Solution 2: Increase timeout
# Edit script and increase timeout values

# Solution 3: Use local proxies
# Proxies closer to you are faster
```

---

## ❓ FAQ

### General Questions

- **Q: What is Google Dorking?**  
  A: Google Dorking uses advanced search operators to find sensitive information indexed by Google.

- **Q: Is Google Dorking legal?**  
  A: Searching for public information is legal. However, accessing or using the found information may have legal implications.

- **Q: Why do I need proxies?**  
  A: Google blocks automated searches. Proxies help distribute requests and avoid blocking.

- **Q: How many proxies should I use?**  
  A: At least 5-10 working proxies for reliable scanning.

- **Q: How long does a scan take?**  
  A: 5-15 minutes depending on number of dorks and proxy speed.

### Technical Questions

- **Q: What CMS types are supported?**  
  A: WordPress, Joomla, Drupal, Magento, Shopify, Laravel, Django, Rails, and more.

- **Q: Can I use my own dorks?**  
  A: Yes, use `--dorks dorks.txt` with one dork per line.

- **Q: What proxy formats are supported?**  
  A: HTTP, HTTPS, SOCKS4, SOCKS5 (with or without authentication).

- **Q: Where are results saved?**  
  A: In `smart_pagodo_results_YYYYMMDD_HHMMSS/results.txt`

- **Q: Can I stop the scan midway?**  
  A: Yes, press `Ctrl+C`. Results up to that point are saved.

### Troubleshooting Questions

- **Q: Why do proxies fail?**  
  A: Proxies die, get blocked, or become slow. Regular updates are needed.

- **Q: Why am I getting 403 errors?**  
  A: Google has blocked the proxy. Use a different proxy.

- **Q: Why is the scan slow?**  
  A: Delay between requests (20-30 seconds) is intentional to avoid blocking.

- **Q: Can I increase speed?**  
  A: Reduce delay with `--delay 10`. Higher risk of blocking.

---

## 🛡️ Security Tips

### Ethical Guidelines

- ✓ Only scan targets you own or have permission to test
- ✓ Always follow Google's Terms of Service
- ✓ Respect rate limits (use delays)
- ✓ Don't use the tool for illegal activities
- ✓ Report vulnerabilities responsibly
- ✓ Protect discovered URLs (sensitive data)
- ✓ Use proxies responsibly

### Best Practices

1. **Use Fresh Proxies**: Update proxies regularly
2. **Mix Proxy Types**: HTTP + SOCKS for better results
3. **Monitor Blocks**: Watch for Google block patterns
4. **Keep Logs**: Track what works and what doesn't
5. **Test First**: Test on known vulnerable targets
6. **Stay Legal**: Follow all applicable laws
7. **Be Responsible**: Don't abuse the tool
8. **Share Knowledge**: Help others use it responsibly

### Security Recommendations

| Risk | Mitigation |
|------|------------|
| **Proxy Blocking** | Use multiple proxy sources |
| **IP Tracking** | Rotate proxies frequently |
| **Legal Issues** | Only scan authorized targets |
| **Data Exposure** | Protect discovered URLs |
| **Google Terms** | Use delays and limits |

---

## 📊 Example Output Walkthrough

### Complete Scan Example

```bash
$ python3 smart_pagodo.py example.com

╔═══════════════════════════════════════════════════════════════════╗
║     SMART PAGODO - COMPLETE EDITION                               ║
║     Proxy Pool + Site Detect + Smart Rotation                     ║
╚═══════════════════════════════════════════════════════════════════╝

🎯 Target: example.com
📁 Results: smart_pagodo_results_20260101_120000
======================================================================

🔍 PHASE 1: FINDING WORKING PROXIES
======================================================================
📊 Total proxies: 82
──────────────────────────────────────────────────────────────────────
   [10/82] ████████████░░░░░░░░░░░░░░░░░░░░░░ 25%
   ✅ Google OK: [http://47.89.184.18:3128](http://47.89.184.18:3128)... (Found: 3)
      ✅ Target reachable! (Found: 2)
      🎯 Detected: WORDPRESS
   
   [25/82] ████████████████████████░░░░░░░░░░ 60%
   ✅ Google OK: [http://95.211.64.139:8888](http://95.211.64.139:8888)... (Found: 8)
      ✅ Target reachable! (Found: 6)
      🎯 Detected: WORDPRESS

──────────────────────────────────────────────────────────────────────
✅ Google Working: 12 proxies
✅ Target Working: 8 proxies
✅ Site Type: WORDPRESS (detected by 6 proxies)

📝 PHASE 2: GENERATING DORKS
──────────────────────────────────────────────────────────────────────
✅ Generated 28 dorks for WORDPRESS

🚀 PHASE 3: PAGODO SCAN
======================================================================
📊 Total dorks: 28
🔑 Working proxies: 8
⏱️ Estimated time: ~11.7 minutes

━━━ [ 1/28 ] ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
   ⏱️  Elapsed: 0.3m | Remaining: 11.4m | Progress: 3%
   📊 Found: 0 | Blocked: 0
   🔑 Proxy: [http://47.89.184.18:3128](http://47.89.184.18:3128)... (1/8)
   📝 Dork: inurl:/wp-admin site:example.com
   ▶️ Running...
──────────────────────────────────────────────────────────────────────
   📤 Requesting URL: [https://www.google.com/search?q=inurl%3A%2Fwp-admin+site%3Aexample.com](https://www.google.com/search?q=inurl%3A%2Fwp-admin+site%3Aexample.com)
   ✅ Google responded successfully (200)
   🟢 [https://example.com/wp-admin](https://example.com/wp-admin)
   🟢 [https://example.com/wp-admin/index.php](https://example.com/wp-admin/index.php)
   ✅ Found 2 URLs

━━━ [ 2/28 ] ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
   ⏱️  Elapsed: 0.8m | Remaining: 10.9m | Progress: 7%
   📊 Found: 2 | Blocked: 0
   🔑 Proxy: [http://95.211.64.139:8888](http://95.211.64.139:8888)... (2/8)
   📝 Dork: inurl:/wp-login.php site:example.com
   ▶️ Running...
──────────────────────────────────────────────────────────────────────
   📤 Requesting URL: [https://www.google.com/search?q=inurl%3A%2Fwp-login.php+site%3Aexample.com](https://www.google.com/search?q=inurl%3A%2Fwp-login.php+site%3Aexample.com)
   ⛔ BLOCKED! (Block #1)
   🔄 Removing failed proxy
   🔄 Waiting 60s before retry...

━━━ [ 3/28 ] ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
   ⏱️  Elapsed: 1.8m | Remaining: 10.0m | Progress: 10%
   📊 Found: 2 | Blocked: 1
   🔑 Proxy: [http://8.213.151.128:3128](http://8.213.151.128:3128)... (3/8)
   📝 Dork: inurl:/wp-content site:example.com
   ▶️ Running...
──────────────────────────────────────────────────────────────────────
   📤 Requesting URL: [https://www.google.com/search?q=inurl%3A%2Fwp-content+site%3Aexample.com](https://www.google.com/search?q=inurl%3A%2Fwp-content+site%3Aexample.com)
   ✅ Google responded successfully (200)
   🟢 [https://example.com/wp-content/uploads/2024/](https://example.com/wp-content/uploads/2024/)
   🟢 [https://example.com/wp-content/themes/twentyfour/](https://example.com/wp-content/themes/twentyfour/)
   🟢 [https://example.com/wp-content/plugins/](https://example.com/wp-content/plugins/)
   ✅ Found 3 URLs

... (continues for all 28 dorks)

======================================================================
📊 SCAN COMPLETED!
======================================================================
🎯 Target: example.com
🔍 Site Type: wordpress
📊 Total Dorks: 28
🔗 URLs Found: 45
⏱️ Time Taken: 14.2 minutes
🔄 Google Proxies: 12
✅ Target Proxies: 8
⛔ Blocks Detected: 3

📈 STATISTICS:
   Total Requests: 42
   Successful: 28
   Failed: 11
   Blocked: 3

======================================================================

✅ Saved: smart_pagodo_results_20260101_120000/results.txt (45 URLs)

📋 Found URLs:
   1. [https://example.com/wp-admin](https://example.com/wp-admin)
   2. [https://example.com/wp-admin/index.php](https://example.com/wp-admin/index.php)
   3. [https://example.com/wp-login.php](https://example.com/wp-login.php)
   4. [https://example.com/wp-content/uploads/2024/](https://example.com/wp-content/uploads/2024/)
   5. [https://example.com/wp-content/themes/twentyfour/](https://example.com/wp-content/themes/twentyfour/)
   6. [https://example.com/wp-content/plugins/](https://example.com/wp-content/plugins/)
   7. [https://example.com/wp-json/wp/v2/posts](https://example.com/wp-json/wp/v2/posts)
   8. [https://example.com/xmlrpc.php](https://example.com/xmlrpc.php)
   9. [https://example.com/backup/wp-config.bak](https://example.com/backup/wp-config.bak)
   10. [https://example.com/config.php](https://example.com/config.php)
   11. [https://example.com/.env](https://example.com/.env)
   12. [https://example.com/phpinfo.php](https://example.com/phpinfo.php)
   13. [https://example.com/admin/](https://example.com/admin/)
   14. [https://example.com/login/](https://example.com/login/)
   ... and 31 more
```

---

## 📚 Resources

### Google Dorking Resources
- Google Hacking Database (GHDB)
- Google Search Operators
- Dork Search Tools

### Proxy Resources
- Free Proxy List
- ProxyScrape
- SSL Proxies
- SOCKS Proxy List

### Related Tools
- Pagodo (Original)
- Google Dork Scanner
- Dork Search

---

## 📝 License

```text
MIT License

Copyright (c) 2024

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:

The above copyright notice and this permission notice shall be included in all
copies or substantial portions of the Software.

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE
AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER
LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM,
OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE
SOFTWARE.
```

---

## 🤝 Contributing

### How to Contribute

1. Fork the Repository
2. Create Feature Branch
   ```bash
   git checkout -b feature/amazing-feature
   ```
3. Commit Changes
   ```bash
   git commit -m "Add amazing feature"
   ```
4. Push to Branch
   ```bash
   git push origin feature/amazing-feature
   ```
5. Open Pull Request

### Add New CMS Detection

```python
# In smart_pagodo.py, add to detect_site_type_with_proxy()
cms_signatures = {
    'your-cms': ['signature1', 'signature2'],
}
```

### Add New Dorks

```python
# In smart_pagodo.py, add to get_dorks()
if self.site_type == 'your-cms':
    dorks = [
        f'inurl:/your-path site:{self.clean_target}',
    ]
```

---

## 📞 Support

### Report Issues
- **GitHub Issues:** Include OS, Python version, error logs, target (if public)

### Feature Requests
- Open an issue with `[FEATURE]` prefix
- Describe the feature and use case

### Security Concerns
- DO NOT report security issues in public issues
- Contact: `security@example.com`

---

## 📊 Badges

[![Python Version](https://img.shields.io/badge/python-3.8+-blue.svg)](https://python.org)
[![License](https://img.shields.io/badge/license-MIT-green.svg)](LICENSE)
[![Platform](https://img.shields.io/badge/platform-Kali%20Linux%20%7C%20Parrot%20%7C%20Ubuntu-lightgrey)](https://kali.org)
[![Version](https://img.shields.io/badge/version-2.0.0-brightgreen)]()
[![Custom Proxy](https://img.shields.io/badge/custom-proxy%20supported-brightgreen)]()
[![Automated](https://img.shields.io/badge/automated-yes-brightgreen)]()

### ⭐ Star History

[![Star History Chart](https://api.star-history.com/svg?repos=yourusername/smart-pagodo&type=Date)](https://star-history.com/#yourusername/smart-pagodo&Date)

---

## 👨‍💻 Author

- **Your Name**
- **GitHub:** [@yourusername](https://github.com/yourusername)
- **Twitter:** [@yourtwitter](https://twitter.com/yourtwitter)
- **Website:** yourwebsite.com

---

## 🙏 Acknowledgments

- **Pagodo Developers** - Original Pagodo tool
- **Security Community** - Testing and feedback
- **All Contributors** - Code and documentation

---

## 📌 Final Notes

### 🚀 Quick Start Summary

```bash
# 1. Install dependencies
sudo apt install python3 python3-pip git -y
pip3 install requests --break-system-packages

# 2. Clone repository
git clone [https://github.com/yourusername/smart-pagodo.git](https://github.com/yourusername/smart-pagodo.git)
cd smart-pagodo

# 3. Run with auto proxies
python3 smart_pagodo.py example.com

# 4. Or use your own proxies
python3 smart_pagodo.py example.com --proxies my_proxies.txt

# 5. Check results
cat smart_pagodo_results_*/results.txt
```

### 💡 Pro Tips

- **Use Premium Proxies**: Free proxies are unreliable
- **Update Proxies Regularly**: Proxies die quickly
- **Test Proxies First**: Don't waste time on dead proxies
- **Monitor Scan Progress**: Watch for block patterns
- **Adjust Delays**: Increase delay if getting blocked
- **Keep Learning**: Google dorks are constantly evolving

---

*Made with ❤️ for the Security Community*

[![Security Community](https://img.shields.io/badge/security-community-blue)]()
[![PRs Welcome](https://img.shields.io/badge/PRs-welcome-brightgreen)]()
