"""
Configuration and constants for IB Email Generator
"""

# Email best practices
MAX_IDEAL_LENGTH = 150  # words
MAX_SUBJECT_LENGTH = 60  # characters

# Seniority levels
SENIORITY_LEVELS = [
    "Analyst",
    "Associate",
    "Vice President",
    "Director",
    "Managing Director"
]

# Relationship types
RELATIONSHIP_TYPES = [
    "cold",
    "warm",
    "referral",
    "alumni"
]

# Email scenarios
EMAIL_SCENARIOS = [
    "initial_outreach",
    "coffee_chat_followup",
    "post_interview_thanks",
    "referral_introduction",
    "alumni_connection"
]

# Follow-up timing recommendations (in days)
FOLLOWUP_TIMING = {
    "initial_outreach": 5,
    "coffee_chat_followup": 2,
    "post_interview_thanks": 7,
    "referral_introduction": 4,
    "alumni_connection": 5
}

# Tone adjustments by seniority
TONE_FORMALITY = {
    "Analyst": "friendly",
    "Associate": "friendly-professional",
    "Vice President": "professional",
    "Director": "professional-formal",
    "Managing Director": "formal"
}

# CSV headers for tracking
TRACKING_HEADERS = [
    "name",
    "bank",
    "group",
    "seniority",
    "email",
    "date_contacted",
    "scenario",
    "follow_up_date",
    "response_received",
    "notes"
]
