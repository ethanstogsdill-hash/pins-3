"""
Utility functions for email analysis and formatting
"""

import re
from datetime import datetime, timedelta


def count_words(text):
    """Count words in text"""
    return len(text.split())


def count_characters(text):
    """Count characters in text"""
    return len(text)


def calculate_readability_score(text):
    """
    Calculate Flesch Reading Ease score
    Higher score = easier to read (target 60-70 for professional emails)
    """
    sentences = text.count('.') + text.count('!') + text.count('?')
    if sentences == 0:
        sentences = 1

    words = count_words(text)
    if words == 0:
        return 0

    syllables = count_syllables(text)

    # Flesch Reading Ease formula
    score = 206.835 - 1.015 * (words / sentences) - 84.6 * (syllables / words)
    return round(score, 1)


def count_syllables(text):
    """Estimate syllable count (simple algorithm)"""
    text = text.lower()
    text = re.sub(r'[^a-z\s]', '', text)
    words = text.split()

    syllable_count = 0
    for word in words:
        word = word.strip()
        if len(word) <= 3:
            syllable_count += 1
            continue

        # Count vowel groups
        word = re.sub(r'[^aeiouy]', ' ', word)
        word = re.sub(r'\s+', ' ', word)
        vowel_groups = len(word.split())

        # Adjust for silent e
        if word.endswith('e'):
            vowel_groups -= 1

        syllable_count += max(1, vowel_groups)

    return syllable_count


def get_readability_assessment(score):
    """Get human-readable assessment of readability score"""
    if score >= 90:
        return "Very Easy (5th grade level)"
    elif score >= 80:
        return "Easy (6th grade level)"
    elif score >= 70:
        return "Fairly Easy (7th grade level)"
    elif score >= 60:
        return "Standard (8th-9th grade level) ✓ IDEAL"
    elif score >= 50:
        return "Fairly Difficult (10th-12th grade level)"
    elif score >= 30:
        return "Difficult (College level)"
    else:
        return "Very Difficult (College graduate level)"


def get_email_metrics(subject, body):
    """Get comprehensive metrics for an email"""
    word_count = count_words(body)
    char_count = count_characters(body)
    subject_length = len(subject)
    readability = calculate_readability_score(body)

    metrics = {
        "word_count": word_count,
        "character_count": char_count,
        "subject_length": subject_length,
        "readability_score": readability,
        "readability_assessment": get_readability_assessment(readability),
        "word_count_status": "✓ Ideal" if word_count <= 150 else "⚠ Too long",
        "subject_status": "✓ Good" if subject_length <= 60 else "⚠ Too long"
    }

    return metrics


def format_metrics_display(metrics):
    """Format metrics for display"""
    return f"""
📊 Email Metrics:
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
Word Count:      {metrics['word_count']:>4} {metrics['word_count_status']}
Characters:      {metrics['character_count']:>4}
Subject Length:  {metrics['subject_length']:>4} {metrics['subject_status']}
Readability:     {metrics['readability_score']:>4} ({metrics['readability_assessment']})
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
"""


def calculate_followup_date(scenario, days_from_now=None):
    """Calculate suggested follow-up date"""
    from config import FOLLOWUP_TIMING

    if days_from_now is None:
        days_from_now = FOLLOWUP_TIMING.get(scenario, 5)

    followup_date = datetime.now() + timedelta(days=days_from_now)
    return followup_date.strftime("%Y-%m-%d")


def format_email_display(email_data, metrics):
    """Format complete email with metrics for display"""
    output = f"""
{'='*70}
📧 EMAIL VARIATION #{email_data.get('variation_number', 1)}
{'='*70}

SUBJECT: {email_data['subject']}

{email_data['body']}

{'─'*70}
{format_metrics_display(metrics)}
"""
    return output


def sanitize_filename(name):
    """Sanitize a string for use as filename"""
    # Remove invalid characters
    name = re.sub(r'[<>:"/\\|?*]', '', name)
    # Replace spaces with underscores
    name = name.replace(' ', '_')
    # Limit length
    return name[:50]


def validate_email_address(email):
    """Basic email validation"""
    pattern = r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$'
    return re.match(pattern, email) is not None
