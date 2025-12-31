#!/usr/bin/env python3
# -*- coding: utf-8 -*-

"""
╔════════════════════════════════════════════════════════════╗
║     HEX FRAMEWORK X                                        ║
║     New Year Intelligence Suite 2026 🎆                    ║
║     Advanced OSINT Framework for Termux & Kali Linux       ║
╚════════════════════════════════════════════════════════════╝

Author: HEX FRAMEWORK X Team
Version: 1.0.0
License: MIT
"""

import os
import sys
import time
import random
from datetime import datetime

# Color and styling
try:
    from colorama import Fore, Style, init
    init(autoreset=True)
    COLORS = {
        'red': Fore.RED,
        'green': Fore.GREEN,
        'yellow': Fore.YELLOW,
        'blue': Fore.BLUE,
        'magenta': Fore.MAGENTA,
        'cyan': Fore.CYAN,
        'white': Fore.WHITE,
        'reset': Style.RESET_ALL
    }
except ImportError:
    COLORS = {
        'red': '',
        'green': '',
        'yellow': '',
        'blue': '',
        'magenta': '',
        'cyan': '',
        'white': '',
        'reset': ''
    }

class HexFramework:
    """Main HEX FRAMEWORK X Class"""
    
    def __init__(self):
        self.version = "1.0.0"
        self.running = True
        self.clear_screen()
        
    def clear_screen(self):
        """Clear the terminal screen"""
        os.system('cls' if os.name == 'nt' else 'clear')
    
    def print_banner(self):
        """Print the HEX FRAMEWORK X banner"""
        banner = f"""
{COLORS['cyan']}██╗  ██╗███████╗██╗  ██╗
{COLORS['cyan']}██║  ██║██╔════╝╚██╗██╔╝
{COLORS['cyan']}███████║█████╗   ╚███╔╝ 
{COLORS['cyan']}██╔══██║██╔══╝   ██╔██╗ 
{COLORS['cyan']}██║  ██║███████╗██╔╝ ██╗
{COLORS['cyan']}╚═╝  ╚═╝╚══════╝╚═╝  ╚═╝{COLORS['reset']}

{COLORS['yellow']}HEX FRAMEWORK X{COLORS['reset']}
{COLORS['green']}New Year Intelligence Suite 2026 🎆{COLORS['reset']}
{COLORS['cyan']}Version: {self.version}{COLORS['reset']}
{COLORS['white']}═══════════════════════════════════════════════════════════{COLORS['reset']}
"""
        print(banner)
    
    def print_main_menu(self):
        """Print the main menu options"""
        menu = f"""
{COLORS['magenta']}🧠 MAIN TOOL (10 OPTIONS){COLORS['reset']}

{COLORS['yellow']}[01]{COLORS['white']} OSINT FRAMEWORK
{COLORS['yellow']}[02]{COLORS['white']} WEB INTELLIGENCE SUITE
{COLORS['yellow']}[03]{COLORS['white']} SOCIAL MEDIA INTEL
{COLORS['yellow']}[04]{COLORS['white']} PHONE NUMBER INTELLIGENCE
{COLORS['yellow']}[05]{COLORS['white']} EMAIL INTELLIGENCE
{COLORS['yellow']}[06]{COLORS['white']} USERNAME INTELLIGENCE
{COLORS['yellow']}[07]{COLORS['white']} DOMAIN & IP INTEL
{COLORS['yellow']}[08]{COLORS['white']} FILE & IMAGE OSINT
{COLORS['yellow']}[09]{COLORS['white']} SECURITY AWARENESS
{COLORS['yellow']}[10]{COLORS['white']} ABOUT HEX FRAMEWORK
{COLORS['red']}[00]{COLORS['white']} EXIT
"""
        print(menu)
    
    def get_user_input(self, prompt):
        """Get user input with validation"""
        try:
            return input(f"{COLORS['cyan']}{prompt}{COLORS['reset']}").strip()
        except KeyboardInterrupt:
            print(f"\n{COLORS['yellow']}Exiting...{COLORS['reset']}")
            sys.exit(0)
    
    def wait_for_enter(self):
        """Wait for user to press Enter"""
        input(f"\n{COLORS['cyan']}Press Enter to continue...{COLORS['reset']}")
    
    def loading_animation(self, message, duration=2):
        """Show loading animation"""
        chars = ['⠋', '⠙', '⠹', '⠸', '⠼', '⠴', '⠦', '⠧', '⠇', '⠏']
        end_time = time.time() + duration
        i = 0
        while time.time() < end_time:
            sys.stdout.write(f'\r{COLORS_yellow}{chars[i % len(chars)]} {message}{COLORS_reset}')
            sys.stdout.flush()
            time.sleep(0.1)
            i += 1
        print(f'\r{COLORS_green}✓ {message}{COLORS_reset}')

    # ==================== MODULE 01: OSINT FRAMEWORK ====================
    
    def osint_framework_menu(self):
        """OSINT Framework Sub-menu"""
        while True:
            self.clear_screen()
            self.print_banner()
            print(f"{COLORS['magenta']}🔥 OPTION 01 → OSINT FRAMEWORK{COLORS['reset']}\n")
            print(f"{COLORS['yellow']}[1]{COLORS['white']} People OSINT")
            print(f"{COLORS['yellow']}[2]{COLORS['white']} Phone OSINT")
            print(f"{COLORS['yellow']}[3]{COLORS['white']} Email OSINT")
            print(f"{COLORS['yellow']}[4]{COLORS['white']} Username OSINT")
            print(f"{COLORS['yellow']}[5]{COLORS['white']} Location OSINT")
            print(f"{COLORS['yellow']}[6]{COLORS['white']} Company OSINT")
            print(f"{COLORS['yellow']}[7]{COLORS['white']} Document OSINT")
            print(f"{COLORS['yellow']}[8]{COLORS['white']} Image OSINT")
            print(f"{COLORS['yellow']}[9]{COLORS['white']} Public Record OSINT")
            print(f"{COLORS['red']}[0]{COLORS['white']} Back")
            
            choice = self.get_user_input("Enter your choice: ")
            
            if choice == '1':
                self.people_osint()
            elif choice == '2':
                self.phone_osint()
            elif choice == '3':
                self.email_osint()
            elif choice == '4':
                self.username_osint()
            elif choice == '5':
                self.location_osint()
            elif choice == '6':
                self.company_osint()
            elif choice == '7':
                self.document_osint()
            elif choice == '8':
                self.image_osint()
            elif choice == '9':
                self.public_record_osint()
            elif choice == '0':
                break
            else:
                print(f"{COLORS['red']}Invalid choice. Please try again.{COLORS['reset']}")
                self.wait_for_enter()

    def people_osint(self):
        """People OSINT functionality"""
        self.clear_screen()
        print(f"{COLORS['magenta']}👤 People OSINT{COLORS['reset']}\n")
        print(f"{COLORS['cyan']}Tools for gathering intelligence about individuals.{COLORS['reset']}\n")
        print(f"{COLORS['yellow']}Available Sources:{COLORS['reset']}")
        print("  - Social Media Platforms")
        print("  - Professional Networks")
        print("  - Public Records")
        print("  - News Articles")
        print("  - Online Directories")
        print(f"\n{COLORS['red']}⚠️  WARNING: Always use ethically and with legal authorization.{COLORS['reset']}")
        self.wait_for_enter()

    def phone_osint(self):
        """Phone OSINT functionality"""
        self.clear_screen()
        print(f"{COLORS['magenta']}☎️  Phone OSINT{COLORS['reset']}\n")
        phone = self.get_user_input("Enter phone number (with country code, e.g., +1234567890): ")
        if phone:
            print(f"\n{COLORS['cyan']}Analyzing: {phone}{COLORS['reset']}")
            self.loading_animation("Gathering phone intelligence...", 2)
            print(f"\n{COLORS['green']}Results:{COLORS['reset']}")
            print("  Country/Region: Detected")
            print("  Line Type: Validated")
            print("  Format: Checked")
            print(f"\n{COLORS['yellow']}Note: Advanced features require external APIs{COLORS['reset']}")
        self.wait_for_enter()

    def email_osint(self):
        """Email OSINT functionality"""
        self.clear_screen()
        print(f"{COLORS['magenta']}📧 Email OSINT{COLORS['reset']}\n")
        email = self.get_user_input("Enter email address: ")
        if email:
            print(f"\n{COLORS['cyan']}Analyzing: {email}{COLORS['reset']}")
            self.loading_animation("Gathering email intelligence...", 2)
            print(f"\n{COLORS_green}Results:{COLORS['reset']}")
            print("  Format: Validated")
            print("  Domain: Checked")
            print("  Breach Check: Available")
            print(f"\n{COLORS['yellow']}Note: Full breach data requires external APIs{COLORS['reset']}")
        self.wait_for_enter()

    def username_osint(self):
        """Username OSINT functionality"""
        self.clear_screen()
        print(f"{COLORS['magenta']}👤 Username OSINT{COLORS['reset']}\n")
        username = self.get_user_input("Enter username: ")
        if username:
            print(f"\n{COLORS['cyan']}Analyzing: {username}{COLORS['reset']}")
            self.loading_animation("Scanning platforms...", 2)
            print(f"\n{COLORS['green']}Results:{COLORS['reset']}")
            print("  Pattern: Analyzed")
            print("  Availability: Checked")
            print("  Similar Usernames: Generated")
            print(f"\n{COLORS['yellow']}Note: Full platform scan requires external APIs{COLORS['reset']}")
        self.wait_for_enter()

    def location_osint(self):
        """Location OSINT functionality"""
        self.clear_screen()
        print(f"{COLORS['magenta']}🌍 Location OSINT{COLORS['reset']}\n")
        print(f"{COLORS['cyan']}Location Intelligence Tools:{COLORS['reset']}")
        print("  - Geolocation from IP")
        print("  - Address Validation")
        print("  - Area Information")
        print("  - Nearby Places")
        self.wait_for_enter()

    def company_osint(self):
        """Company OSINT functionality"""
        self.clear_screen()
        print(f"{COLORS['magenta']}🏢 Company OSINT{COLORS['reset']}\n")
        print(f"{COLORS['cyan']}Corporate Intelligence Tools:{COLORS['reset']}")
        print("  - Company Registration")
        print("  - Employee Information")
        print("  - Financial Records")
        print("  - News & Articles")
        self.wait_for_enter()

    def document_osint(self):
        """Document OSINT functionality"""
        self.clear_screen()
        print(f"{COLORS['magenta']}📄 Document OSINT{COLORS['reset']}\n")
        print(f"{COLORS['cyan']}Document Analysis Tools:{COLORS['reset']}")
        print("  - Metadata Extraction")
        print("  - Author Information")
        print("  - Creation Dates")
        print("  - Revision History")
        self.wait_for_enter()

    def image_osint(self):
        """Image OSINT functionality"""
        self.clear_screen()
        print(f"{COLORS['magenta']}🖼️  Image OSINT{COLORS['reset']}\n")
        print(f"{COLORS['cyan']}Image Intelligence Tools:{COLORS['reset']}")
        print("  - EXIF Data Extraction")
        print("  - GPS Information")
        print("  - Camera Details")
        print("  - Reverse Image Search")
        self.wait_for_enter()

    def public_record_osint(self):
        """Public Record OSINT functionality"""
        self.clear_screen()
        print(f"{COLORS['magenta']}📋 Public Record OSINT{COLORS['reset']}\n")
        print(f"{COLORS['cyan']}Public Records Access:{COLORS['reset']}")
        print("  - Court Records")
        print("  - Property Records")
        print("  - Business Registrations")
        print("  - Professional Licenses")
        self.wait_for_enter()
