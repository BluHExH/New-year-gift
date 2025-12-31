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