#!/usr/bin/env python3
"""
Smart Pagodo - Complete Edition
Proxy Pool + Site Detect + Smart Rotation
"""

import subprocess
import os
import sys
import re
import time
import random
import socket
import requests
from datetime import datetime
from collections import Counter

# Disable SSL warnings
import urllib3
urllib3.disable_warnings(urllib3.exceptions.InsecureRequestWarning)

# Color codes
class Colors:
    GREEN = '\033[92m'
    YELLOW = '\033[93m'
    RED = '\033[91m'
    BLUE = '\033[94m'
    CYAN = '\033[96m'
    MAGENTA = '\033[95m'
    RESET = '\033[0m'
    BOLD = '\033[1m'
    WHITE = '\033[97m'

class SmartPagodo:
    def __init__(self, target):
        self.target = target
        self.clean_target = self.clean_url(target)
        self.timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        self.results_dir = f"smart_pagodo_results_{self.timestamp}"
        self.found_urls = []
        self.block_count = 0
        self.total_dorks = 0
        self.pagodo_path = None
        self.google_working_proxies = []
        self.target_working_proxies = []
        self.site_type = 'unknown'
        self.proxy_index = 0
        self.scan_stats = {
            'total_requests': 0,
            'successful_requests': 0,
            'failed_requests': 0,
            'blocked_requests': 0,
            'urls_found': 0,
            'start_time': None,
            'end_time': None
        }
        
        os.makedirs(self.results_dir, exist_ok=True)
        print(f"{Colors.CYAN}📁 Results folder: {self.results_dir}{Colors.RESET}")

    def clean_url(self, url):
        url = re.sub(r'^https?://', '', url)
        url = re.sub(r'^www\.', '', url)
        url = url.split('/')[0]
        return url

    def get_all_proxies(self):
        """সব প্রক্সি"""
        return [
            "http://158.255.212.55:9300",
            "http://158.255.212.55:7839",
            "http://158.255.212.55:9005",
            "http://47.89.184.18:3128",
            "http://117.236.124.166:3128",
            "http://8.213.151.128:3128",
            "http://47.91.104.88:3128",
            "http://95.211.64.139:8888",
            "http://212.58.132.5:8888",
            "http://104.154.186.48:80",
            "http://64.112.184.210:3128",
            "http://34.43.46.91:80",
            "http://95.3.69.222:8080",
            "http://47.81.56.193:8888",
            "http://45.119.97.76:80",
            "http://1.231.81.166:3128",
            "http://38.188.48.65:8080",
            "http://144.124.227.88:3128",
            "http://83.222.7.205:3128",
            "http://159.194.228.40:8888",
            "http://85.234.100.149:8080",
            "http://5.161.50.82:8118",
            "http://140.238.32.108:3128",
            "http://47.91.65.23:3128",
            "http://45.144.53.63:5001",
            "http://2.56.178.88:808",
            "http://109.94.1.23:4050",
            "http://89.167.124.218:8888",
            "http://174.137.134.182:2999",
            "http://186.148.162.155:999",
            "https://108.181.123.113:3128",
            "https://113.160.132.26:8080",
            "https://95.211.64.139:8888",
            "https://158.255.212.55:5566",
            "https://185.200.188.234:10001",
            "https://212.58.132.5:8888",
            "https://34.43.46.91:80",
            "https://95.3.69.222:8080",
            "https://172.171.83.26:8080",
            "https://34.94.46.8:80",
            "https://64.112.184.210:3128",
            "https://181.39.25.196:8118",
            "https://47.81.56.193:8888",
            "https://45.119.97.76:80",
            "https://1.231.81.166:3128",
            "https://109.94.1.23:4050",
            "https://89.167.124.218:8888",
            "https://186.148.162.155:999",
            "https://144.124.227.88:3128",
            "https://159.194.228.40:8888",
            "https://85.234.100.149:8080",
            "https://103.156.96.88:8088",
            "https://113.176.92.71:3128",
            "https://153.80.240.37:8080",
            "https://5.161.50.82:8118",
            "https://178.156.206.253:8118",
            "https://93.187.25.12:58080",
            "https://160.255.46.58:1111",
            "https://140.238.32.108:3128",
            "https://64.76.106.106:999",
            "https://182.53.202.208:8080",
            "https://112.28.149.152:8443",
            "https://175.139.255.25:8181",
            "https://92.118.234.124:1080",
            "socks4://199.58.185.9:4145",
            "socks4://142.54.228.193:4145",
            "socks4://142.54.236.97:4145",
            "socks4://68.71.245.206:4145",
            "socks4://142.54.235.9:4145",
            "socks5://144.24.111.128:1088",
            "socks5://43.164.3.124:1080",
            "socks5://188.93.140.146:1080",
            "socks5://5.255.117.127:1080",
            "socks5://101.36.104.46:10808",
            "socks5://43.164.136.189:1080",
            "socks5://178.17.57.222:1080",
            "socks5://199.102.106.94:4145",
            "socks5://198.8.84.3:4145",
        ]

    def test_proxy_with_google(self, proxy):
        """প্রক্সি টেস্ট - Google"""
        try:
            proxies = {
                'http': proxy,
                'https': proxy.replace('http://', 'https://').replace('https://', 'http://')
            }
            response = requests.get(
                'https://www.google.com',
                proxies=proxies,
                timeout=5,
                headers={'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36'}
            )
            return response.status_code == 200
        except:
            return False

    def test_proxy_with_target(self, proxy, target):
        """প্রক্সি দিয়ে টার্গেট টেস্ট"""
        try:
            proxies = {
                'http': proxy,
                'https': proxy.replace('http://', 'https://').replace('https://', 'http://')
            }
            headers = {
                'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36',
                'Accept': 'text/html,application/xhtml+xml,application/xml;q=0.9,*/*;q=0.8',
            }
            response = requests.get(
                f'https://{target}',
                proxies=proxies,
                timeout=10,
                headers=headers,
                verify=False
            )
            return response.status_code == 200, response.text
        except:
            return False, ""

    def detect_site_type_with_proxy(self, proxy, target):
        """প্রক্সি দিয়ে সাইট টাইপ ডিটেক্ট"""
        try:
            proxies = {
                'http': proxy,
                'https': proxy.replace('http://', 'https://').replace('https://', 'http://')
            }
            headers = {
                'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36',
                'Accept': 'text/html,application/xhtml+xml,application/xml;q=0.9,*/*;q=0.8',
            }
            
            response = requests.get(
                f'https://{target}',
                proxies=proxies,
                timeout=10,
                headers=headers,
                verify=False
            )
            
            if response.status_code != 200:
                return 'unknown'
            
            content = response.text.lower()
            
            # Check CMS
            cms_signatures = {
                'wordpress': ['wp-content', 'wordpress', 'wp-includes', 'wp-json'],
                'joomla': ['joomla', 'com_', 'mod_', 'plg_'],
                'drupal': ['drupal', 'sites/default', 'core', 'drush'],
                'magento': ['magento', 'skin/frontend', 'app/code'],
                'shopify': ['shopify', 'cdn.shopify', 'myshopify'],
                'wix': ['wix', 'editor.wix', 'wix.com'],
                'squarespace': ['squarespace', 'static.squarespace'],
                'webflow': ['webflow', 'webflow.com'],
                'php': ['.php', '<?php', 'phpinfo'],
                'aspnet': ['viewstate', 'aspx', 'asp.net', 'web.config'],
                'nodejs': ['express', 'node.js', 'npm', 'package.json'],
                'laravel': ['laravel', 'illuminate', 'eloquent', 'artisan'],
                'django': ['django', 'csrfmiddlewaretoken', 'csrftoken'],
                'rails': ['rails', 'ruby', 'asset_pipeline', '.erb']
            }
            
            for cms, signatures in cms_signatures.items():
                for sig in signatures:
                    if sig in content:
                        return cms
            
            return 'unknown'
            
        except:
            return 'unknown'

    def find_all_working_proxies(self):
        """সব কাজ করা প্রক্সি খুঁজুন - Google + Target"""
        print(f"\n{Colors.MAGENTA}{'='*70}{Colors.RESET}")
        print(f"{Colors.BOLD}🔍 PHASE 1: FINDING WORKING PROXIES{Colors.RESET}")
        print(f"{Colors.MAGENTA}{'='*70}{Colors.RESET}")
        
        all_proxies = self.get_all_proxies()
        random.shuffle(all_proxies)
        
        print(f"{Colors.CYAN}📊 Total proxies: {len(all_proxies)}{Colors.RESET}")
        print(f"{Colors.YELLOW}{'─'*70}{Colors.RESET}")
        
        google_working = []
        target_working = []
        site_types = {}
        
        for i, proxy in enumerate(all_proxies, 1):
            # Progress
            progress = int((i / len(all_proxies)) * 40)
            bar = '█' * progress + '░' * (40 - progress)
            print(f"\r{Colors.CYAN}   [{i}/{len(all_proxies)}] {bar} {int((i/len(all_proxies))*100)}%{Colors.RESET}", end='')
            
            # Step 1: Test with Google
            if not self.test_proxy_with_google(proxy):
                continue
            
            google_working.append(proxy)
            print(f"\r{Colors.GREEN}   [{i}/{len(all_proxies)}] ✅ Google OK: {proxy[:40]}... (Found: {len(google_working)}){Colors.RESET}")
            
            # Step 2: Test with Target
            success, content = self.test_proxy_with_target(proxy, self.clean_target)
            if not success:
                continue
            
            target_working.append(proxy)
            print(f"{Colors.GREEN}      ✅ Target reachable! (Found: {len(target_working)}){Colors.RESET}")
            
            # Step 3: Detect site type
            site_type = self.detect_site_type_with_proxy(proxy, self.clean_target)
            if site_type != 'unknown':
                site_types[proxy] = site_type
                print(f"{Colors.GREEN}      🎯 Detected: {site_type.upper()}{Colors.RESET}")
            else:
                print(f"{Colors.YELLOW}      ⚠️ Unknown site type{Colors.RESET}")
            
            # Collect enough proxies (minimum 5, maximum 15)
            if len(target_working) >= 15:
                print(f"\n{Colors.GREEN}✅ Found {len(target_working)} working proxies! Stopping...{Colors.RESET}")
                break
            
            time.sleep(0.3)
        
        print(f"\n{Colors.MAGENTA}{'─'*70}{Colors.RESET}")
        
        self.google_working_proxies = google_working
        self.target_working_proxies = target_working
        
        print(f"{Colors.GREEN}✅ Google Working: {len(google_working)} proxies{Colors.RESET}")
        print(f"{Colors.GREEN}✅ Target Working: {len(target_working)} proxies{Colors.RESET}")
        
        # Determine site type
        if site_types:
            type_counts = Counter(site_types.values())
            most_common = type_counts.most_common(1)[0]
            self.site_type = most_common[0]
            print(f"{Colors.GREEN}✅ Site Type: {self.site_type.upper()} (detected by {most_common[1]} proxies){Colors.RESET}")
        else:
            self.site_type = 'unknown'
            print(f"{Colors.YELLOW}⚠️ Could not detect site type{Colors.RESET}")
        
        print(f"{Colors.MAGENTA}{'─'*70}{Colors.RESET}")
        
        return self.target_working_proxies, self.site_type

    def get_next_proxy(self):
        """পরবর্তী প্রক্সি - রাউন্ড রবিন"""
        if not self.target_working_proxies:
            return None
        
        proxy = self.target_working_proxies[self.proxy_index % len(self.target_working_proxies)]
        self.proxy_index += 1
        return proxy

    def check_and_install_pagodo(self):
        """Pagodo ইনস্টল"""
        print(f"\n{Colors.CYAN}📦 Checking Pagodo...{Colors.RESET}")
        
        try:
            subprocess.run(['pagodo', '-h'], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
            print(f"{Colors.GREEN}✅ Pagodo is installed{Colors.RESET}")
            self.pagodo_path = 'pagodo'
            return True
        except:
            pass
        
        if os.path.exists('/usr/local/bin/pagodo'):
            print(f"{Colors.GREEN}✅ Pagodo found in /usr/local/bin/{Colors.RESET}")
            self.pagodo_path = '/usr/local/bin/pagodo'
            return True
        
        if os.path.exists('/tmp/pagodo/pagodo.py'):
            print(f"{Colors.GREEN}✅ Pagodo found in /tmp/pagodo/{Colors.RESET}")
            self.pagodo_path = '/tmp/pagodo/pagodo.py'
            return True
        
        print(f"{Colors.YELLOW}⚠️ Installing Pagodo...{Colors.RESET}")
        subprocess.run("sudo rm -rf /tmp/pagodo", shell=True, check=False)
        subprocess.run("rm -rf /tmp/pagodo", shell=True, check=False)
        
        clone_cmd = "git clone https://github.com/opsdisk/pagodo.git /tmp/pagodo"
        print(f"{Colors.BLUE}📥 Cloning...{Colors.RESET}")
        
        try:
            result = subprocess.run(clone_cmd, shell=True, capture_output=True, text=True, timeout=120)
            if result.returncode != 0:
                print(f"{Colors.RED}❌ Failed to clone{Colors.RESET}")
                return False
        except:
            print(f"{Colors.RED}❌ Clone failed{Colors.RESET}")
            return False
        
        print(f"{Colors.GREEN}✅ Cloned successfully{Colors.RESET}")
        
        req_cmd = "cd /tmp/pagodo && pip3 install -r requirements.txt --break-system-packages 2>/dev/null || pip3 install -r requirements.txt"
        subprocess.run(req_cmd, shell=True, capture_output=True, text=True, timeout=180)
        print(f"{Colors.GREEN}✅ Requirements installed{Colors.RESET}")
        
        subprocess.run("chmod +x /tmp/pagodo/pagodo.py", shell=True, check=False)
        subprocess.run("sudo ln -sf /tmp/pagodo/pagodo.py /usr/local/bin/pagodo", shell=True, check=False)
        
        if os.path.exists('/usr/local/bin/pagodo'):
            self.pagodo_path = '/usr/local/bin/pagodo'
            print(f"{Colors.GREEN}✅ Pagodo installed successfully{Colors.RESET}")
            return True
        elif os.path.exists('/tmp/pagodo/pagodo.py'):
            self.pagodo_path = '/tmp/pagodo/pagodo.py'
            print(f"{Colors.GREEN}✅ Pagodo installed (using /tmp){Colors.RESET}")
            return True
        
        print(f"{Colors.RED}❌ Pagodo installation failed{Colors.RESET}")
        return False

    def get_dorks(self):
        """সাইট টাইপ অনুযায়ী ডর্ক"""
        print(f"\n{Colors.CYAN}📝 PHASE 2: GENERATING DORKS{Colors.RESET}")
        print(f"{Colors.YELLOW}{'─'*70}{Colors.RESET}")
        
        if self.site_type == 'wordpress':
            dorks = [
                f'inurl:/wp-admin site:{self.clean_target}',
                f'inurl:/wp-login.php site:{self.clean_target}',
                f'inurl:/wp-content site:{self.clean_target}',
                f'inurl:/wp-includes site:{self.clean_target}',
                f'inurl:/wp-json site:{self.clean_target}',
                f'inurl:/xmlrpc.php site:{self.clean_target}',
                f'inurl:/wp-content/uploads site:{self.clean_target}',
                f'inurl:/wp-content/themes site:{self.clean_target}',
                f'inurl:/wp-content/plugins site:{self.clean_target}',
                f'inurl:/wp-config site:{self.clean_target}',
                f'filetype:php site:{self.clean_target}',
                f'filetype:sql site:{self.clean_target}',
                f'filetype:log site:{self.clean_target}',
                f'intitle:"WordPress" site:{self.clean_target}',
                f'intitle:"Admin" site:{self.clean_target}',
                f'intitle:"Login" site:{self.clean_target}',
                f'inurl:admin site:{self.clean_target}',
                f'inurl:login site:{self.clean_target}',
                f'filetype:env site:{self.clean_target}',
                f'inurl:.env site:{self.clean_target}',
                f'intitle:"Index of /" site:{self.clean_target}',
                f'inurl:/backup site:{self.clean_target}',
                f'inurl:/uploads site:{self.clean_target}',
                f'inurl:/api site:{self.clean_target}',
                f'inurl:/rest site:{self.clean_target}',
                f'inurl:/test site:{self.clean_target}',
                f'inurl:/dev site:{self.clean_target}',
                f'inurl:/staging site:{self.clean_target}',
            ]
        elif self.site_type == 'drupal':
            dorks = [
                f'inurl:/user/login site:{self.clean_target}',
                f'inurl:/user/register site:{self.clean_target}',
                f'intitle:"Drupal" site:{self.clean_target}',
                f'inurl:/sites/default site:{self.clean_target}',
                f'inurl:/sites/all site:{self.clean_target}',
                f'inurl:/core site:{self.clean_target}',
                f'inurl:/modules site:{self.clean_target}',
                f'inurl:/themes site:{self.clean_target}',
                f'inurl:/profiles site:{self.clean_target}',
                f'inurl:/vendor site:{self.clean_target}',
                f'inurl:/settings.php site:{self.clean_target}',
                f'filetype:php site:{self.clean_target}',
                f'filetype:sql site:{self.clean_target}',
                f'filetype:log site:{self.clean_target}',
                f'intitle:"Admin" site:{self.clean_target}',
                f'intitle:"Login" site:{self.clean_target}',
                f'inurl:admin site:{self.clean_target}',
                f'inurl:login site:{self.clean_target}',
                f'filetype:env site:{self.clean_target}',
                f'inurl:.env site:{self.clean_target}',
                f'intitle:"Index of /" site:{self.clean_target}',
                f'inurl:/backup site:{self.clean_target}',
                f'inurl:/uploads site:{self.clean_target}',
                f'inurl:/api site:{self.clean_target}',
                f'inurl:/test site:{self.clean_target}',
                f'inurl:/dev site:{self.clean_target}',
                f'inurl:/staging site:{self.clean_target}',
            ]
        elif self.site_type == 'joomla':
            dorks = [
                f'inurl:/administrator site:{self.clean_target}',
                f'intitle:"Joomla" site:{self.clean_target}',
                f'inurl:/components site:{self.clean_target}',
                f'inurl:/modules site:{self.clean_target}',
                f'inurl:/templates site:{self.clean_target}',
                f'inurl:/cache site:{self.clean_target}',
                f'inurl:/logs site:{self.clean_target}',
                f'inurl:/tmp site:{self.clean_target}',
                f'inurl:/language site:{self.clean_target}',
                f'inurl:/media site:{self.clean_target}',
                f'inurl:/plugins site:{self.clean_target}',
                f'inurl:/configuration.php site:{self.clean_target}',
                f'filetype:php site:{self.clean_target}',
                f'filetype:sql site:{self.clean_target}',
                f'filetype:log site:{self.clean_target}',
                f'intitle:"Login" site:{self.clean_target}',
                f'intitle:"Admin" site:{self.clean_target}',
                f'inurl:admin site:{self.clean_target}',
                f'inurl:login site:{self.clean_target}',
                f'filetype:env site:{self.clean_target}',
                f'inurl:.env site:{self.clean_target}',
                f'intitle:"Index of /" site:{self.clean_target}',
                f'inurl:/backup site:{self.clean_target}',
                f'inurl:/uploads site:{self.clean_target}',
                f'inurl:/api site:{self.clean_target}',
                f'inurl:/test site:{self.clean_target}',
                f'inurl:/dev site:{self.clean_target}',
                f'inurl:/staging site:{self.clean_target}',
            ]
        else:
            dorks = [
                f'inurl:admin site:{self.clean_target}',
                f'inurl:login site:{self.clean_target}',
                f'inurl:administrator site:{self.clean_target}',
                f'inurl:panel site:{self.clean_target}',
                f'inurl:dashboard site:{self.clean_target}',
                f'intitle:"Login" site:{self.clean_target}',
                f'intitle:"Admin" site:{self.clean_target}',
                f'filetype:conf site:{self.clean_target}',
                f'filetype:env site:{self.clean_target}',
                f'inurl:.env site:{self.clean_target}',
                f'filetype:xml site:{self.clean_target}',
                f'filetype:json site:{self.clean_target}',
                f'filetype:sql site:{self.clean_target}',
                f'filetype:bak site:{self.clean_target}',
                f'filetype:old site:{self.clean_target}',
                f'intitle:"Index of /" site:{self.clean_target}',
                f'intitle:"Error" site:{self.clean_target}',
                f'intext:"SQL" site:{self.clean_target}',
                f'intext:"Error" site:{self.clean_target}',
                f'intext:"Access denied" site:{self.clean_target}',
                f'inurl:/backup site:{self.clean_target}',
                f'inurl:/logs site:{self.clean_target}',
                f'filetype:log site:{self.clean_target}',
                f'inurl:/uploads site:{self.clean_target}',
                f'inurl:/api site:{self.clean_target}',
                f'inurl:/test site:{self.clean_target}',
                f'inurl:/dev site:{self.clean_target}',
                f'inurl:/staging site:{self.clean_target}',
                f'inurl:/demo site:{self.clean_target}',
                f'inurl:/tmp site:{self.clean_target}',
                f'inurl:/cache site:{self.clean_target}'
            ]
        
        print(f"{Colors.GREEN}✅ Generated {len(dorks)} dorks for {self.site_type.upper()}{Colors.RESET}")
        return dorks

    def run_pagodo_scan(self, dorks):
        """Pagodo স্ক্যান - প্রতিটি ডর্কের জন্য নতুন প্রক্সি"""
        print(f"\n{Colors.MAGENTA}{'='*70}{Colors.RESET}")
        print(f"{Colors.BOLD}🚀 PHASE 3: PAGODO SCAN{Colors.RESET}")
        print(f"{Colors.MAGENTA}{'='*70}{Colors.RESET}")
        
        if not self.pagodo_path:
            print(f"{Colors.RED}❌ Pagodo not available{Colors.RESET}")
            return []
        
        print(f"{Colors.CYAN}📊 Total dorks: {len(dorks)}{Colors.RESET}")
        print(f"{Colors.CYAN}🔑 Working proxies: {len(self.target_working_proxies)}{Colors.RESET}")
        print(f"{Colors.BLUE}⏱️ Estimated time: ~{len(dorks) * 25 / 60:.1f} minutes{Colors.RESET}")
        print(f"{Colors.YELLOW}{'='*70}{Colors.RESET}")
        
        found_urls = []
        total_dorks = len(dorks)
        start_time = time.time()
        self.scan_stats['start_time'] = start_time
        used_proxies = []
        failed_proxies = []
        
        for i, dork in enumerate(dorks, 1):
            # প্রতিটি ডর্কের জন্য নতুন প্রক্সি
            proxy = self.get_next_proxy()
            
            if proxy in failed_proxies:
                proxy = self.get_next_proxy()
            
            elapsed = time.time() - start_time
            avg_time = elapsed / i if i > 0 else 0
            remaining = avg_time * (total_dorks - i)
            
            print(f"\n{Colors.MAGENTA}━━━ [ {Colors.BOLD}{i}/{total_dorks}{Colors.RESET}{Colors.MAGENTA} ] ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━{Colors.RESET}")
            print(f"{Colors.CYAN}   ⏱️  Elapsed: {elapsed/60:.1f}m | Remaining: {remaining/60:.1f}m | Progress: {int(i/total_dorks*100)}%{Colors.RESET}")
            print(f"{Colors.BLUE}   📊 Found: {len(found_urls)} | Blocked: {self.block_count}{Colors.RESET}")
            
            if proxy:
                used_proxies.append(proxy)
                print(f"{Colors.MAGENTA}   🔑 Proxy: {proxy[:50]}... ({len(used_proxies)}/{len(self.target_working_proxies)}){Colors.RESET}")
            else:
                print(f"{Colors.YELLOW}   🔑 Proxy: None (Direct){Colors.RESET}")
            
            print(f"{Colors.MAGENTA}   📝 Dork: {dork[:80]}{Colors.RESET}")
            
            temp_dorks_file = f"{self.results_dir}/temp_dork_{i}.txt"
            with open(temp_dorks_file, 'w') as f:
                f.write(dork)
            
            temp_output = f"{self.results_dir}/temp_results_{i}.txt"
            
            if proxy:
                cmd = (f"{self.pagodo_path} -g {temp_dorks_file} "
                       f"-d {self.clean_target} "
                       f"-s {temp_output} "
                       f"-p {proxy} "
                       f"-i 15 "
                       f"-x 25 "
                       f"-m 10 "
                       f"-l "
                       f"-v 1")
            else:
                cmd = (f"{self.pagodo_path} -g {temp_dorks_file} "
                       f"-d {self.clean_target} "
                       f"-s {temp_output} "
                       f"-i 20 "
                       f"-x 30 "
                       f"-m 10 "
                       f"-l "
                       f"-v 1")
            
            print(f"{Colors.CYAN}   ▶️ Running...{Colors.RESET}")
            print(f"{Colors.BLUE}{'─'*70}{Colors.RESET}")
            
            try:
                process = subprocess.Popen(
                    cmd,
                    shell=True,
                    stdout=subprocess.PIPE,
                    stderr=subprocess.STDOUT,
                    text=True,
                    bufsize=1,
                    universal_newlines=True
                )
                
                blocked = False
                dork_found = []
                request_sent = False
                google_response = False
                
                while True:
                    line = process.stdout.readline()
                    if line == '' and process.poll() is not None:
                        break
                    if line:
                        line = line.rstrip()
                        if line:
                            self.scan_stats['total_requests'] += 1
                            
                            if 'Requesting URL' in line:
                                request_sent = True
                                print(f"{Colors.BLUE}   📤 {line}{Colors.RESET}")
                            
                            if 'Google' in line and '200' in line:
                                google_response = True
                                self.scan_stats['successful_requests'] += 1
                                print(f"{Colors.GREEN}   ✅ {line}{Colors.RESET}")
                            
                            if 'blocking' in line.lower() or 'blocked' in line.lower() or 'CAPTCHA' in line:
                                self.block_count += 1
                                blocked = True
                                self.scan_stats['blocked_requests'] += 1
                                print(f"{Colors.RED}   ⛔ BLOCKED! (Block #{self.block_count}){Colors.RESET}")
                                if proxy:
                                    failed_proxies.append(proxy)
                                    print(f"{Colors.YELLOW}   🔄 Removing failed proxy{Colors.RESET}")
                                process.terminate()
                                break
                            
                            if 'https://' in line or 'http://' in line:
                                print(f"{Colors.GREEN}   🟢 {line}{Colors.RESET}")
                                urls = re.findall(r'https?://[^\s]+', line)
                                for url in urls:
                                    if url not in found_urls:
                                        found_urls.append(url)
                                        dork_found.append(url)
                                        self.scan_stats['urls_found'] += 1
                            
                            elif 'Sleeping' in line:
                                print(f"{Colors.YELLOW}   ⏳ {line}{Colors.RESET}")
                            elif 'ERROR' in line or 'error' in line.lower():
                                self.scan_stats['failed_requests'] += 1
                                print(f"{Colors.RED}   ❌ {line}{Colors.RESET}")
                                if 'proxy' in line.lower() and proxy:
                                    failed_proxies.append(proxy)
                            elif 'Stats' in line or 'Found' in line:
                                print(f"{Colors.CYAN}   📊 {line}{Colors.RESET}")
                            else:
                                print(f"   {line}")
                
                if request_sent and google_response:
                    print(f"{Colors.GREEN}   ✅ Google responded successfully{Colors.RESET}")
                elif request_sent and not google_response:
                    print(f"{Colors.YELLOW}   ⚠️ Request sent but no Google response{Colors.RESET}")
                
                if dork_found:
                    print(f"{Colors.GREEN}   ✅ Found {len(dork_found)} URLs{Colors.RESET}")
                else:
                    print(f"{Colors.YELLOW}   ⚠️ No URLs found{Colors.RESET}")
                
                try:
                    os.remove(temp_dorks_file)
                    if os.path.exists(temp_output):
                        with open(temp_output, 'r') as f:
                            for line in f:
                                urls = re.findall(r'https?://[^\s]+', line)
                                for url in urls:
                                    if url not in found_urls:
                                        found_urls.append(url)
                        os.remove(temp_output)
                except:
                    pass
                
                if blocked:
                    print(f"{Colors.YELLOW}   🔄 Waiting 60s before retry...{Colors.RESET}")
                    time.sleep(60)
                    continue
                
                if i < total_dorks:
                    delay = random.randint(20, 30)
                    print(f"{Colors.YELLOW}   ⏳ Waiting {delay}s...{Colors.RESET}")
                    time.sleep(delay)
                    
            except Exception as e:
                print(f"{Colors.RED}❌ Error: {str(e)[:100]}{Colors.RESET}")
                if proxy:
                    failed_proxies.append(proxy)
                continue
        
        self.scan_stats['end_time'] = time.time()
        return found_urls

    def show_summary(self, results, elapsed):
        """ফাইনাল সারাংশ"""
        print(f"\n{Colors.MAGENTA}{'='*70}{Colors.RESET}")
        print(f"{Colors.BOLD}📊 SCAN COMPLETED!{Colors.RESET}")
        print(f"{Colors.MAGENTA}{'='*70}{Colors.RESET}")
        
        unique_urls = list(set(results))
        
        print(f"{Colors.CYAN}🎯 Target:{Colors.RESET} {self.target}")
        print(f"{Colors.CYAN}🔍 Site Type:{Colors.RESET} {self.site_type}")
        print(f"{Colors.CYAN}📊 Total Dorks:{Colors.RESET} {self.total_dorks}")
        print(f"{Colors.CYAN}🔗 URLs Found:{Colors.RESET} {len(unique_urls)}")
        print(f"{Colors.CYAN}⏱️ Time Taken:{Colors.RESET} {elapsed/60:.1f} minutes")
        print(f"{Colors.CYAN}🔄 Google Proxies:{Colors.RESET} {len(self.google_working_proxies)}")
        print(f"{Colors.CYAN}✅ Target Proxies:{Colors.RESET} {len(self.target_working_proxies)}")
        print(f"{Colors.CYAN}⛔ Blocks Detected:{Colors.RESET} {self.block_count}")
        
        print(f"\n{Colors.BOLD}📈 STATISTICS:{Colors.RESET}")
        print(f"{Colors.CYAN}   Total Requests:{Colors.RESET} {self.scan_stats['total_requests']}")
        print(f"{Colors.GREEN}   Successful:{Colors.RESET} {self.scan_stats['successful_requests']}")
        print(f"{Colors.RED}   Failed:{Colors.RESET} {self.scan_stats['failed_requests']}")
        print(f"{Colors.YELLOW}   Blocked:{Colors.RESET} {self.scan_stats['blocked_requests']}")
        
        print(f"{Colors.MAGENTA}{'='*70}{Colors.RESET}")

        if unique_urls:
            with open(f"{self.results_dir}/results.txt", 'w') as f:
                for url in sorted(unique_urls):
                    f.write(f"{url}\n")
            print(f"\n{Colors.GREEN}✅ Saved: {self.results_dir}/results.txt ({len(unique_urls)} URLs){Colors.RESET}")
            
            print(f"\n{Colors.CYAN}📋 Found URLs:{Colors.RESET}")
            for i, url in enumerate(sorted(unique_urls)[:20], 1):
                print(f"{Colors.GREEN}   {i}. {url}{Colors.RESET}")
            
            if len(unique_urls) > 20:
                print(f"{Colors.YELLOW}   ... and {len(unique_urls)-20} more{Colors.RESET}")
        else:
            print(f"\n{Colors.YELLOW}⚠️ No URLs found!{Colors.RESET}")
            print(f"{Colors.YELLOW}💡 Suggestions:{Colors.RESET}")
            print(f"   1. Try a different target")
            print(f"   2. Update proxies list")
            print(f"   3. Increase delay")
            print(f"   4. Use more specific dorks")

    def run(self):
        """মেইন"""
        print()
        print(f"{Colors.BOLD}{Colors.MAGENTA}")
        print("╔═══════════════════════════════════════════════════════════════╗")
        print("║     SMART PAGODO - COMPLETE EDITION                         ║")
        print("║     Proxy Pool + Site Detect + Smart Rotation              ║")
        print("╚═══════════════════════════════════════════════════════════════╝")
        print(Colors.RESET)

        print(f"{Colors.CYAN}🎯 Target: {self.target}{Colors.RESET}")
        print(f"{Colors.CYAN}📁 Results: {self.results_dir}{Colors.RESET}")
        print(f"{Colors.YELLOW}{'='*70}{Colors.RESET}")

        # Step 1: Install Pagodo
        if not self.check_and_install_pagodo():
            print(f"{Colors.RED}❌ Pagodo installation failed{Colors.RESET}")
            return

        # Step 2: Find working proxies and detect site
        working_proxies, site_type = self.find_all_working_proxies()
        
        if not working_proxies:
            print(f"{Colors.RED}❌ No working proxies found!{Colors.RESET}")
            return

        # Step 3: Generate dorks
        dorks = self.get_dorks()
        self.total_dorks = len(dorks)

        # Step 4: Run scan
        start_time = time.time()
        results = self.run_pagodo_scan(dorks)
        elapsed = time.time() - start_time

        # Step 5: Show summary
        self.show_summary(results, elapsed)

def main():
    if len(sys.argv) > 1:
        target = sys.argv[1]
    else:
        print(f"{Colors.YELLOW}📝 Enter target: {Colors.RESET}")
        target = input().strip()
    
    if not target:
        print(f"{Colors.RED}❌ No target!{Colors.RESET}")
        sys.exit(1)

    app = SmartPagodo(target)
    app.run()

if __name__ == "__main__":
    main()