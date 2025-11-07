"""
Core email generation engine with personalization logic
"""

import random
from email_templates import TEMPLATES, DEFAULT_PLACEHOLDERS
from config import TONE_FORMALITY
from utils import get_email_metrics


class EmailGenerator:
    """Generate personalized IB networking emails"""

    def __init__(self):
        self.templates = TEMPLATES

    def generate_email(self, scenario, relationship_type, personalization_data, num_variations=3):
        """
        Generate email variations based on scenario and relationship type

        Args:
            scenario: Type of email (initial_outreach, coffee_chat_followup, etc.)
            relationship_type: Type of relationship (cold, warm, referral, alumni)
            personalization_data: Dictionary with personalization fields
            num_variations: Number of variations to generate

        Returns:
            List of email dictionaries with subject and body
        """
        # Get template
        template_category = self.templates.get(scenario, {})

        # For some scenarios, use 'all' as the relationship type
        if relationship_type not in template_category:
            relationship_type = "all"

        template = template_category.get(relationship_type, {})

        if not template:
            raise ValueError(f"No template found for scenario '{scenario}' and relationship '{relationship_type}'")

        # Merge personalization data with defaults
        data = DEFAULT_PLACEHOLDERS.copy()
        data.update(personalization_data)

        # Adjust tone based on seniority
        seniority = data.get('seniority', 'Associate')
        data['tone'] = TONE_FORMALITY.get(seniority, 'professional')

        # Process optional fields
        data = self._process_optional_fields(data)

        # Generate variations
        emails = []
        subject_lines = template.get('subject_lines', [])
        body_template = template.get('body', '')

        # Shuffle subject lines for variety
        subject_lines_shuffled = subject_lines.copy()
        random.shuffle(subject_lines_shuffled)

        # Generate variations
        for i in range(min(num_variations, len(subject_lines_shuffled))):
            subject = self._fill_template(subject_lines_shuffled[i], data)
            body = self._fill_template(body_template, data)

            # Clean up the body
            body = self._clean_body(body)

            emails.append({
                'variation_number': i + 1,
                'subject': subject,
                'body': body,
                'scenario': scenario,
                'relationship_type': relationship_type
            })

        return emails

    def _fill_template(self, template, data):
        """Fill template with personalization data"""
        result = template
        for key, value in data.items():
            placeholder = "{" + key + "}"
            if placeholder in result:
                result = result.replace(placeholder, str(value))
        return result

    def _process_optional_fields(self, data):
        """Process optional fields to improve email flow"""
        # Deal mention
        if data.get('deal_mention') and not data['deal_mention'].startswith(','):
            data['deal_mention'] = f", particularly your work on {data['deal_mention']}"
        elif not data.get('deal_mention'):
            data['deal_mention'] = ''

        # Personalization additions
        if data.get('personalization') and not data['personalization'].endswith('.'):
            data['personalization'] += '.'

        # Scheduling preference
        if data.get('scheduling_preference') and not data['scheduling_preference'].endswith('.'):
            data['scheduling_preference'] += '.'

        # Specific insight
        if data.get('specific_insight') and not data['specific_insight'].endswith('.'):
            data['specific_insight'] += '.'

        # Action item
        if data.get('action_item') and not data['action_item'].endswith('.'):
            data['action_item'] += '.'

        return data

    def _clean_body(self, body):
        """Clean up email body formatting"""
        # Split into paragraphs first (preserve intentional breaks)
        paragraphs = body.split('\n\n')

        cleaned_paragraphs = []
        for para in paragraphs:
            # Clean up each paragraph
            para = para.strip()
            if para:
                # Remove extra whitespace within the paragraph
                para = ' '.join(para.split())
                cleaned_paragraphs.append(para)

        # Rejoin with double line breaks
        body = '\n\n'.join(cleaned_paragraphs)

        return body

    def generate_with_metrics(self, scenario, relationship_type, personalization_data, num_variations=3):
        """Generate emails and include metrics for each"""
        emails = self.generate_email(scenario, relationship_type, personalization_data, num_variations)

        # Add metrics to each email
        for email in emails:
            metrics = get_email_metrics(email['subject'], email['body'])
            email['metrics'] = metrics

        return emails


def create_personalization_data(**kwargs):
    """Helper function to create personalization data dictionary"""
    return kwargs


# Example usage and testing
if __name__ == "__main__":
    # Test the generator
    generator = EmailGenerator()

    test_data = create_personalization_data(
        name="John Smith",
        bank="Goldman Sachs",
        group="TMT M&A",
        seniority="Vice President",
        your_name="Jane Doe",
        your_background="rising junior at Princeton studying Economics",
        deal_mention="the recent Salesforce acquisition advisory",
        specific_interest="enterprise software M&A",
        school="Princeton",
        school_cheer="Go Tigers"
    )

    emails = generator.generate_with_metrics(
        scenario="initial_outreach",
        relationship_type="alumni",
        personalization_data=test_data,
        num_variations=2
    )

    for email in emails:
        print(f"\n{'='*70}")
        print(f"Subject: {email['subject']}")
        print(f"\n{email['body']}")
        print(f"\nMetrics: {email['metrics']}")
