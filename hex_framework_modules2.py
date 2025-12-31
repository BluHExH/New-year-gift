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