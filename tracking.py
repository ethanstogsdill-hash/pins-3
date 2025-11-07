"""
Contact tracking and follow-up management system
"""

import csv
import os
from datetime import datetime
from config import TRACKING_HEADERS, FOLLOWUP_TIMING
from utils import calculate_followup_date


class ContactTracker:
    """Manage contact tracking and follow-up reminders"""

    def __init__(self, tracking_file="contact_tracking.csv"):
        self.tracking_file = tracking_file
        self._ensure_tracking_file_exists()

    def _ensure_tracking_file_exists(self):
        """Create tracking file if it doesn't exist"""
        if not os.path.exists(self.tracking_file):
            with open(self.tracking_file, 'w', newline='') as f:
                writer = csv.DictWriter(f, fieldnames=TRACKING_HEADERS)
                writer.writeheader()

    def add_contact(self, contact_data):
        """
        Add a new contact to tracking

        Args:
            contact_data: Dictionary with contact information
        """
        # Ensure all required fields are present
        record = {header: contact_data.get(header, '') for header in TRACKING_HEADERS}

        # Set date_contacted if not provided
        if not record['date_contacted']:
            record['date_contacted'] = datetime.now().strftime("%Y-%m-%d")

        # Calculate follow-up date if not provided
        if not record['follow_up_date'] and record['scenario']:
            record['follow_up_date'] = calculate_followup_date(record['scenario'])

        # Write to file
        with open(self.tracking_file, 'a', newline='') as f:
            writer = csv.DictWriter(f, fieldnames=TRACKING_HEADERS)
            writer.writerow(record)

        return record

    def get_all_contacts(self):
        """Retrieve all contacts from tracking file"""
        contacts = []
        try:
            with open(self.tracking_file, 'r', newline='') as f:
                reader = csv.DictReader(f)
                contacts = list(reader)
        except FileNotFoundError:
            pass
        return contacts

    def get_pending_followups(self):
        """Get contacts that need follow-up"""
        today = datetime.now().date()
        pending = []

        contacts = self.get_all_contacts()
        for contact in contacts:
            # Skip if already responded
            if contact.get('response_received', '').lower() in ['yes', 'true', '1']:
                continue

            # Check if follow-up is due
            follow_up_date_str = contact.get('follow_up_date', '')
            if follow_up_date_str:
                try:
                    follow_up_date = datetime.strptime(follow_up_date_str, "%Y-%m-%d").date()
                    if follow_up_date <= today:
                        pending.append(contact)
                except ValueError:
                    continue

        return pending

    def update_contact_status(self, name, bank, response_received=True, notes=''):
        """Update contact status (e.g., after receiving response)"""
        contacts = self.get_all_contacts()
        updated = False

        for contact in contacts:
            if contact['name'] == name and contact['bank'] == bank:
                contact['response_received'] = 'Yes' if response_received else 'No'
                if notes:
                    existing_notes = contact.get('notes', '')
                    contact['notes'] = f"{existing_notes}; {notes}" if existing_notes else notes
                updated = True

        if updated:
            self._write_all_contacts(contacts)

        return updated

    def _write_all_contacts(self, contacts):
        """Write all contacts back to file"""
        with open(self.tracking_file, 'w', newline='') as f:
            writer = csv.DictWriter(f, fieldnames=TRACKING_HEADERS)
            writer.writeheader()
            writer.writerows(contacts)

    def get_contact_stats(self):
        """Get statistics about contacts"""
        contacts = self.get_all_contacts()

        stats = {
            'total_contacts': len(contacts),
            'responses_received': 0,
            'pending_responses': 0,
            'pending_followups': 0,
            'by_bank': {},
            'by_scenario': {}
        }

        for contact in contacts:
            # Response tracking
            if contact.get('response_received', '').lower() in ['yes', 'true', '1']:
                stats['responses_received'] += 1
            else:
                stats['pending_responses'] += 1

            # Bank tracking
            bank = contact.get('bank', 'Unknown')
            stats['by_bank'][bank] = stats['by_bank'].get(bank, 0) + 1

            # Scenario tracking
            scenario = contact.get('scenario', 'Unknown')
            stats['by_scenario'][scenario] = stats['by_scenario'].get(scenario, 0) + 1

        stats['pending_followups'] = len(self.get_pending_followups())

        return stats

    def search_contacts(self, **criteria):
        """
        Search contacts by various criteria

        Args:
            **criteria: Keyword arguments for search (e.g., bank="Goldman Sachs", group="TMT")
        """
        contacts = self.get_all_contacts()
        results = []

        for contact in contacts:
            match = True
            for key, value in criteria.items():
                if key in contact:
                    if value.lower() not in contact[key].lower():
                        match = False
                        break
            if match:
                results.append(contact)

        return results

    def export_contacts(self, output_file, contacts=None):
        """Export contacts to a new CSV file"""
        if contacts is None:
            contacts = self.get_all_contacts()

        with open(output_file, 'w', newline='') as f:
            writer = csv.DictWriter(f, fieldnames=TRACKING_HEADERS)
            writer.writeheader()
            writer.writerows(contacts)

        return len(contacts)

    def format_contact_display(self, contact):
        """Format a contact record for display"""
        return f"""
Name:          {contact.get('name', 'N/A')}
Bank:          {contact.get('bank', 'N/A')}
Group:         {contact.get('group', 'N/A')}
Seniority:     {contact.get('seniority', 'N/A')}
Contacted:     {contact.get('date_contacted', 'N/A')}
Follow-up:     {contact.get('follow_up_date', 'N/A')}
Response:      {contact.get('response_received', 'Pending')}
Scenario:      {contact.get('scenario', 'N/A')}
Notes:         {contact.get('notes', 'None')}
"""

    def format_stats_display(self, stats):
        """Format statistics for display"""
        output = f"""
📊 CONTACT TRACKING STATISTICS
{'='*70}

Total Contacts:      {stats['total_contacts']}
Responses Received:  {stats['responses_received']}
Pending Responses:   {stats['pending_responses']}
Pending Follow-ups:  {stats['pending_followups']}

Response Rate:       {(stats['responses_received'] / max(stats['total_contacts'], 1) * 100):.1f}%

"""

        if stats['by_bank']:
            output += "\nContacts by Bank:\n"
            for bank, count in sorted(stats['by_bank'].items(), key=lambda x: x[1], reverse=True):
                output += f"  {bank:.<40} {count}\n"

        if stats['by_scenario']:
            output += "\nContacts by Scenario:\n"
            for scenario, count in sorted(stats['by_scenario'].items(), key=lambda x: x[1], reverse=True):
                output += f"  {scenario:.<40} {count}\n"

        return output


# Example usage
if __name__ == "__main__":
    tracker = ContactTracker()

    # Test adding a contact
    test_contact = {
        'name': 'John Smith',
        'bank': 'Goldman Sachs',
        'group': 'TMT M&A',
        'seniority': 'Vice President',
        'email': 'john.smith@gs.com',
        'scenario': 'initial_outreach',
        'notes': 'Princeton alum, interested in tech M&A'
    }

    tracker.add_contact(test_contact)
    print("Contact added successfully!")

    # Display stats
    stats = tracker.get_contact_stats()
    print(tracker.format_stats_display(stats))