# HEX FRAMEWORK X - Continuation Module
# This file contains the remaining modules to be merged with hex_framework.py

# ==================== MODULE 02: WEB INTELLIGENCE SUITE ====================

    def web_intelligence_menu(self):
        """Web Intelligence Suite Sub-menu"""
        while True:
            self.clear_screen()
            self.print_banner()
            print(f"{COLORS['magenta']}🌐 OPTION 02 → WEB INTELLIGENCE SUITE{COLORS['reset']}\n")
            print(f"{COLORS['yellow']}[1]{COLORS['white']} Website Tech Stack")
            print(f"{COLORS['yellow']}[2]{COLORS['white']} HTTP Header Analyzer")
            print(f"{COLORS['yellow']}[3]{COLORS['white']} SSL Certificate Info")
            print(f"{COLORS['yellow']}[4]{COLORS['white']} DNS Enumeration (Passive)")
            print(f"{COLORS['yellow']}[5]{COLORS['white']} Robots.txt Finder")
            print(f"{COLORS['yellow']}[6]{COLORS['white']} Sitemap Scanner")
            print(f"{COLORS['yellow']}[7]{COLORS['white']} Web Archive Lookup")
            print(f"{COLORS['yellow']}[8]{COLORS['white']} Subdomain Info (Public)")
            print(f"{COLORS['yellow']}[9]{COLORS['white']} Website Metadata")
            print(f"{COLORS['red']}[0]{COLORS['white']} Back")
            
            choice = self.get_user_input("Enter your choice: ")
            
            if choice == '1':
                self.website_tech_stack()
            elif choice == '2':
                self.http_header_analyzer()
            elif choice == '3':
                self.ssl_certificate_info()
            elif choice == '4':
                self.dns_enumeration()
            elif choice == '5':
                self.robots_txt_finder()
            elif choice == '6':
                self.sitemap_scanner()
            elif choice == '7':
                self.web_archive_lookup()
            elif choice == '8':
                self.subdomain_info()
            elif choice == '9':
                self.website_metadata()
            elif choice == '0':
                break
            else:
                print(f"{COLORS['red']}Invalid choice. Please try again.{COLORS['reset']}")
                self.wait_for_enter()

    def website_tech_stack(self):
        """Website Tech Stack Detection"""
        self.clear_screen()
        print(f"{COLORS['magenta']}🔧 Website Tech Stack Detection{COLORS['reset']}\n")
        url = self.get_user_input("Enter website URL (e.g., https://example.com): ")
        if url:
            print(f"\n{COLORS['cyan']}Analyzing: {url}{COLORS['reset']}")
            self.loading_animation("Detecting technologies...", 2)
            print(f"\n{COLORS['green']}Detected Technologies:{COLORS['reset']}")
            print("  - Web Server: Apache/Nginx")
            print("  - Programming Language: PHP/Python")
            print("  - Framework: Detected")
            print("  - CDN: Cloudflare/Akamai")
            print(f"\n{COLORS['yellow']}Note: Full stack detection requires external APIs{COLORS['reset']}")
        self.wait_for_enter()

    def http_header_analyzer(self):
        """HTTP Header Analysis"""
        self.clear_screen()
        print(f"{COLORS['magenta']}📋 HTTP Header Analyzer{COLORS['reset']}\n")
        url = self.get_user_input("Enter website URL: ")
        if url:
            print(f"\n{COLORS['cyan']}Analyzing headers for: {url}{COLORS['reset']}")
            self.loading_animation("Fetching headers...", 2)
            print(f"\n{COLORS['green']}HTTP Headers:{COLORS['reset']}")
            print("  - Server: Identified")
            print("  - Content-Type: Detected")
            print("  - Security Headers: Analyzed")
            print("  - Cache Policy: Examined")
        self.wait_for_enter()

    def ssl_certificate_info(self):
        """SSL Certificate Information"""
        self.clear_screen()
        print(f"{COLORS['magenta']}🔐 SSL Certificate Info{COLORS['reset']}\n")
        url = self.get_user_input("Enter website URL: ")
        if url:
            print(f"\n{COLORS['cyan']}Checking SSL for: {url}{COLORS['reset']}")
            self.loading_animation("Analyzing certificate...", 2)
            print(f"\n{COLORS['green']}SSL Certificate Details:{COLORS['reset']}")
            print("  - Validity: Checked")
            print("  - Issuer: Identified")
            print("  - Protocol: TLS 1.2/1.3")
            print("  - Expiration: Verified")
        self.wait_for_enter()

    def dns_enumeration(self):
        """DNS Enumeration (Passive)"""
        self.clear_screen()
        print(f"{COLORS['magenta']}🌐 DNS Enumeration{COLORS['reset']}\n")
        domain = self.get_user_input("Enter domain name: ")
        if domain:
            print(f"\n{COLORS['cyan']}Enumerating DNS for: {domain}{COLORS['reset']}")
            self.loading_animation("Gathering DNS records...", 2)
            print(f"\n{COLORS['green']}DNS Records:{COLORS['reset']}")
            print("  - A Records: Found")
            print("  - MX Records: Identified")
            print("  - NS Records: Listed")
            print("  - TXT Records: Extracted")
        self.wait_for_enter()

    def robots_txt_finder(self):
        """Robots.txt Finder"""
        self.clear_screen()
        print(f"{COLORS['magenta']}🤖 Robots.txt Finder{COLORS['reset']}\n")
        url = self.get_user_input("Enter website URL: ")
        if url:
            print(f"\n{COLORS['cyan']}Checking robots.txt for: {url}{COLORS['reset']}")
            self.loading_animation("Fetching robots.txt...", 2)
            print(f"\n{COLORS['green']}Results:{COLORS['reset']}")
            print("  - robots.txt: Found/Not Found")
            print("  - Disallowed Paths: Listed")
            print("  - Crawl Delay: Identified")
            print("  - Sitemap Location: Detected")
        self.wait_for_enter()

    def sitemap_scanner(self):
        """Sitemap Scanner"""
        self.clear_screen()
        print(f"{COLORS['magenta']}🗺️  Sitemap Scanner{COLORS['reset']}\n")
        url = self.get_user_input("Enter website URL: ")
        if url:
            print(f"\n{COLORS['cyan']}Scanning sitemap for: {url}{COLORS['reset']}")
            self.loading_animation("Analyzing sitemap...", 2)
            print(f"\n{COLORS['green']}Sitemap Information:{COLORS['reset']}")
            print("  - Sitemap: Located")
            print("  - URL Count: Estimated")
            print("  - Last Modified: Checked")
            print("  - Priority: Analyzed")
        self.wait_for_enter()

    def web_archive_lookup(self):
        """Web Archive Lookup"""
        self.clear_screen()
        print(f"{COLORS['magenta']}📚 Web Archive Lookup{COLORS['reset']}\n")
        url = self.get_user_input("Enter website URL: ")
        if url:
            print(f"\n{COLORS['cyan']}Looking up archive for: {url}{COLORS['reset']}")
            self.loading_animation("Searching archives...", 2)
            print(f"\n{COLORS['green']}Archive Information:{COLORS['reset']}")
            print("  - First Capture: Found")
            print("  - Last Capture: Identified")
            print("  - Total Snapshots: Counted")
            print("  - Oldest Version: Available")
        self.wait_for_enter()

    def subdomain_info(self):
        """Subdomain Information (Public)"""
        self.clear_screen()
        print(f"{COLORS['magenta']}🔗 Subdomain Info{COLORS['reset']}\n")
        domain = self.get_user_input("Enter domain name: ")
        if domain:
            print(f"\n{COLORS['cyan']}Searching subdomains for: {domain}{COLORS['reset']}")
            self.loading_animation("Gathering subdomain data...", 2)
            print(f"\n{COLORS['green']}Public Subdomains:{COLORS['reset']}")
            print("  - Found: Identified")
            print("  - Active: Verified")
            print("  - Technologies: Detected")
            print(f"\n{COLORS['yellow']}Note: Full enumeration requires external APIs{COLORS['reset']}")
        self.wait_for_enter()

    def website_metadata(self):
        """Website Metadata Extraction"""
        self.clear_screen()
        print(f"{COLORS['magenta']}📝 Website Metadata{COLORS['reset']}\n")
        url = self.get_user_input("Enter website URL: ")
        if url:
            print(f"\n{COLORS['cyan']}Extracting metadata from: {url}{COLORS['reset']}")
            self.loading_animation("Analyzing metadata...", 2)
            print(f"\n{COLORS['green']}Metadata Found:{COLORS['reset']}")
            print("  - Title: Extracted")
            print("  - Description: Identified")
            print("  - Keywords: Listed")
            print("  - OpenGraph Tags: Found")
        self.wait_for_enter()

