#!/usr/bin/env python3
"""
Investment Banking Networking Email Generator
Main CLI application for generating personalized networking emails
"""

import sys
import os
import csv
from datetime import datetime

from email_generator import EmailGenerator, create_personalization_data
from tracking import ContactTracker
from config import (
    SENIORITY_LEVELS, RELATIONSHIP_TYPES, EMAIL_SCENARIOS,
    MAX_IDEAL_LENGTH
)
from utils import (
    format_email_display, format_metrics_display,
    sanitize_filename, validate_email_address
)


class IBEmailGeneratorCLI:
    """Command-line interface for IB Email Generator"""

    def __init__(self):
        self.generator = EmailGenerator()
        self.tracker = ContactTracker()
        self.current_emails = []

    def clear_screen(self):
        """Clear terminal screen"""
        os.system('clear' if os.name != 'nt' else 'cls')

    def print_header(self):
        """Print application header"""
        print("\n" + "="*70)
        print("💼 INVESTMENT BANKING NETWORKING EMAIL GENERATOR")
        print("="*70 + "\n")

    def print_menu(self):
        """Print main menu"""
        print("\n" + "─"*70)
        print("MAIN MENU")
        print("─"*70)
        print("1. Generate Single Email")
        print("2. Batch Generate from CSV")
        print("3. View Contact Tracking")
        print("4. View Pending Follow-ups")
        print("5. Search Contacts")
        print("6. Export Tracking Data")
        print("7. View Statistics")
        print("0. Exit")
        print("─"*70)

    def get_choice(self, prompt, options, allow_empty=False):
        """Get user choice from list of options"""
        while True:
            choice = input(f"\n{prompt}: ").strip()
            if allow_empty and not choice:
                return ""
            if choice in options or (allow_empty and not choice):
                return choice
            print(f"❌ Invalid choice. Please select from: {', '.join(options)}")

    def get_input(self, prompt, required=True):
        """Get user input with optional requirement"""
        while True:
            value = input(f"\n{prompt}: ").strip()
            if value or not required:
                return value
            print("❌ This field is required. Please enter a value.")

    def select_from_list(self, prompt, options):
        """Display numbered list and get selection"""
        print(f"\n{prompt}")
        for i, option in enumerate(options, 1):
            print(f"  {i}. {option}")

        while True:
            try:
                choice = int(input("\nEnter number: ").strip())
                if 1 <= choice <= len(options):
                    return options[choice - 1]
                print(f"❌ Please enter a number between 1 and {len(options)}")
            except ValueError:
                print("❌ Please enter a valid number")

    def generate_single_email(self):
        """Interactive flow for generating a single email"""
        self.clear_screen()
        self.print_header()
        print("📝 GENERATE SINGLE EMAIL")
        print("="*70)

        # Select scenario
        scenario = self.select_from_list(
            "Select email scenario:",
            EMAIL_SCENARIOS
        )

        # Select relationship type
        relationship_type = self.select_from_list(
            "Select relationship type:",
            RELATIONSHIP_TYPES
        )

        # Collect personalization data
        print("\n" + "─"*70)
        print("PERSONALIZATION DETAILS")
        print("─"*70)

        data = {}
        data['name'] = self.get_input("Target's first name", required=True)
        data['bank'] = self.get_input("Bank/Firm", required=True)
        data['group'] = self.get_input("Group (e.g., TMT M&A, Healthcare)", required=True)

        data['seniority'] = self.select_from_list(
            "Select seniority level:",
            SENIORITY_LEVELS
        )

        data['your_name'] = self.get_input("Your name", required=True)
        data['your_background'] = self.get_input(
            "Your background (e.g., 'rising junior at Penn studying Finance')",
            required=True
        )

        # Optional fields
        print("\n" + "─"*70)
        print("OPTIONAL PERSONALIZATION (press Enter to skip)")
        print("─"*70)

        data['deal_mention'] = self.get_input(
            "Specific deal/transaction to mention",
            required=False
        )

        data['specific_interest'] = self.get_input(
            "Specific area of interest",
            required=False
        ) or "the industry"

        # Scenario-specific fields
        if relationship_type == 'referral':
            data['referrer_name'] = self.get_input("Referrer's name", required=True)
            data['he_she'] = self.select_from_list(
                "Referrer's pronouns:",
                ["they", "he", "she"]
            )

        if relationship_type == 'alumni' or scenario == 'alumni_connection':
            data['school'] = self.get_input("School name", required=True)
            data['school_cheer'] = self.get_input(
                "School cheer (e.g., 'Go Tigers')",
                required=False
            ) or f"Go {data.get('school', 'Team')}"
            data['class_year'] = self.get_input("Your class year", required=False)

        if relationship_type == 'warm':
            data['connection_context'] = self.get_input(
                "How do you know each other?",
                required=False
            ) or "connected previously"

        if scenario == 'coffee_chat_followup':
            data['meeting_time'] = self.get_input(
                "When did you meet? (e.g., 'yesterday', 'last Tuesday')",
                required=False
            ) or "recently"
            data['key_takeaway'] = self.get_input(
                "Key takeaway from conversation",
                required=False
            )
            data['specific_topic'] = self.get_input(
                "Specific topic discussed",
                required=False
            )

        if scenario == 'post_interview_thanks':
            data['interview_time'] = self.get_input(
                "When was the interview?",
                required=False
            ) or "yesterday"
            data['position'] = self.get_input("Position/Role", required=False) or "the position"
            data['discussion_topic'] = self.get_input(
                "Main discussion topic",
                required=False
            )

        # Get email address for tracking
        email = self.get_input("Target's email (for tracking)", required=False)
        if email:
            data['email'] = email

        # Number of variations
        print("\n" + "─"*70)
        num_variations = int(self.get_input("Number of variations to generate (1-5)", required=True) or "3")
        num_variations = max(1, min(5, num_variations))

        # Generate emails
        print("\n⏳ Generating emails...\n")
        emails = self.generator.generate_with_metrics(
            scenario=scenario,
            relationship_type=relationship_type,
            personalization_data=data,
            num_variations=num_variations
        )

        self.current_emails = emails

        # Display emails
        for email in emails:
            print(format_email_display(email, email['metrics']))

        # Offer to save
        save = self.get_choice("Save emails? (y/n)", ["y", "n", "Y", "N"])
        if save.lower() == 'y':
            self.save_emails(emails, data)

        # Offer to add to tracking
        track = self.get_choice("Add to contact tracking? (y/n)", ["y", "n", "Y", "N"])
        if track.lower() == 'y':
            self.add_to_tracking(data, scenario)

        input("\n✓ Press Enter to return to main menu...")

    def batch_generate_from_csv(self):
        """Batch generate emails from CSV file"""
        self.clear_screen()
        self.print_header()
        print("📊 BATCH GENERATE FROM CSV")
        print("="*70)

        csv_file = self.get_input("Path to CSV file", required=True)

        if not os.path.exists(csv_file):
            print(f"\n❌ File not found: {csv_file}")
            input("\nPress Enter to return to main menu...")
            return

        # Read CSV
        try:
            with open(csv_file, 'r', newline='') as f:
                reader = csv.DictReader(f)
                contacts = list(reader)
        except Exception as e:
            print(f"\n❌ Error reading CSV: {e}")
            input("\nPress Enter to return to main menu...")
            return

        if not contacts:
            print("\n❌ No contacts found in CSV")
            input("\nPress Enter to return to main menu...")
            return

        print(f"\n✓ Found {len(contacts)} contacts")

        # Get common parameters
        scenario = self.select_from_list("Select email scenario:", EMAIL_SCENARIOS)
        relationship_type = self.select_from_list("Select relationship type:", RELATIONSHIP_TYPES)

        your_name = self.get_input("Your name", required=True)
        your_background = self.get_input("Your background", required=True)

        # Create output directory
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        output_dir = f"batch_emails_{timestamp}"
        os.makedirs(output_dir, exist_ok=True)

        print(f"\n⏳ Generating emails for {len(contacts)} contacts...")
        print(f"📁 Output directory: {output_dir}\n")

        # Generate emails for each contact
        generated_count = 0
        for i, contact in enumerate(contacts, 1):
            try:
                # Prepare personalization data
                data = {
                    'name': contact.get('name', 'there'),
                    'bank': contact.get('bank', ''),
                    'group': contact.get('group', ''),
                    'seniority': contact.get('seniority', 'Associate'),
                    'your_name': your_name,
                    'your_background': your_background,
                    'deal_mention': contact.get('deal_mention', ''),
                    'specific_interest': contact.get('specific_interest', ''),
                    'email': contact.get('email', '')
                }

                # Add optional fields from CSV
                for field in ['referrer_name', 'school', 'connection_context']:
                    if field in contact:
                        data[field] = contact[field]

                # Generate email (1 variation for batch)
                emails = self.generator.generate_with_metrics(
                    scenario=scenario,
                    relationship_type=relationship_type,
                    personalization_data=data,
                    num_variations=1
                )

                # Save to file
                filename = f"{sanitize_filename(contact.get('name', f'contact_{i}'))}_{contact.get('bank', 'unknown')}.txt"
                filepath = os.path.join(output_dir, filename)

                with open(filepath, 'w') as f:
                    f.write(f"To: {data['email']}\n")
                    f.write(f"Subject: {emails[0]['subject']}\n")
                    f.write(f"\n{'─'*70}\n\n")
                    f.write(emails[0]['body'])
                    f.write(f"\n\n{'─'*70}\n")
                    f.write(format_metrics_display(emails[0]['metrics']))

                # Add to tracking
                self.tracker.add_contact({
                    'name': data['name'],
                    'bank': data['bank'],
                    'group': data['group'],
                    'seniority': data['seniority'],
                    'email': data['email'],
                    'scenario': scenario,
                    'notes': 'Batch generated'
                })

                generated_count += 1
                print(f"✓ [{i}/{len(contacts)}] Generated email for {data['name']} at {data['bank']}")

            except Exception as e:
                print(f"✗ [{i}/{len(contacts)}] Error generating for {contact.get('name', 'Unknown')}: {e}")

        print(f"\n{'='*70}")
        print(f"✓ Successfully generated {generated_count}/{len(contacts)} emails")
        print(f"📁 Emails saved to: {output_dir}")
        print(f"📊 Contacts added to tracking system")

        input("\nPress Enter to return to main menu...")

    def save_emails(self, emails, contact_data):
        """Save generated emails to file"""
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        filename = f"email_{sanitize_filename(contact_data.get('name', 'contact'))}_{timestamp}.txt"

        with open(filename, 'w') as f:
            f.write(f"Generated: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n")
            f.write(f"To: {contact_data.get('name', '')} at {contact_data.get('bank', '')}\n")
            f.write(f"{'='*70}\n\n")

            for email in emails:
                f.write(format_email_display(email, email['metrics']))
                f.write("\n")

        print(f"\n✓ Emails saved to: {filename}")

    def add_to_tracking(self, data, scenario):
        """Add contact to tracking system"""
        tracking_data = {
            'name': data.get('name', ''),
            'bank': data.get('bank', ''),
            'group': data.get('group', ''),
            'seniority': data.get('seniority', ''),
            'email': data.get('email', ''),
            'scenario': scenario,
            'notes': data.get('notes', '')
        }

        self.tracker.add_contact(tracking_data)
        print(f"\n✓ Contact added to tracking system")

    def view_contact_tracking(self):
        """View all tracked contacts"""
        self.clear_screen()
        self.print_header()
        print("📋 CONTACT TRACKING")
        print("="*70)

        contacts = self.tracker.get_all_contacts()

        if not contacts:
            print("\nNo contacts tracked yet.")
        else:
            for i, contact in enumerate(contacts, 1):
                print(f"\n[{i}] {self.tracker.format_contact_display(contact)}")
                print("─"*70)

        input("\nPress Enter to return to main menu...")

    def view_pending_followups(self):
        """View contacts needing follow-up"""
        self.clear_screen()
        self.print_header()
        print("⏰ PENDING FOLLOW-UPS")
        print("="*70)

        pending = self.tracker.get_pending_followups()

        if not pending:
            print("\n✓ No pending follow-ups! Great job staying on top of things.")
        else:
            print(f"\nYou have {len(pending)} contact(s) needing follow-up:\n")
            for i, contact in enumerate(pending, 1):
                print(f"[{i}] {contact['name']} at {contact['bank']}")
                print(f"    Group: {contact['group']}")
                print(f"    Contacted: {contact['date_contacted']}")
                print(f"    Follow-up: {contact['follow_up_date']} ⚠️")
                print("─"*70)

        input("\nPress Enter to return to main menu...")

    def search_contacts(self):
        """Search contacts by criteria"""
        self.clear_screen()
        self.print_header()
        print("🔍 SEARCH CONTACTS")
        print("="*70)

        search_by = self.select_from_list(
            "Search by:",
            ["Bank", "Group", "Seniority", "Name"]
        )

        search_term = self.get_input(f"Enter {search_by.lower()}", required=True)

        results = self.tracker.search_contacts(**{search_by.lower(): search_term})

        if not results:
            print(f"\n❌ No contacts found matching '{search_term}'")
        else:
            print(f"\n✓ Found {len(results)} contact(s):\n")
            for i, contact in enumerate(results, 1):
                print(f"[{i}] {self.tracker.format_contact_display(contact)}")
                print("─"*70)

        input("\nPress Enter to return to main menu...")

    def export_tracking_data(self):
        """Export tracking data to CSV"""
        self.clear_screen()
        self.print_header()
        print("💾 EXPORT TRACKING DATA")
        print("="*70)

        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        output_file = f"contact_export_{timestamp}.csv"

        count = self.tracker.export_contacts(output_file)

        print(f"\n✓ Exported {count} contacts to: {output_file}")

        input("\nPress Enter to return to main menu...")

    def view_statistics(self):
        """View tracking statistics"""
        self.clear_screen()
        self.print_header()
        print("📊 TRACKING STATISTICS")
        print("="*70)

        stats = self.tracker.get_contact_stats()
        print(self.tracker.format_stats_display(stats))

        input("\nPress Enter to return to main menu...")

    def run(self):
        """Main application loop"""
        while True:
            self.clear_screen()
            self.print_header()
            self.print_menu()

            choice = input("\nSelect option: ").strip()

            if choice == "1":
                self.generate_single_email()
            elif choice == "2":
                self.batch_generate_from_csv()
            elif choice == "3":
                self.view_contact_tracking()
            elif choice == "4":
                self.view_pending_followups()
            elif choice == "5":
                self.search_contacts()
            elif choice == "6":
                self.export_tracking_data()
            elif choice == "7":
                self.view_statistics()
            elif choice == "0":
                print("\n👋 Thank you for using IB Email Generator!")
                print("Good luck with your networking! 🚀\n")
                sys.exit(0)
            else:
                print("\n❌ Invalid option. Please try again.")
                input("\nPress Enter to continue...")


def main():
    """Entry point"""
    try:
        cli = IBEmailGeneratorCLI()
        cli.run()
    except KeyboardInterrupt:
        print("\n\n👋 Exiting... Good luck with your networking! 🚀\n")
        sys.exit(0)
    except Exception as e:
        print(f"\n❌ An error occurred: {e}")
        import traceback
        traceback.print_exc()
        sys.exit(1)


if __name__ == "__main__":
    main()
