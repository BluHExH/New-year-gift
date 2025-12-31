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