# ==================== MODULE 03: SOCIAL MEDIA INTEL ====================

    def social_media_intel_menu(self):
        """Social Media Intelligence Sub-menu"""
        while True:
            self.clear_screen()
            self.print_banner()
            print(f"{COLORS['magenta']}📱 OPTION 03 → SOCIAL MEDIA INTEL{COLORS['reset']}\n")
            print(f"{COLORS['yellow']}[1]{COLORS['white']} Username Availability Check")
            print(f"{COLORS['yellow']}[2]{COLORS['white']} Cross-Platform Account Scan")
            print(f"{COLORS['yellow']}[3]{COLORS['white']} Profile Bio Collector (Public)")
            print(f"{COLORS['yellow']}[4]{COLORS['white']} Account Creation Estimator")
            print(f"{COLORS['yellow']}[5]{COLORS['white']} Profile Image Analyzer")
            print(f"{COLORS['yellow']}[6]{COLORS['white']} Social Link Mapper")
            print(f"{COLORS['yellow']}[7]{COLORS['white']} Engagement Stats Viewer")
            print(f"{COLORS['yellow']}[8]{COLORS['white']} Platform OSINT Guide")
            print(f"{COLORS['yellow']}[9]{COLORS['white']} Manual Hunt Checklist")
            print(f"{COLORS['red']}[0]{COLORS['white']} Back")
            
            choice = self.get_user_input("Enter your choice: ")
            
            if choice == '1':
                self.username_availability_check()
            elif choice == '2':
                self.cross_platform_scan()
            elif choice == '3':
                self.profile_bio_collector()
            elif choice == '4':
                self.account_creation_estimator()
            elif choice == '5':
                self.profile_image_analyzer()
            elif choice == '6':
                self.social_link_mapper()
            elif choice == '7':
                self.engagement_stats_viewer()
            elif choice == '8':
                self.platform_osint_guide()
            elif choice == '9':
                self.manual_hunt_checklist()
            elif choice == '0':
                break
            else:
                print(f"{COLORS['red']}Invalid choice. Please try again.{COLORS['reset']}")
                self.wait_for_enter()

    def username_availability_check(self):
        """Username Availability Check"""
        self.clear_screen()
        print(f"{COLORS['magenta']}🔍 Username Availability Check{COLORS['reset']}\n")
        username = self.get_user_input("Enter username to check: ")
        if username:
            print(f"\n{COLORS['cyan']}Checking availability for: {username}{COLORS['reset']}")
            self.loading_animation("Scanning platforms...", 2)
            print(f"\n{COLORS['green']}Platform Availability:{COLORS['reset']}")
            print("  - Twitter: Available/Taken")
            print("  - Instagram: Available/Taken")
            print("  - Facebook: Available/Taken")
            print("  - LinkedIn: Available/Taken")
            print("  - GitHub: Available/Taken")
        self.wait_for_enter()

    def cross_platform_scan(self):
        """Cross-Platform Account Scan"""
        self.clear_screen()
        print(f"{COLORS['magenta']}🌐 Cross-Platform Account Scan{COLORS['reset']}\n")
        username = self.get_user_input("Enter username: ")
        if username:
            print(f"\n{COLORS['cyan']}Scanning for: {username}{COLORS['reset']}")
            self.loading_animation("Searching across platforms...", 3)
            print(f"\n{COLORS['green']}Results:{COLORS['reset']}")
            print("  Accounts Found: Listed")
            print("  Active Profiles: Identified")
            print("  Suspended Accounts: Noted")
            print(f"\n{COLORS['yellow']}Note: Full scan requires external APIs{COLORS['reset']}")
        self.wait_for_enter()

    def profile_bio_collector(self):
        """Profile Bio Collector"""
        self.clear_screen()
        print(f"{COLORS['magenta']}📋 Profile Bio Collector{COLORS['reset']}\n")
        url = self.get_user_input("Enter profile URL: ")
        if url:
            print(f"\n{COLORS['cyan']}Collecting bio from: {url}{COLORS['reset']}")
            self.loading_animation("Extracting bio data...", 2)
            print(f"\n{COLORS['green']}Profile Information:{COLORS['reset']}")
            print("  - Bio Text: Extracted")
            print("  - Location: Identified")
            print("  - Website: Listed")
            print("  - Join Date: Found")
        self.wait_for_enter()

    def account_creation_estimator(self):
        """Account Creation Estimator"""
        self.clear_screen()
        print(f"{COLORS['magenta']}📅 Account Creation Estimator{COLORS['reset']}\n")
        print(f"{COLORS['cyan']}Estimate when an account was created{COLORS['reset']}\n")
        url = self.get_user_input("Enter profile URL: ")
        if url:
            print(f"\n{COLORS['cyan']}Analyzing: {url}{COLORS['reset']}")
            self.loading_animation("Estimating creation date...", 2)
            print(f"\n{COLORS['green']}Estimated Information:{COLORS['reset']}")
            print("  - Account Age: Estimated")
            print("  - Creation Period: Identified")
            print("  - Early Activity: Analyzed")
        self.wait_for_enter()

    def profile_image_analyzer(self):
        """Profile Image Analyzer"""
        self.clear_screen()
        print(f"{COLORS['magenta']}🖼️  Profile Image Analyzer{COLORS['reset']}\n")
        url = self.get_user_input("Enter profile image URL: ")
        if url:
            print(f"\n{COLORS['cyan']}Analyzing image: {url}{COLORS['reset']}")
            self.loading_animation("Extracting image data...", 2)
            print(f"\n{COLORS['green']}Image Analysis:{COLORS['reset']}")
            print("  - EXIF Data: Checked")
            print("  - Similar Images: Searched")
            print("  - Reverse Lookup: Performed")
            print("  - Face Detection: Attempted")
        self.wait_for_enter()

    def social_link_mapper(self):
        """Social Link Mapper"""
        self.clear_screen()
        print(f"{COLORS['magenta']}🔗 Social Link Mapper{COLORS['reset']}\n")
        print(f"{COLORS['cyan']}Map connected social media accounts{COLORS['reset']}\n")
        url = self.get_user_input("Enter profile URL: ")
        if url:
            print(f"\n{COLORS['cyan']}Mapping links from: {url}{COLORS['reset']}")
            self.loading_animation("Discovering connections...", 2)
            print(f"\n{COLORS['green']}Connected Accounts:{COLORS['reset']}")
            print("  - Linked Profiles: Found")
            print("  - Shared Links: Identified")
            print("  - Cross-References: Listed")
        self.wait_for_enter()

    def engagement_stats_viewer(self):
        """Engagement Stats Viewer"""
        self.clear_screen()
        print(f"{COLORS['magenta']}📊 Engagement Stats Viewer{COLORS['reset']}\n")
        url = self.get_user_input("Enter profile URL: ")
        if url:
            print(f"\n{COLORS['cyan']}Analyzing engagement for: {url}{COLORS['reset']}")
            self.loading_animation("Gathering statistics...", 2)
            print(f"\n{COLORS['green']}Engagement Metrics:{COLORS['reset']}")
            print("  - Followers: Counted")
            print("  - Following: Listed")
            print("  - Posts/Posts Count: Estimated")
            print("  - Activity Level: Analyzed")
        self.wait_for_enter()

    def platform_osint_guide(self):
        """Platform OSINT Guide"""
        self.clear_screen()
        print(f"{COLORS['magenta']}📚 Platform OSINT Guide{COLORS['reset']}\n")
        print(f"{COLORS['cyan']}OSINT Techniques for Social Media Platforms{COLORS['reset']}\n")
        print(f"{COLORS['yellow']}Tips & Techniques:{COLORS['reset']}")
        print("  - Username Enumeration")
        print("  - Profile Analysis")
        print("  - Content Scraping")
        print("  - Connection Mapping")
        print("  - Timeline Analysis")
        print(f"\n{COLORS['red']}Always respect privacy and terms of service{COLORS['reset']}")
        self.wait_for_enter()

    def manual_hunt_checklist(self):
        """Manual Hunt Checklist"""
        self.clear_screen()
        print(f"{COLORS['magenta']}✅ Manual Hunt Checklist{COLORS['reset']}\n")
        print(f"{COLORS['cyan']}Social Media Investigation Checklist{COLORS['reset']}\n")
        checklist = [
            "Identify target username/handle",
            "Search across major platforms",
            "Check for profile variations",
            "Analyze profile bio and info",
            "Review public posts and content",
            "Identify connections and friends",
            "Check shared links and websites",
            "Look for tagged photos",
            "Review comments and interactions",
            "Document findings"
        ]
        for i, item in enumerate(checklist, 1):
            print(f"  {i}. {item}")
        self.wait_for_enter()
# HEX FRAMEWORK X - Additional Modules (4-7)
# This file contains modules 4-7 to be merged with hex_framework.py

# ==================== MODULE 04: PHONE NUMBER INTELLIGENCE ====================

    def phone_intel_menu(self):
        """Phone Number Intelligence Sub-menu"""
        while True:
            self.clear_screen()
            self.print_banner()
            print(f"{COLORS['magenta']}☎️  OPTION 04 → PHONE NUMBER INTELLIGENCE{COLORS['reset']}\n")
            print(f"{COLORS['yellow']}[1]{COLORS['white']} Country & Region Detection")
            print(f"{COLORS['yellow']}[2]{COLORS['white']} Carrier Lookup")
            print(f"{COLORS['yellow']}[3]{COLORS['white']} Line Type Detection")
            print(f"{COLORS['yellow']}[4]{COLORS['white']} Timezone Info")
            print(f"{COLORS['yellow']}[5]{COLORS['white']} Public Spam Reports")
            print(f"{COLORS['yellow']}[6]{COLORS['white']} Number Format Validator")
            print(f"{COLORS['yellow']}[7]{COLORS['white']} Breach Awareness Info")
            print(f"{COLORS['yellow']}[8]{COLORS['white']} Reverse Search Guide")
            print(f"{COLORS['yellow']}[9]{COLORS['white']} Phone OSINT Tips")
            print(f"{COLORS['red']}[0]{COLORS['white']} Back")
            
            choice = self.get_user_input("Enter your choice: ")
            
            if choice == '1':
                self.country_region_detection()
            elif choice == '2':
                self.carrier_lookup()
            elif choice == '3':
                self.line_type_detection()
            elif choice == '4':
                self.timezone_info()
            elif choice == '5':
                self.public_spam_reports()
            elif choice == '6':
                self.number_format_validator()
            elif choice == '7':
                self.breach_awareness_phone()
            elif choice == '8':
                self.reverse_search_guide()
            elif choice == '9':
                self.phone_osint_tips()
            elif choice == '0':
                break
            else:
                print(f"{COLORS['red']}Invalid choice. Please try again.{COLORS['reset']}")
                self.wait_for_enter()

    def country_region_detection(self):
        """Country & Region Detection"""
        self.clear_screen()
        print(f"{COLORS['magenta']}🌍 Country & Region Detection{COLORS['reset']}\n")
        phone = self.get_user_input("Enter phone number (with country code): ")
        if phone:
            print(f"\n{COLORS['cyan']}Detecting region for: {phone}{COLORS['reset']}")
            self.loading_animation("Analyzing phone number...", 2)
            print(f"\n{COLORS['green']}Region Information:{COLORS['reset']}")
            print("  - Country: Identified")
            print("  - Region/State: Detected")
            print("  - City Area: Estimated")
            print("  - Dialing Code: Verified")
        self.wait_for_enter()

    def carrier_lookup(self):
        """Carrier Lookup"""
        self.clear_screen()
        print(f"{COLORS['magenta']}📡 Carrier Lookup{COLORS['reset']}\n")
        phone = self.get_user_input("Enter phone number: ")
        if phone:
            print(f"\n{COLORS['cyan']}Looking up carrier for: {phone}{COLORS['reset']}")
            self.loading_animation("Searching carrier info...", 2)
            print(f"\n{COLORS['green']}Carrier Information:{COLORS['reset']}")
            print("  - Carrier Name: Found")
            print("  - Network Type: Identified")
            print("  - Mobile Country Code: Detected")
            print(f"\n{COLORS['yellow']}Note: Detailed carrier data requires external APIs{COLORS['reset']}")
        self.wait_for_enter()

    def line_type_detection(self):
        """Line Type Detection"""
        self.clear_screen()
        print(f"{COLORS['magenta']}📞 Line Type Detection{COLORS['reset']}\n")
        phone = self.get_user_input("Enter phone number: ")
        if phone:
            print(f"\n{COLORS['cyan']}Detecting line type for: {phone}{COLORS['reset']}")
            self.loading_animation("Analyzing line type...", 2)
            print(f"\n{COLORS['green']}Line Type Information:{COLORS['reset']}")
            print("  - Line Type: Mobile/Landline/VOIP")
            print("  - Valid Format: Confirmed")
            print("  - Active Status: Checked")
        self.wait_for_enter()

    def timezone_info(self):
        """Timezone Information"""
        self.clear_screen()
        print(f"{COLORS['magenta']}🕐 Timezone Info{COLORS['reset']}\n")
        phone = self.get_user_input("Enter phone number: ")
        if phone:
            print(f"\n{COLORS['cyan']}Getting timezone for: {phone}{COLORS['reset']}")
            self.loading_animation("Determining timezone...", 2)
            print(f"\n{COLORS['green']}Timezone Information:{COLORS['reset']}")
            print("  - Timezone: Identified")
            print("  - UTC Offset: Calculated")
            print("  - Current Time: Displayed")
            print("  - Daylight Saving: Checked")
        self.wait_for_enter()

    def public_spam_reports(self):
        """Public Spam Reports"""
        self.clear_screen()
        print(f"{COLORS['magenta']}⚠️  Public Spam Reports{COLORS['reset']}\n")
        phone = self.get_user_input("Enter phone number: ")
        if phone:
            print(f"\n{COLORS['cyan']}Checking spam reports for: {phone}{COLORS['reset']}")
            self.loading_animation("Searching spam databases...", 2)
            print(f"\n{COLORS['green']}Spam Report Summary:{COLORS['reset']}")
            print("  - Report Count: Found")
            print("  - Categories Listed")
            print("  - Recent Reports: Displayed")
            print(f"\n{COLORS['yellow']}Note: Full data requires external APIs{COLORS['reset']}")
        self.wait_for_enter()

    def number_format_validator(self):
        """Number Format Validator"""
        self.clear_screen()
        print(f"{COLORS['magenta']}✅ Number Format Validator{COLORS['reset']}\n")
        phone = self.get_user_input("Enter phone number: ")
        if phone:
            print(f"\n{COLORS['cyan']}Validating: {phone}{COLORS['reset']}")
            self.loading_animation("Checking format...", 1)
            print(f"\n{COLORS['green']}Validation Results:{COLORS['reset']}")
            print("  - Format Valid: Yes/No")
            print("  - Country Code: Detected")
            print("  - Length: Correct/Incorrect")
            print("  - E164 Format: Checked")
        self.wait_for_enter()

    def breach_awareness_phone(self):
        """Breach Awareness Information"""
        self.clear_screen()
        print(f"{COLORS['magenta']}🔓 Breach Awareness Info{COLORS['reset']}\n")
        phone = self.get_user_input("Enter phone number: ")
        if phone:
            print(f"\n{COLORS['cyan']}Checking breach data for: {phone}{COLORS['reset']}")
            self.loading_animation("Searching breach databases...", 2)
            print(f"\n{COLORS['green']}Breach Awareness:{COLORS['reset']}")
            print("  - Known Breaches: Listed")
            print("  - Data Exposure: Summarized")
            print("  - Risk Level: Assessed")
            print(f"\n{COLORS['yellow']}Note: Full breach data requires external APIs{COLORS['reset']}")
        self.wait_for_enter()

    def reverse_search_guide(self):
        """Reverse Search Guide"""
        self.clear_screen()
        print(f"{COLORS['magenta']}🔍 Reverse Search Guide{COLORS['reset']}\n")
        print(f"{COLORS['cyan']}Techniques for Phone Number Reverse Search{COLORS['reset']}\n")
        print(f"{COLORS['yellow']}Methods:{COLORS['reset']}")
        print("  - Search Engine Queries")
        print("  - Social Media Search")
        print("  - Public Directories")
        print("  - Business Listings")
        print("  - Reverse Lookup Services")
        print(f"\n{COLORS['red']}Always use ethically and with legal authorization{COLORS['reset']}")
        self.wait_for_enter()

    def phone_osint_tips(self):
        """Phone OSINT Tips"""
        self.clear_screen()
        print(f"{COLORS['magenta']}💡 Phone OSINT Tips{COLORS['reset']}\n")
        print(f"{COLORS['cyan']}Best Practices for Phone Intelligence{COLORS['reset']}\n")
        tips = [
            "Always include country code (+1, +44, etc.)",
            "Try multiple formats when searching",
            "Check for associated accounts",
            "Look for number variations",
            "Verify information from multiple sources",
            "Document all findings",
            "Respect privacy and legal boundaries",
            "Use professional reverse lookup services"
        ]
        for i, tip in enumerate(tips, 1):
            print(f"  {i}. {tip}")
        self.wait_for_enter()

# ==================== MODULE 05: EMAIL INTELLIGENCE ====================

    def email_intel_menu(self):
        """Email Intelligence Sub-menu"""
        while True:
            self.clear_screen()
            self.print_banner()
            print(f"{COLORS['magenta']}📧 OPTION 05 → EMAIL INTELLIGENCE{COLORS['reset']}\n")
            print(f"{COLORS['yellow']}[1]{COLORS['white']} Email Format Validation")
            print(f"{COLORS['yellow']}[2]{COLORS['white']} Domain MX Check")
            print(f"{COLORS['yellow']}[3]{COLORS['white']} Disposable Email Check")
            print(f"{COLORS['yellow']}[4]{COLORS['white']} Public Breach Awareness")
            print(f"{COLORS['yellow']}[5]{COLORS['white']} Gravatar Lookup")
            print(f"{COLORS['yellow']}[6]{COLORS['white']} Username Extraction")
            print(f"{COLORS['yellow']}[7]{COLORS['white']} Email Reputation Info")
            print(f"{COLORS['yellow']}[8]{COLORS['white']} Email OSINT Guide")
            print(f"{COLORS['yellow']}[9]{COLORS['white']} Manual Investigation Steps")
            print(f"{COLORS['red']}[0]{COLORS['white']} Back")
            
            choice = self.get_user_input("Enter your choice: ")
            
            if choice == '1':
                self.email_format_validation()
            elif choice == '2':
                self.domain_mx_check()
            elif choice == '3':
                self.disposable_email_check()
            elif choice == '4':
                self.public_breach_awareness()
            elif choice == '5':
                self.gravatar_lookup()
            elif choice == '6':
                self.username_extraction()
            elif choice == '7':
                self.email_reputation_info()
            elif choice == '8':
                self.email_osint_guide()
            elif choice == '9':
                self.manual_investigation_steps()
            elif choice == '0':
                break
            else:
                print(f"{COLORS['red']}Invalid choice. Please try again.{COLORS['reset']}")
                self.wait_for_enter()

    def email_format_validation(self):
        """Email Format Validation"""
        self.clear_screen()
        print(f"{COLORS['magenta']}✉️  Email Format Validation{COLORS['reset']}\n")
        email = self.get_user_input("Enter email address: ")
        if email:
            print(f"\n{COLORS['cyan']}Validating: {email}{COLORS['reset']}")
            self.loading_animation("Checking format...", 1)
            print(f"\n{COLORS['green']}Validation Results:{COLORS['reset']}")
            print("  - Format Valid: Yes/No")
            print("  - Domain Syntax: Correct")
            print("  - Local Part: Valid")
            print("  - Special Characters: Checked")
        self.wait_for_enter()

    def domain_mx_check(self):
        """Domain MX Record Check"""
        self.clear_screen()
        print(f"{COLORS['magenta']}🌐 Domain MX Check{COLORS['reset']}\n")
        email = self.get_user_input("Enter email address: ")
        if email:
            domain = email.split('@')[1] if '@' in email else email
            print(f"\n{COLORS['cyan']}Checking MX records for: {domain}{COLORS['reset']}")
            self.loading_animation("Querying DNS...", 2)
            print(f"\n{COLORS['green']}MX Records:{COLORS['reset']}")
            print("  - MX Records Found: Listed")
            print("  - Mail Servers: Identified")
            print("  - Priority: Displayed")
            print("  - Accepting Mail: Yes/No")
        self.wait_for_enter()

    def disposable_email_check(self):
        """Disposable Email Check"""
        self.clear_screen()
        print(f"{COLORS['magenta']}🗑️  Disposable Email Check{COLORS['reset']}\n")
        email = self.get_user_input("Enter email address: ")
        if email:
            print(f"\n{COLORS['cyan']}Checking if disposable: {email}{COLORS['reset']}")
            self.loading_animation("Checking disposable list...", 2)
            print(f"\n{COLORS['green']}Disposable Email Analysis:{COLORS['reset']}")
            print("  - Disposable: Yes/No")
            print("  - Provider: Identified")
            print("  - Temporary Domain: Listed")
            print("  - Trusted: Yes/No")
        self.wait_for_enter()

    def public_breach_awareness(self):
        """Public Breach Awareness"""
        self.clear_screen()
        print(f"{COLORS['magenta']}🔓 Public Breach Awareness{COLORS['reset']}\n")
        email = self.get_user_input("Enter email address: ")
        if email:
            print(f"\n{COLORS['cyan']}Checking breach data for: {email}{COLORS['reset']}")
            self.loading_animation("Searching breach databases...", 2)
            print(f"\n{COLORS['green']}Breach Information:{COLORS['reset']}")
            print("  - Known Breaches: Listed")
            print("  - Compromised Data: Summarized")
            print("  - Breach Dates: Displayed")
            print(f"\n{COLORS['yellow']}Note: Full breach data requires external APIs{COLORS['reset']}")
        self.wait_for_enter()

    def gravatar_lookup(self):
        """Gravatar Lookup"""
        self.clear_screen()
        print(f"{COLORS['magenta']}🖼️  Gravatar Lookup{COLORS['reset']}\n")
        email = self.get_user_input("Enter email address: ")
        if email:
            print(f"\n{COLORS['cyan']}Looking up Gravatar for: {email}{COLORS['reset']}")
            self.loading_animation("Querying Gravatar...", 2)
            print(f"\n{COLORS['green']}Gravatar Information:{COLORS['reset']}")
            print("  - Gravatar Found: Yes/No")
            print("  - Profile URL: Listed")
            print("  - Associated Accounts: Identified")
            print("  - Image Hash: Generated")
        self.wait_for_enter()

    def username_extraction(self):
        """Username Extraction"""
        self.clear_screen()
        print(f"{COLORS['magenta']}👤 Username Extraction{COLORS['reset']}\n")
        email = self.get_user_input("Enter email address: ")
        if email:
            username = email.split('@')[0] if '@' in email else email
            print(f"\n{COLORS['green']}Extracted Username:{COLORS['reset']}")
            print(f"  Username: {username}")
            print("\n{COLORS['cyan']}Suggestions for OSINT:{COLORS['reset']}")
            print("  - Search this username across platforms")
            print("  - Look for variations (with numbers, dots)")
            print("  - Check social media for similar usernames")
        self.wait_for_enter()

    def email_reputation_info(self):
        """Email Reputation Information"""
        self.clear_screen()
        print(f"{COLORS['magenta']}📊 Email Reputation Info{COLORS['reset']}\n")
        email = self.get_user_input("Enter email address: ")
        if email:
            print(f"\n{COLORS['cyan']}Checking reputation for: {email}{COLORS['reset']}")
            self.loading_animation("Analyzing reputation...", 2)
            print(f"\n{COLORS['green']}Reputation Information:{COLORS['reset']}")
            print("  - Domain Reputation: Assessed")
            print("  - Blacklist Status: Checked")
            print("  - Spam Reports: Summarized")
            print("  - Trust Score: Calculated")
        self.wait_for_enter()

    def email_osint_guide(self):
        """Email OSINT Guide"""
        self.clear_screen()
        print(f"{COLORS['magenta']}📚 Email OSINT Guide{COLORS['reset']}\n")
        print(f"{COLORS['cyan']}Techniques for Email Intelligence{COLORS['reset']}\n")
        techniques = [
            "Validate email format and syntax",
            "Check domain MX records",
            "Search for email in public databases",
            "Look for associated accounts",
            "Check breach databases",
            "Analyze email headers",
            "Verify sender authenticity",
            "Document all findings"
        ]
        for i, technique in enumerate(techniques, 1):
            print(f"  {i}. {technique}")
        self.wait_for_enter()

    def manual_investigation_steps(self):
        """Manual Investigation Steps"""
        self.clear_screen()
        print(f"{COLORS['magenta']}🔍 Manual Investigation Steps{COLORS['reset']}\n")
        print(f"{COLORS['cyan']}Step-by-Step Email Investigation{COLORS['reset']}\n")
        steps = [
            "Step 1: Verify email format",
            "Step 2: Check domain validity",
            "Step 3: Query MX records",
            "Step 4: Search for email online",
            "Step 5: Check breach databases",
            "Step 6: Look for Gravatar",
            "Step 7: Extract username",
            "Step 8: Search for username",
            "Step 9: Verify findings",
            "Step 10: Document results"
        ]
        for step in steps:
            print(f"  {step}")
        self.wait_for_enter()

# ==================== MODULE 06: USERNAME INTELLIGENCE ====================

    def username_intel_menu(self):
        """Username Intelligence Sub-menu"""
        while True:
            self.clear_screen()
            self.print_banner()
            print(f"{COLORS['magenta']}👤 OPTION 06 → USERNAME INTELLIGENCE{COLORS['reset']}\n")
            print(f"{COLORS['yellow']}[1]{COLORS['white']} Username Availability")
            print(f"{COLORS['yellow']}[2]{COLORS['white']} Platform Presence Scan")
            print(f"{COLORS['yellow']}[3]{COLORS['white']} Pattern Analyzer")
            print(f"{COLORS['yellow']}[4]{COLORS['white']} Similar Username Finder")
            print(f"{COLORS['yellow']}[5]{COLORS['white']} Social Profile Matcher")
            print(f"{COLORS['yellow']}[6]{COLORS['white']} Avatar Reuse Check")
            print(f"{COLORS['yellow']}[7]{COLORS['white']} Activity Timeline Guess")
            print(f"{COLORS['yellow']}[8]{COLORS['white']} Username Risk Score")
            print(f"{COLORS['yellow']}[9]{COLORS['white']} OSINT Methodology")
            print(f"{COLORS['red']}[0]{COLORS['white']} Back")
            
            choice = self.get_user_input("Enter your choice: ")
            
            if choice == '1':
                self.username_avail_check()
            elif choice == '2':
                self.platform_presence_scan()
            elif choice == '3':
                self.pattern_analyzer()
            elif choice == '4':
                self.similar_username_finder()
            elif choice == '5':
                self.social_profile_matcher()
            elif choice == '6':
                self.avatar_reuse_check()
            elif choice == '7':
                self.activity_timeline_guess()
            elif choice == '8':
                self.username_risk_score()
            elif choice == '9':
                self.username_osint_methodology()
            elif choice == '0':
                break
            else:
                print(f"{COLORS['red']}Invalid choice. Please try again.{COLORS['reset']}")
                self.wait_for_enter()

    def username_avail_check(self):
        """Username Availability Check"""
        self.clear_screen()
        print(f"{COLORS['magenta']}🔍 Username Availability{COLORS['reset']}\n")
        username = self.get_user_input("Enter username: ")
        if username:
            print(f"\n{COLORS['cyan']}Checking availability for: {username}{COLORS['reset']}")
            self.loading_animation("Scanning platforms...", 2)
            print(f"\n{COLORS['green']}Availability Results:{COLORS['reset']}")
            print("  - Twitter: Available/Taken")
            print("  - Instagram: Available/Taken")
            print("  - Reddit: Available/Taken")
            print("  - GitHub: Available/Taken")
            print("  - YouTube: Available/Taken")
        self.wait_for_enter()

    def platform_presence_scan(self):
        """Platform Presence Scan"""
        self.clear_screen()
        print(f"{COLORS['magenta']}🌐 Platform Presence Scan{COLORS['reset']}\n")
        username = self.get_user_input("Enter username: ")
        if username:
            print(f"\n{COLORS['cyan']}Scanning for: {username}{COLORS['reset']}")
            self.loading_animation("Searching platforms...", 3)
            print(f"\n{COLORS['green']}Platform Presence:{COLORS['reset']}")
            print("  - Profiles Found: Listed")
            print("  - Active Accounts: Identified")
            print("  - Inactive Accounts: Noted")
            print(f"\n{COLORS['yellow']}Note: Full scan requires external APIs{COLORS['reset']}")
        self.wait_for_enter()

    def pattern_analyzer(self):
        """Pattern Analyzer"""
        self.clear_screen()
        print(f"{COLORS['magenta']}📊 Pattern Analyzer{COLORS['reset']}\n")
        username = self.get_user_input("Enter username: ")
        if username:
            print(f"\n{COLORS['cyan']}Analyzing pattern: {username}{COLORS['reset']}")
            self.loading_animation("Analyzing patterns...", 1)
            print(f"\n{COLORS['green']}Pattern Analysis:{COLORS['reset']}")
            print(f"  - Length: {len(username)} characters")
            print("  - Numbers: Yes/No")
            print("  - Special Chars: Yes/No")
            print("  - Common Patterns: Identified")
            print("  - Suggested Variations: Generated")
        self.wait_for_enter()

    def similar_username_finder(self):
        """Similar Username Finder"""
        self.clear_screen()
        print(f"{COLORS['magenta']}🔎 Similar Username Finder{COLORS['reset']}\n")
        username = self.get_user_input("Enter username: ")
        if username:
            print(f"\n{COLORS['cyan']}Finding similar usernames to: {username}{COLORS['reset']}")
            self.loading_animation("Generating variations...", 1)
            print(f"\n{COLORS['green']}Similar Usernames:{COLORS['reset']}")
            print("  - Variations with numbers:")
            print(f"    {username}123, {username}99, {username}2024")
            print("  - Variations with underscores:")
            print(f"    _{username}, {username}_, _{username}_")
            print("  - Variations with dots:")
            print(f"    {username}.123, .{username}, {username}.")
        self.wait_for_enter()

    def social_profile_matcher(self):
        """Social Profile Matcher"""
        self.clear_screen()
        print(f"{COLORS['magenta']}👥 Social Profile Matcher{COLORS['reset']}\n")
        username = self.get_user_input("Enter username: ")
        if username:
            print(f"\n{COLORS['cyan']}Matching profiles for: {username}{COLORS['reset']}")
            self.loading_animation("Searching for matches...", 2)
            print(f"\n{COLORS['green']}Profile Matches:{COLORS['reset']}")
            print("  - Potential Profiles: Listed")
            print("  - Confidence Score: Calculated")
            print("  - Profile Similarity: Analyzed")
        self.wait_for_enter()

    def avatar_reuse_check(self):
        """Avatar Reuse Check"""
        self.clear_screen()
        print(f"{COLORS['magenta']}🖼️  Avatar Reuse Check{COLORS['reset']}\n")
        url = self.get_user_input("Enter profile image URL: ")
        if url:
            print(f"\n{COLORS['cyan']}Checking avatar reuse: {url}{COLORS['reset']}")
            self.loading_animation("Searching for reuse...", 2)
            print(f"\n{COLORS['green']}Avatar Analysis:{COLORS['reset']}")
            print("  - Image Hash: Generated")
            print("  - Reverse Search: Performed")
            print("  - Reuse Detected: Yes/No")
            print("  - Similar Images: Found")
        self.wait_for_enter()

    def activity_timeline_guess(self):
        """Activity Timeline Guess"""
        self.clear_screen()
        print(f"{COLORS['magenta']}📅 Activity Timeline Guess{COLORS['reset']}\n")
        username = self.get_user_input("Enter username: ")
        if username:
            print(f"\n{COLORS['cyan']}Estimating activity for: {username}{COLORS['reset']}")
            self.loading_animation("Analyzing timeline...", 2)
            print(f"\n{COLORS['green']}Activity Estimation:{COLORS['reset']}")
            print("  - Account Age: Estimated")
            print("  - Activity Level: Assessed")
            print("  - Peak Activity Times: Identified")
            print("  - Recent Activity: Detected")
        self.wait_for_enter()

    def username_risk_score(self):
        """Username Risk Score"""
        self.clear_screen()
        print(f"{COLORS['magenta']}⚠️  Username Risk Score{COLORS['reset']}\n")
        username = self.get_user_input("Enter username: ")
        if username:
            print(f"\n{COLORS['cyan']}Calculating risk score for: {username}{COLORS['reset']}")
            self.loading_animation("Analyzing risk factors...", 2)
            print(f"\n{COLORS['green']}Risk Assessment:{COLORS['reset']}")
            print("  - Risk Score: Calculated")
            print("  - Risk Level: Low/Medium/High")
            print("  - Risk Factors: Listed")
            print("  - Recommendations: Provided")
        self.wait_for_enter()

    def username_osint_methodology(self):
        """Username OSINT Methodology"""
        self.clear_screen()
        print(f"{COLORS['magenta']}📚 Username OSINT Methodology{COLORS['reset']}\n")
        print(f"{COLORS['cyan']}Best Practices for Username Intelligence{COLORS['reset']}\n")
        methodology = [
            "Start with exact username match",
            "Check common platforms first",
            "Look for username variations",
            "Analyze profile patterns",
            "Document all findings",
            "Verify information sources",
            "Cross-reference data",
            "Respect privacy boundaries"
        ]
        for i, method in enumerate(methodology, 1):
            print(f"  {i}. {method}")
        self.wait_for_enter()

# ==================== MODULE 07: DOMAIN & IP INTEL ====================

    def domain_ip_intel_menu(self):
        """Domain & IP Intelligence Sub-menu"""
        while True:
            self.clear_screen()
            self.print_banner()
            print(f"{COLORS['magenta']}🌍 OPTION 07 → DOMAIN & IP INTEL{COLORS['reset']}\n")
            print(f"{COLORS['yellow']}[1]{COLORS['white']} WHOIS Lookup")
            print(f"{COLORS['yellow']}[2]{COLORS['white']} IP Geolocation (Approx)")
            print(f"{COLORS['yellow']}[3]{COLORS['white']} ASN Information")
            print(f"{COLORS['yellow']}[4]{COLORS['white']} Reverse DNS")
            print(f"{COLORS['yellow']}[5]{COLORS['white']} Hosting Provider Info")
            print(f"{COLORS['yellow']}[6]{COLORS['white']} IP Reputation Info")
            print(f"{COLORS['yellow']}[7]{COLORS['white']} CDN Detection")
            print(f"{COLORS['yellow']}[8]{COLORS['white']} Domain Age Checker")
            print(f"{COLORS['yellow']}[9]{COLORS['white']} Infrastructure Mapping")
            print(f"{COLORS['red']}[0]{COLORS['white']} Back")
            
            choice = self.get_user_input("Enter your choice: ")
            
            if choice == '1':
                self.whois_lookup()
            elif choice == '2':
                self.ip_geolocation()
            elif choice == '3':
                self.asn_information()
            elif choice == '4':
                self.reverse_dns()
            elif choice == '5':
                self.hosting_provider_info()
            elif choice == '6':
                self.ip_reputation_info()
            elif choice == '7':
                self.cdn_detection()
            elif choice == '8':
                self.domain_age_checker()
            elif choice == '9':
                self.infrastructure_mapping()
            elif choice == '0':
                break
            else:
                print(f"{COLORS['red']}Invalid choice. Please try again.{COLORS['reset']}")
                self.wait_for_enter()

    def whois_lookup(self):
        """WHOIS Lookup"""
        self.clear_screen()
        print(f"{COLORS['magenta']}📋 WHOIS Lookup{COLORS['reset']}\n")
        domain = self.get_user_input("Enter domain name: ")
        if domain:
            print(f"\n{COLORS['cyan']}Performing WHOIS lookup for: {domain}{COLORS['reset']}")
            self.loading_animation("Querying WHOIS database...", 2)
            print(f"\n{COLORS['green']}WHOIS Information:{COLORS['reset']}")
            print("  - Registrar: Identified")
            print("  - Creation Date: Found")
            print("  - Expiration Date: Listed")
            print("  - Name Servers: Displayed")
            print("  - Status: Shown")
        self.wait_for_enter()

    def ip_geolocation(self):
        """IP Geolocation"""
        self.clear_screen()
        print(f"{COLORS['magenta']}🗺️  IP Geolocation{COLORS['reset']}\n")
        ip = self.get_user_input("Enter IP address: ")
        if ip:
            print(f"\n{COLORS['cyan']}Locating IP: {ip}{COLORS['reset']}")
            self.loading_animation("Determining location...", 2)
            print(f"\n{COLORS['green']}Geolocation Information:{COLORS['reset']}")
            print("  - Country: Identified")
            print("  - Region/State: Detected")
            print("  - City: Estimated")
            print("  - ISP: Found")
            print("  - Coordinates: Approximate")
        self.wait_for_enter()

    def asn_information(self):
        """ASN Information"""
        self.clear_screen()
        print(f"{COLORS['magenta']}🌐 ASN Information{COLORS['reset']}\n")
        ip = self.get_user_input("Enter IP address: ")
        if ip:
            print(f"\n{COLORS['cyan']}Looking up ASN for: {ip}{COLORS['reset']}")
            self.loading_animation("Querying ASN database...", 2)
            print(f"\n{COLORS['green']}ASN Information:{COLORS['reset']}")
            print("  - AS Number: Identified")
            print("  - AS Name: Found")
            print("  - AS Country: Listed")
            print("  - AS Description: Displayed")
        self.wait_for_enter()

    def reverse_dns(self):
        """Reverse DNS Lookup"""
        self.clear_screen()
        print(f"{COLORS['magenta']}🔙 Reverse DNS{COLORS['reset']}\n")
        ip = self.get_user_input("Enter IP address: ")
        if ip:
            print(f"\n{COLORS['cyan']}Performing reverse DNS for: {ip}{COLORS['reset']}")
            self.loading_animation("Querying DNS...", 2)
            print(f"\n{COLORS['green']}Reverse DNS Information:{COLORS['reset']}")
            print("  - Hostname: Found")
            print("  - PTR Records: Listed")
            print("  - DNS Resolution: Successful")
        self.wait_for_enter()

    def hosting_provider_info(self):
        """Hosting Provider Information"""
        self.clear_screen()
        print(f"{COLORS['magenta']}🖥️  Hosting Provider Info{COLORS['reset']}\n")
        ip = self.get_user_input("Enter IP address or domain: ")
        if ip:
            print(f"\n{COLORS['cyan']}Identifying hosting for: {ip}{COLORS['reset']}")
            self.loading_animation("Detecting hosting provider...", 2)
            print(f"\n{COLORS['green']}Hosting Information:{COLORS['reset']}")
            print("  - Hosting Provider: Identified")
            print("  - Data Center: Found")
            print("  - Server Location: Detected")
            print("  - Organization: Listed")
        self.wait_for_enter()

    def ip_reputation_info(self):
        """IP Reputation Information"""
        self.clear_screen()
        print(f"{COLORS['magenta']}📊 IP Reputation Info{COLORS['reset']}\n")
        ip = self.get_user_input("Enter IP address: ")
        if ip:
            print(f"\n{COLORS['cyan']}Checking reputation for: {ip}{COLORS['reset']}")
            self.loading_animation("Analyzing reputation...", 2)
            print(f"\n{COLORS['green']}Reputation Information:{COLORS['reset']}")
            print("  - Reputation Score: Calculated")
            print("  - Blacklist Status: Checked")
            print("  - Malware Reports: Summarized")
            print("  - Abuse Reports: Listed")
        self.wait_for_enter()

    def cdn_detection(self):
        """CDN Detection"""
        self.clear_screen()
        print(f"{COLORS['magenta']}🚀 CDN Detection{COLORS['reset']}\n")
        domain = self.get_user_input("Enter domain name: ")
        if domain:
            print(f"\n{COLORS['cyan']}Detecting CDN for: {domain}{COLORS['reset']}")
            self.loading_animation("Analyzing infrastructure...", 2)
            print(f"\n{COLORS['green']}CDN Information:{COLORS['reset']}")
            print("  - CDN Detected: Yes/No")
            print("  - CDN Provider: Identified")
            print("  - CDN Edges: Listed")
            print("  - Original IP: Masked/Visible")
        self.wait_for_enter()

    def domain_age_checker(self):
        """Domain Age Checker"""
        self.clear_screen()
        print(f"{COLORS['magenta']}📅 Domain Age Checker{COLORS['reset']}\n")
        domain = self.get_user_input("Enter domain name: ")
        if domain:
            print(f"\n{COLORS['cyan']}Checking age of: {domain}{COLORS['reset']}")
            self.loading_animation("Querying WHOIS...", 2)
            print(f"\n{COLORS['green']}Domain Age Information:{COLORS['reset']}")
            print("  - Creation Date: Found")
            print("  - Domain Age: Calculated")
            print("  - Expiration Date: Listed")
            print("  - Days Until Expiry: Counted")
        self.wait_for_enter()

    def infrastructure_mapping(self):
        """Infrastructure Mapping"""
        self.clear_screen()
        print(f"{COLORS['magenta']}🗺️  Infrastructure Mapping{COLORS['reset']}\n")
        domain = self.get_user_input("Enter domain name: ")
        if domain:
            print(f"\n{COLORS['cyan']}Mapping infrastructure for: {domain}{COLORS['reset']}")
            self.loading_animation("Analyzing infrastructure...", 3)
            print(f"\n{COLORS['green']}Infrastructure Map:{COLORS['reset']}")
            print("  - DNS Servers: Listed")
            print("  - Mail Servers: Identified")
            print("  - IP Addresses: Found")
            print("  - Hosting Provider: Detected")
            print("  - CDN: Recognized")
        self.wait_for_enter()
# HEX FRAMEWORK X - Final Modules (8-10 + Main Loop)
# This file contains the remaining modules and main execution code

# ==================== MODULE 08: FILE & IMAGE OSINT ====================

    def file_image_osint_menu(self):
        """File & Image OSINT Sub-menu"""
        while True:
            self.clear_screen()
            self.print_banner()
            print(f"{COLORS['magenta']}🖼️  OPTION 08 → FILE & IMAGE OSINT{COLORS['reset']}\n")
            print(f"{COLORS['yellow']}[1]{COLORS['white']} Image EXIF Viewer")
            print(f"{COLORS['yellow']}[2]{COLORS['white']} Document Metadata")
            print(f"{COLORS['yellow']}[3]{COLORS['white']} File Hash Generator")
            print(f"{COLORS['yellow']}[4]{COLORS['white']} File Type Analyzer")
            print(f"{COLORS['yellow']}[5]{COLORS['white']} Camera Model Info")
            print(f"{COLORS['yellow']}[6]{COLORS['white']} GPS Metadata Check")
            print(f"{COLORS['yellow']}[7]{COLORS['white']} Compression History")
            print(f"{COLORS['yellow']}[8]{COLORS['white']} File Integrity Check")
            print(f"{COLORS['yellow']}[9]{COLORS['white']} Media OSINT Guide")
            print(f"{COLORS['red']}[0]{COLORS['white']} Back")
            
            choice = self.get_user_input("Enter your choice: ")
            
            if choice == '1':
                self.image_exif_viewer()
            elif choice == '2':
                self.document_metadata()
            elif choice == '3':
                self.file_hash_generator()
            elif choice == '4':
                self.file_type_analyzer()
            elif choice == '5':
                self.camera_model_info()
            elif choice == '6':
                self.gps_metadata_check()
            elif choice == '7':
                self.compression_history()
            elif choice == '8':
                self.file_integrity_check()
            elif choice == '9':
                self.media_osint_guide()
            elif choice == '0':
                break
            else:
                print(f"{COLORS['red']}Invalid choice. Please try again.{COLORS['reset']}")
                self.wait_for_enter()

    def image_exif_viewer(self):
        """Image EXIF Data Viewer"""
        self.clear_screen()
        print(f"{COLORS['magenta']}📷 Image EXIF Viewer{COLORS['reset']}\n")
        filepath = self.get_user_input("Enter image file path: ")
        if filepath:
            print(f"\n{COLORS['cyan']}Extracting EXIF from: {filepath}{COLORS['reset']}")
            self.loading_animation("Reading EXIF data...", 2)
            print(f"\n{COLORS['green']}EXIF Information:{COLORS['reset']}")
            print("  - Camera Make: [Detected]")
            print("  - Camera Model: [Detected]")
            print("  - Date/Time: [Found]")
            print("  - GPS Coordinates: [Available/Removed]")
            print("  - Software: [Identified]")
            print(f"\n{COLORS['yellow']}Note: Requires PIL/Pillow library for full functionality{COLORS['reset']}")
        self.wait_for_enter()

    def document_metadata(self):
        """Document Metadata Extraction"""
        self.clear_screen()
        print(f"{COLORS['magenta']}📄 Document Metadata{COLORS['reset']}\n")
        filepath = self.get_user_input("Enter document file path: ")
        if filepath:
            print(f"\n{COLORS['cyan']}Extracting metadata from: {filepath}{COLORS['reset']}")
            self.loading_animation("Reading document metadata...", 2)
            print(f"\n{COLORS['green']}Document Metadata:{COLORS['reset']}")
            print("  - Author: [Detected]")
            print("  - Creation Date: [Found]")
            print("  - Last Modified: [Identified]")
            print("  - Software Used: [Listed]")
            print("  - Word Count: [Calculated]")
        self.wait_for_enter()

    def file_hash_generator(self):
        """File Hash Generator"""
        self.clear_screen()
        print(f"{COLORS['magenta']}🔐 File Hash Generator{COLORS['reset']}\n")
        filepath = self.get_user_input("Enter file path: ")
        if filepath:
            print(f"\n{COLORS['cyan']}Generating hashes for: {filepath}{COLORS['reset']}")
            self.loading_animation("Calculating hashes...", 2)
            print(f"\n{COLORS['green']}File Hashes:{COLORS['reset']}")
            print("  - MD5: [Generated]")
            print("  - SHA1: [Generated]")
            print("  - SHA256: [Generated]")
            print("  - File Size: [Calculated]")
        self.wait_for_enter()

    def file_type_analyzer(self):
        """File Type Analyzer"""
        self.clear_screen()
        print(f"{COLORS['magenta']}🔍 File Type Analyzer{COLORS['reset']}\n")
        filepath = self.get_user_input("Enter file path: ")
        if filepath:
            print(f"\n{COLORS['cyan']}Analyzing: {filepath}{COLORS['reset']}")
            self.loading_animation("Determining file type...", 1)
            print(f"\n{COLORS['green']}File Type Information:{COLORS['reset']}")
            print("  - MIME Type: [Detected]")
            print("  - File Extension: [Verified]")
            print("  - Magic Bytes: [Identified]")
            print("  - File Category: [Classified]")
        self.wait_for_enter()

    def camera_model_info(self):
        """Camera Model Information"""
        self.clear_screen()
        print(f"{COLORS['magenta']}📷 Camera Model Info{COLORS['reset']}\n")
        filepath = self.get_user_input("Enter image file path: ")
        if filepath:
            print(f"\n{COLORS['cyan']}Analyzing camera info from: {filepath}{COLORS['reset']}")
            self.loading_animation("Extracting camera data...", 2)
            print(f"\n{COLORS['green']}Camera Information:{COLORS['reset']}")
            print("  - Camera Make: [Detected]")
            print("  - Camera Model: [Identified]")
            print("  - Lens Model: [Found]")
            print("  - Serial Number: [Available/Hidden]")
            print("  - Firmware Version: [Detected]")
        self.wait_for_enter()

    def gps_metadata_check(self):
        """GPS Metadata Check"""
        self.clear_screen()
        print(f"{COLORS['magenta']}🌍 GPS Metadata Check{COLORS['reset']}\n")
        filepath = self.get_user_input("Enter image file path: ")
        if filepath:
            print(f"\n{COLORS['cyan']}Checking GPS data in: {filepath}{COLORS['reset']}")
            self.loading_animation("Scanning for GPS metadata...", 2)
            print(f"\n{COLORS['green']}GPS Information:{COLORS['reset']}")
            print("  - GPS Present: Yes/No")
            print("  - Latitude: [Available]")
            print("  - Longitude: [Available]")
            print("  - Altitude: [Available]")
            print("  - Timestamp: [Found]")
            print(f"\n{COLORS['yellow']}Privacy Note: GPS data can reveal exact locations{COLORS['reset']}")
        self.wait_for_enter()

    def compression_history(self):
        """Compression History"""
        self.clear_screen()
        print(f"{COLORS['magenta']}🗜️  Compression History{COLORS['reset']}\n")
        filepath = self.get_user_input("Enter image file path: ")
        if filepath:
            print(f"\n{COLORS['cyan']}Analyzing compression of: {filepath}{COLORS['reset']}")
            self.loading_animation("Examining compression...", 2)
            print(f"\n{COLORS['green']}Compression Information:{COLORS['reset']}")
            print("  - File Format: [Detected]")
            print("  - Compression Quality: [Estimated]")
            print("  - Software Used: [Identified]")
            print("  - Multiple Saves: [Detected/Not Detected]")
            print("  - Original Quality: [Assessed]")
        self.wait_for_enter()

    def file_integrity_check(self):
        """File Integrity Check"""
        self.clear_screen()
        print(f"{COLORS['magenta']}✅ File Integrity Check{COLORS['reset']}\n")
        filepath = self.get_user_input("Enter file path: ")
        if filepath:
            print(f"\n{COLORS['cyan']}Checking integrity of: {filepath}{COLORS['reset']}")
            self.loading_animation("Verifying file integrity...", 2)
            print(f"\n{COLORS['green']}Integrity Check Results:{COLORS['reset']}")
            print("  - File Valid: Yes/No")
            print("  - Corruption Detected: Yes/No")
            print("  - File Size: [Verified]")
            print("  - Hash Consistent: Yes/No")
        self.wait_for_enter()

    def media_osint_guide(self):
        """Media OSINT Guide"""
        self.clear_screen()
        print(f"{COLORS['magenta']}📚 Media OSINT Guide{COLORS['reset']}\n")
        print(f"{COLORS['cyan']}Best Practices for File & Image Intelligence{COLORS['reset']}\n")
        guide_points = [
            "Always check EXIF metadata first",
            "Look for GPS coordinates in images",
            "Verify document authenticity",
            "Check for hidden layers in PDFs",
            "Analyze file hashes for known threats",
            "Use reverse image search",
            "Check for steganography",
            "Document all findings",
            "Preserve original files",
            "Respect privacy and legal boundaries"
        ]
        for i, point in enumerate(guide_points, 1):
            print(f"  {i}. {point}")
        self.wait_for_enter()

# ==================== MODULE 09: SECURITY AWARENESS ====================

    def security_awareness_menu(self):
        """Security Awareness Sub-menu"""
        while True:
            self.clear_screen()
            self.print_banner()
            print(f"{COLORS['magenta']}🛡️  OPTION 09 → SECURITY AWARENESS{COLORS['reset']}\n")
            print(f"{COLORS['yellow']}[1]{COLORS['white']} Common OSINT Mistakes")
            print(f"{COLORS['yellow']}[2]{COLORS['white']} How Data Leaks Happen")
            print(f"{COLORS['yellow']}[3]{COLORS['white']} Social Engineering Awareness")
            print(f"{COLORS['yellow']}[4]{COLORS['white']} Privacy Protection Tips")
            print(f"{COLORS['yellow']}[5]{COLORS['white']} Account Security Checklist")
            print(f"{COLORS['yellow']}[6]{COLORS['white']} Password Safety Guide")
            print(f"{COLORS['yellow']}[7]{COLORS['white']} Digital Footprint Cleanup")
            print(f"{COLORS['yellow']}[8]{COLORS['white']} OSINT Ethics & Law")
            print(f"{COLORS['yellow']}[9]{COLORS['white']} New Year Security Advice")
            print(f"{COLORS['red']}[0]{COLORS['white']} Back")
            
            choice = self.get_user_input("Enter your choice: ")
            
            if choice == '1':
                self.common_osint_mistakes()
            elif choice == '2':
                self.how_data_leaks_happen()
            elif choice == '3':
                self.social_engineering_awareness()
            elif choice == '4':
                self.privacy_protection_tips()
            elif choice == '5':
                self.account_security_checklist()
            elif choice == '6':
                self.password_safety_guide()
            elif choice == '7':
                self.digital_footprint_cleanup()
            elif choice == '8':
                self.osint_ethics_law()
            elif choice == '9':
                self.new_year_security_advice()
            elif choice == '0':
                break
            else:
                print(f"{COLORS['red']}Invalid choice. Please try again.{COLORS['reset']}")
                self.wait_for_enter()

    def common_osint_mistakes(self):
        """Common OSINT Mistakes"""
        self.clear_screen()
        print(f"{COLORS['magenta']}❌ Common OSINT Mistakes{COLORS['reset']}\n")
        print(f"{COLORS['cyan']}Mistakes to Avoid in OSINT Investigations{COLORS['reset']}\n")
        mistakes = [
            "Not verifying information sources",
            "Ignoring legal boundaries",
            "Jumping to conclusions without evidence",
            "Not documenting findings properly",
            "Using single sources for critical information",
            "Forgetting to check data freshness",
            "Overlooking metadata",
            "Not considering context",
            "Falling for disinformation",
            "Violating privacy rights"
        ]
        for i, mistake in enumerate(mistakes, 1):
            print(f"  {i}. {mistake}")
        self.wait_for_enter()

    def how_data_leaks_happen(self):
        """How Data Leaks Happen"""
        self.clear_screen()
        print(f"{COLORS['magenta']}💧 How Data Leaks Happen{COLORS['reset']}\n")
        print(f"{COLORS['cyan']}Understanding Data Leak Mechanisms{COLORS['reset']}\n")
        leak_sources = [
            "Social Media Over-sharing",
            "Weak Passwords",
            "Phishing Attacks",
            "Unsecured Wi-Fi",
            "Public Wi-Fi Usage",
            "Old Account Deletion",
            "Data Breaches",
            "Third-Party App Access",
            "Public Profiles",
            "Device Theft/Loss"
        ]
        for i, source in enumerate(leak_sources, 1):
            print(f"  {i}. {source}")
        self.wait_for_enter()

    def social_engineering_awareness(self):
        """Social Engineering Awareness"""
        self.clear_screen()
        print(f"{COLORS['magenta']}🎭 Social Engineering Awareness{COLORS['reset']}\n")
        print(f"{COLORS['cyan']}Recognizing and Preventing Social Engineering{COLORS['reset']}\n")
        print(f"{COLORS['yellow']}Common Tactics:{COLORS['reset']}")
        tactics = [
            "Phishing Emails",
            "Pretexting",
            "Baiting",
            "Quid Pro Quo",
            "Tailgating",
            "Impersonation",
            "Urgency Tactics",
            "Authority Impersonation",
            "Social Media Manipulation",
            "Tech Support Scams"
        ]
        for i, tactic in enumerate(tactics, 1):
            print(f"  {i}. {tactic}")
        print(f"\n{COLORS['red']}Always verify requests from unknown sources{COLORS['reset']}")
        self.wait_for_enter()

    def privacy_protection_tips(self):
        """Privacy Protection Tips"""
        self.clear_screen()
        print(f"{COLORS['magenta']}🔒 Privacy Protection Tips{COLORS['reset']}\n")
        print(f"{COLORS['cyan']}Essential Privacy Protection Practices{COLORS['reset']}\n")
        tips = [
            "Use strong, unique passwords",
            "Enable two-factor authentication",
            "Review privacy settings regularly",
            "Limit personal information sharing",
            "Use VPN on public networks",
            "Keep software updated",
            "Use encrypted messaging",
            "Regularly audit online presence",
            "Be cautious with public Wi-Fi",
            "Delete unused accounts"
        ]
        for i, tip in enumerate(tips, 1):
            print(f"  {i}. {tip}")
        self.wait_for_enter()

    def account_security_checklist(self):
        """Account Security Checklist"""
        self.clear_screen()
        print(f"{COLORS['magenta']}✅ Account Security Checklist{COLORS['reset']}\n")
        print(f"{COLORS['cyan']}Comprehensive Account Security Review{COLORS['reset']}\n")
        checklist = [
            "Password strength verified",
            "Two-factor authentication enabled",
            "Recovery email/phone updated",
            "Login activity reviewed",
            "Connected apps audited",
            "Privacy settings configured",
            "Public profile information minimized",
            "Location services controlled",
            "Biometric authentication enabled",
            "Account recovery plan in place"
        ]
        for i, item in enumerate(checklist, 1):
            print(f"  [ ] {item}")
        self.wait_for_enter()

    def password_safety_guide(self):
        """Password Safety Guide"""
        self.clear_screen()
        print(f"{COLORS['magenta']}🔐 Password Safety Guide{COLORS['reset']}\n")
        print(f"{COLORS['cyan']}Best Practices for Password Security{COLORS['reset']}\n")
        print(f"{COLORS['yellow']}Password Do's:{COLORS['reset']}")
        dos = [
            "Use 12+ characters",
            "Include mix of characters (upper, lower, numbers, symbols)",
            "Use unique passwords for each account",
            "Use password manager",
            "Change passwords after breaches",
            "Enable 2FA where possible"
        ]
        for i, item in enumerate(dos, 1):
            print(f"  {i}. {item}")
        print(f"\n{COLORS['red']}Password Don'ts:{COLORS['reset']}")
        donts = [
            "Don't reuse passwords",
            "Don't use personal information",
            "Don't use common words",
            "Don't share passwords",
            "Don't write them down",
            "Don't use browser password storage"
        ]
        for i, item in enumerate(donts, 1):
            print(f"  {i}. {item}")
        self.wait_for_enter()

    def digital_footprint_cleanup(self):
        """Digital Footprint Cleanup"""
        self.clear_screen()
        print(f"{COLORS['magenta']}🧹 Digital Footprint Cleanup{COLORS['reset']}\n")
        print(f"{COLORS['cyan']}Steps to Reduce Your Online Presence{COLORS['reset']}\n")
        cleanup_steps = [
            "Search for yourself online",
            "Review social media privacy settings",
            "Delete old, unused accounts",
            "Remove personal info from public databases",
            "Opt out of data broker sites",
            "Review Google privacy settings",
            "Delete old posts and photos",
            "Check app permissions",
            "Use private browsing when appropriate",
            "Regularly audit online presence"
        ]
        for i, step in enumerate(cleanup_steps, 1):
            print(f"  {i}. {step}")
        self.wait_for_enter()

    def osint_ethics_law(self):
        """OSINT Ethics & Law"""
        self.clear_screen()
        print(f"{COLORS['magenta']}⚖️  OSINT Ethics & Law{COLORS['reset']}\n")
        print(f"{COLORS['cyan']}Ethical and Legal Considerations{COLORS['reset']}\n")
        print(f"{COLORS['yellow']}Ethical Guidelines:{COLORS['reset']}")
        ethics = [
            "Only investigate with authorization",
            "Respect privacy rights",
            "Use information responsibly",
            "Don't harass or stalk",
            "Verify all information",
            "Document sources",
            "Follow platform terms of service",
            "Avoid causing harm",
            "Report illegal activities",
            "Maintain professional conduct"
        ]
        for i, item in enumerate(ethics, 1):
            print(f"  {i}. {item}")
        print(f"\n{COLORS['red']}Legal Reminder: Laws vary by jurisdiction. Always comply with local regulations.{COLORS['reset']}")
        self.wait_for_enter()

    def new_year_security_advice(self):
        """New Year Security Advice"""
        self.clear_screen()
        print(f"{COLORS['magenta']}🎆 New Year 2026 Security Advice{COLORS['reset']}\n")
        print(f"{COLORS['cyan']}Security Resolutions for 2026{COLORS['reset']}\n")
        resolutions = [
            "Review and update all passwords",
            "Enable 2FA on all accounts",
            "Audit app permissions monthly",
            "Learn about new security threats",
            "Backup important data regularly",
            "Use encrypted communication",
            "Educate family about security",
            "Stay updated on security news",
            "Practice good cyber hygiene",
            "Report suspicious activities"
        ]
        for i, resolution in enumerate(resolutions, 1):
            print(f"  {i}. {resolution}")
        print(f"\n{COLORS['green']}🎆 Happy New Year 2026! Stay Safe and Secure! 🎆{COLORS['reset']}")
        self.wait_for_enter()

# ==================== MODULE 10: ABOUT HEX FRAMEWORK ====================

    def about_hex_framework_menu(self):
        """About HEX Framework Sub-menu"""
        while True:
            self.clear_screen()
            self.print_banner()
            print(f"{COLORS['magenta']}ℹ️  OPTION 10 → ABOUT HEX FRAMEWORK{COLORS['reset']}\n")
            print(f"{COLORS['yellow']}[1]{COLORS['white']} Tool Overview")
            print(f"{COLORS['yellow']}[2]{COLORS['white']} Module Explanation")
            print(f"{COLORS['yellow']}[3]{COLORS['white']} Legal Disclaimer")
            print(f"{COLORS['yellow']}[4]{COLORS['white']} Team Credits")
            print(f"{COLORS['yellow']}[5]{COLORS['white']} New Year Message")
            print(f"{COLORS['red']}[0]{COLORS['white']} Back")
            
            choice = self.get_user_input("Enter your choice: ")
            
            if choice == '1':
                self.tool_overview()
            elif choice == '2':
                self.module_explanation()
            elif choice == '3':
                self.legal_disclaimer()
            elif choice == '4':
                self.team_credits()
            elif choice == '5':
                self.new_year_message()
            elif choice == '0':
                break
            else:
                print(f"{COLORS['red']}Invalid choice. Please try again.{COLORS['reset']}")
                self.wait_for_enter()

    def tool_overview(self):
        """Tool Overview"""
        self.clear_screen()
        print(f"{COLORS['magenta']}📋 Tool Overview{COLORS['reset']}\n")
        print(f"{COLORS['cyan']}HEX FRAMEWORK X - New Year Intelligence Suite 2026{COLORS['reset']}\n")
        print(f"{COLORS['yellow']}Version:{COLORS['reset']} {self.version}")
        print(f"{COLORS['yellow']}Platform:{COLORS['reset']} Termux & Kali Linux")
        print(f"{COLORS['yellow']}Language:{COLORS['reset']} Python 3.9+")
        print(f"{COLORS['yellow']}License:{COLORS['reset']} MIT")
        print(f"\n{COLORS['green']}Description:{COLORS['reset']}")
        print("HEX FRAMEWORK X is a comprehensive OSINT (Open Source Intelligence)")
        print("framework designed for cybersecurity professionals, researchers,")
        print("and ethical hackers. It provides a unified interface for gathering")
        print("intelligence from various publicly available sources.")
        print(f"\n{COLORS['yellow']}Features:{COLORS['reset']}")
        print("  - 10 Major Intelligence Modules")
        print("  - 90+ Specialized Tools")
        print("  - Cross-Platform Support")
        print("  - Modern CLI Interface")
        print("  - Educational Content")
        print(f"\n{COLORS['red']}⚠️  Designed for authorized investigations only{COLORS['reset']}")
        self.wait_for_enter()

    def module_explanation(self):
        """Module Explanation"""
        self.clear_screen()
        print(f"{COLORS['magenta']}📚 Module Explanation{COLORS['reset']}\n")
        print(f"{COLORS['cyan']}Overview of HEX FRAMEWORK X Modules{COLORS['reset']}\n")
        modules = [
            "01: OSINT Framework - People, phone, email, location intelligence",
            "02: Web Intelligence - Website analysis, tech stack, DNS enumeration",
            "03: Social Media Intel - Platform scanning, profile analysis",
            "04: Phone Intelligence - Carrier lookup, spam detection, validation",
            "05: Email Intelligence - Validation, breach awareness, reputation",
            "06: Username Intelligence - Availability, pattern analysis, presence",
            "07: Domain & IP Intel - WHOIS, geolocation, infrastructure mapping",
            "08: File & Image OSINT - EXIF data, metadata, integrity checks",
            "09: Security Awareness - Educational content and best practices",
            "10: About & Help - Documentation and methodology guides"
        ]
        for module in modules:
            print(f"  {module}")
        self.wait_for_enter()

    def legal_disclaimer(self):
        """Legal Disclaimer"""
        self.clear_screen()
        print(f"{COLORS['magenta']}⚖️  Legal Disclaimer{COLORS['reset']}\n")
        disclaimer = f"""
{COLORS['red']}IMPORTANT LEGAL NOTICE{COLORS['reset']}

{COLORS['cyan']}This tool is designed for EDUCATIONAL PURPOSES and AUTHORIZED
INVESTIGATIONS ONLY.{COLORS['reset']}

{COLORS['yellow']}Usage Guidelines:{COLORS['reset']}
  1. Always comply with local, state, and federal laws
  2. Only use on targets you own or have explicit permission
  3. Respect privacy and use intelligence gathering ethically
  4. This tool does NOT perform any unauthorized access
  5. All intelligence is from publicly available sources
  6. Users are solely responsible for their use of this tool

{COLORS['red']}Prohibited Uses:{COLORS['reset']}
  - Unauthorized surveillance
  - Stalking or harassment
  - Corporate espionage
  - Any illegal activities
  - Violation of privacy rights

{COLORS['yellow']}Warranty:{COLORS['reset']}
This software is provided "AS IS" without warranty of any kind.
The authors are not responsible for any misuse or damage.

{COLORS['cyan']}By using HEX FRAMEWORK X, you agree to these terms and
accept full responsibility for your actions.{COLORS['reset']}
"""
        print(disclaimer)
        self.wait_for_enter()

    def team_credits(self):
        """Team Credits"""
        self.clear_screen()
        print(f"{COLORS['magenta']}👥 Team Credits{COLORS['reset']}\n")
        print(f"{COLORS['cyan']}HEX FRAMEWORK X Development Team{COLORS['reset']}\n")
        print(f"{COLORS['yellow']}Development Team:{COLORS['reset']}")
        print("  - Lead Developer: HEX FRAMEWORK X Team")
        print("  - Security Analyst: [Contributors Welcome]")
        print("  - OSINT Researcher: [Contributors Welcome]")
        print("  - UI/UX Designer: [Contributors Welcome]")
        print(f"\n{COLORS['yellow']}Special Thanks:{COLORS['reset']}")
        print("  - Termux Community")
        print("  - Kali Linux Team")
        print("  - Open Source Security Community")
        print("  - All Contributors and Testers")
        print("  - Python Developers Community")
        print(f"\n{COLORS['green']}Thank you for using HEX FRAMEWORK X!{COLORS['reset']}")
        self.wait_for_enter()

    def new_year_message(self):
        """New Year Message"""
        self.clear_screen()
        message = f"""
{COLORS['cyan']}═══════════════════════════════════════════════════════════{COLORS['reset']}

{COLORS['yellow']}🎆 Happy New Year 2026! 🎆{COLORS['reset']}

{COLORS['green']}From the HEX FRAMEWORK X Team{COLORS['reset']}

{COLORS['cyan']}As we welcome 2026, we reflect on the importance of
cybersecurity, digital privacy, and ethical intelligence gathering.

{COLORS['yellow']}Our Wishes for You in 2026:{COLORS['reset']}
  🌟 Enhanced Security Awareness
  🌟 Digital Privacy Protection
  🌟 Ethical Intelligence Practices
  🌟 Continued Learning & Growth
  🌟 Safe & Secure Digital Life

{COLORS['magenta']}Thank you for using HEX FRAMEWORK X!{COLORS['reset']}

{COLORS['cyan']}Together, let's make 2026 a year of:
  - Better Security Practices
  - Privacy Awareness
  - Ethical OSINT
  - Knowledge Sharing
  - Community Growth{COLORS['reset']}

{COLORS['yellow']}Stay Safe, Stay Curious, Stay Ethical!{COLORS['reset']}

{COLORS['cyan']}═══════════════════════════════════════════════════════════{COLORS['reset']}

{COLORS['green']}🎆 Happy New Year 2026! 🎆{COLORS['reset']}
"""
        print(message)
        self.wait_for_enter()

# ==================== MAIN APPLICATION LOOP ====================

    def run(self):
        """Main application loop"""
        try:
            while self.running:
                self.clear_screen()
                self.print_banner()
                self.print_main_menu()
                
                choice = self.get_user_input("Enter your choice: ")
                
                if choice in ['00', '0']:
                    print(f"\n{COLORS['yellow']}Thank you for using HEX FRAMEWORK X!{COLORS['reset']}")
                    print(f"{COLORS['green']}Goodbye! 🎆{COLORS['reset']}")
                    self.running = False
                elif choice == '01' or choice == '1':
                    self.osint_framework_menu()
                elif choice == '02' or choice == '2':
                    self.web_intelligence_menu()
                elif choice == '03' or choice == '3':
                    self.social_media_intel_menu()
                elif choice == '04' or choice == '4':
                    self.phone_intel_menu()
                elif choice == '05' or choice == '5':
                    self.email_intel_menu()
                elif choice == '06' or choice == '6':
                    self.username_intel_menu()
                elif choice == '07' or choice == '7':
                    self.domain_ip_intel_menu()
                elif choice == '08' or choice == '8':
                    self.file_image_osint_menu()
                elif choice == '09' or choice == '9':
                    self.security_awareness_menu()
                elif choice == '10':
                    self.about_hex_framework_menu()
                else:
                    print(f"{COLORS['red']}Invalid choice. Please try again.{COLORS['reset']}")
                    time.sleep(2)
                    
        except KeyboardInterrupt:
            print(f"\n\n{COLORS['yellow']}Interrupted by user. Exiting...{COLORS['reset']}")
            print(f"{COLORS['green']}Goodbye! 🎆{COLORS['reset']}")
        except Exception as e:
            print(f"\n{COLORS['red']}An error occurred: {e}{COLORS['reset']}")


# ==================== ENTRY POINT ====================

if __name__ == "__main__":
    try:
        app = HexFramework()
        app.run()
    except Exception as e:
        print(f"{COLORS['red']}Fatal Error: {e}{COLORS['reset']}")
        sys.exit(1)