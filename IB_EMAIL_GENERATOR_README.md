# Investment Banking Networking Email Generator 💼

A powerful Python CLI tool for generating personalized, high-quality networking emails for investment banking recruiting. Built to help you scale your outreach while maintaining authenticity and professionalism.

## 🎯 Features

### Core Functionality
- **Personalized Email Generation**: Tailored emails for IB professionals at all seniority levels
- **Multiple Scenarios**: Initial outreach, follow-ups, thank-you notes, referral introductions, alumni connections
- **Tone Customization**: Automatically adjusts formality based on seniority and relationship type
- **Email Variations**: Generate multiple versions with different subject lines
- **Quality Metrics**: Character count, word count, and readability scores
- **Batch Processing**: Generate emails for multiple contacts from CSV
- **Contact Tracking**: Built-in CRM to track outreach and follow-ups

### Email Best Practices Built-In
✓ Concise (under 150 words ideal)
✓ Specific, actionable asks
✓ Genuine interest demonstration
✓ Professional but personable tone
✓ Strong subject lines
✓ Proper formatting and structure

## 🚀 Quick Start

### Installation

1. Clone or download this repository
2. No external dependencies required - uses Python standard library only!

### Basic Usage

```bash
# Run the interactive CLI
python3 ib_email_generator.py
```

That's it! The interactive menu will guide you through the process.

## 📋 Main Menu Options

```
1. Generate Single Email      - Interactive email creation
2. Batch Generate from CSV     - Process multiple contacts at once
3. View Contact Tracking       - See all tracked contacts
4. View Pending Follow-ups     - Check who needs follow-up
5. Search Contacts             - Find specific contacts
6. Export Tracking Data        - Export contacts to CSV
7. View Statistics             - See your outreach metrics
0. Exit                        - Close the application
```

## 💡 Usage Examples

### Example 1: Cold Outreach to VP

```
Scenario: Initial Outreach
Relationship: Cold
Target: John Smith
Bank: Goldman Sachs
Group: TMT M&A
Seniority: Vice President
Your Name: Jane Doe
Your Background: rising junior at Princeton studying Economics
Deal Mention: the Salesforce acquisition advisory
Specific Interest: enterprise software M&A
```

**Generated Email:**

```
Subject: Quick question about TMT M&A at Goldman Sachs

Hi John,

I hope this email finds you well. I'm Jane Doe, a rising junior at
Princeton studying Economics, and I've been following Goldman Sachs's
work in TMT M&A with great interest, particularly your work on the
Salesforce acquisition advisory.

I'm particularly drawn to enterprise software M&A and would love to
learn more about your experience at Goldman Sachs.

Would you have 15-20 minutes in the coming weeks for a brief call?
I'm happy to work around your schedule.

Thank you for considering my request.

Best regards,
Jane Doe

📊 Metrics: 94 words ✓ | Readability: 65.3 (Standard) ✓
```

### Example 2: Alumni Connection

```
Scenario: Alumni Connection
Relationship: Alumni
Target: Sarah Chen
School: Princeton
Your Background: current sophomore studying Finance
```

**Generated Email:**

```
Subject: Fellow Princeton alum interested in Healthcare M&A

Hi Sarah,

I hope this email finds you well. My name is Jane Doe, and I'm a
fellow Princeton alum currently a sophomore studying Finance. I came
across your profile and was impressed by your path from Princeton to
Morgan Stanley's Healthcare group.

I'm very interested in medical device M&A and would greatly value
your insights as a Princeton alum who has navigated this path.

Would you have 15-20 minutes for a brief call in the coming weeks?
I'd love to learn more about your experience and journey.

Thanks for considering, and Go Tigers!

Best,
Jane Doe
```

## 📊 Batch Processing

### CSV Format

Create a CSV file with the following columns:

```csv
name,bank,group,seniority,email,deal_mention,specific_interest,school,referrer_name
John Smith,Goldman Sachs,TMT M&A,Vice President,john.smith@gs.com,Salesforce acquisition,enterprise software M&A,Princeton,
Sarah Johnson,Morgan Stanley,Healthcare,Associate,sarah.johnson@ms.com,Medtronic deal,medical device M&A,,
```

**Required Columns:**
- `name` - First name of contact
- `bank` - Bank/firm name
- `group` - Practice group (e.g., TMT M&A, Healthcare)
- `seniority` - Analyst, Associate, Vice President, Director, Managing Director

**Optional Columns:**
- `email` - Email address
- `deal_mention` - Specific deal to reference
- `specific_interest` - Area of interest
- `school` - Alumni school name
- `referrer_name` - Name of person referring you

### Running Batch Processing

1. Prepare your CSV file (see `sample_contacts.csv`)
2. Select option 2 from main menu
3. Provide path to CSV file
4. Answer common questions (your name, background, scenario)
5. Emails will be generated and saved to `batch_emails_[timestamp]` folder

## 📈 Contact Tracking System

The tool automatically tracks all contacts in `contact_tracking.csv`:

- **Date contacted**
- **Follow-up date** (automatically calculated)
- **Response status**
- **Notes**

### Follow-up Timing (Auto-calculated)

- Initial outreach: 5 days
- Coffee chat follow-up: 2 days
- Post-interview thanks: 7 days
- Referral introduction: 4 days
- Alumni connection: 5 days

### Viewing Statistics

Track your outreach effectiveness:
- Total contacts
- Response rate
- Pending follow-ups
- Breakdown by bank
- Breakdown by scenario

## 🎨 Email Scenarios

### 1. Initial Outreach
First-time contact with a professional. Available for all relationship types (cold, warm, referral, alumni).

### 2. Coffee Chat Follow-up
Thank you email after an informational interview or coffee chat.

### 3. Post-Interview Thanks
Formal thank you after a job interview.

### 4. Referral Introduction
When someone has introduced you or suggested you reach out.

### 5. Alumni Connection
Reaching out to alumni from your school.

## 🔧 Customizing Templates

### Modifying Templates

Templates are in `email_templates.py`. Each template has:
- **Subject lines**: List of subject line variations
- **Body**: Email body with placeholders

Example template structure:

```python
"initial_outreach": {
    "cold": {
        "subject_lines": [
            "Quick question about {group} at {bank}",
            "Fellow {shared_background} interested in {group}",
        ],
        "body": """Hi {name},

Your email content with {placeholders}...

Best regards,
{your_name}"""
    }
}
```

### Available Placeholders

**Basic:**
- `{name}` - Target's name
- `{bank}` - Bank name
- `{group}` - Practice group
- `{seniority}` - Seniority level
- `{your_name}` - Your name
- `{your_background}` - Your background

**Optional:**
- `{deal_mention}` - Specific deal reference
- `{specific_interest}` - Area of interest
- `{school}` - School name
- `{referrer_name}` - Referrer's name
- `{connection_context}` - How you know each other

Add more placeholders in `DEFAULT_PLACEHOLDERS` dictionary!

## 📁 Project Structure

```
ib_email_generator/
│
├── ib_email_generator.py       # Main CLI application
├── email_generator.py           # Email generation engine
├── email_templates.py           # Email templates
├── tracking.py                  # Contact tracking system
├── utils.py                     # Utility functions (metrics, formatting)
├── config.py                    # Configuration and constants
├── sample_contacts.csv          # Example CSV for batch processing
└── IB_EMAIL_GENERATOR_README.md # This file

Generated files:
├── contact_tracking.csv         # Your contact database
├── email_*.txt                  # Saved individual emails
└── batch_emails_*/              # Batch generated emails
```

## 🎯 Best Practices

### DO:
✓ Personalize every email with specific details
✓ Reference specific deals or work when possible
✓ Keep emails under 150 words
✓ Have a clear, specific ask
✓ Follow up appropriately
✓ Track all outreach

### DON'T:
✗ Send generic, templated-sounding emails
✗ Write long paragraphs
✗ Be vague about what you want
✗ Follow up too aggressively
✗ Forget to track your contacts

## 📊 Understanding Email Metrics

### Word Count
- **Ideal**: Under 150 words
- **Why**: Busy professionals appreciate brevity

### Subject Line
- **Ideal**: Under 60 characters
- **Why**: Ensures full subject visible in inbox

### Readability Score (Flesch Reading Ease)
- **Target**: 60-70 (Standard, 8th-9th grade level)
- **Why**: Professional but easy to read quickly
- Higher score = easier to read

## 🔍 Tips for Success

### Research First
- Look up recent deals on the bank's website
- Check LinkedIn for shared connections
- Note any shared interests or background

### Timing Matters
- Avoid Monday mornings and Friday afternoons
- Best times: Tuesday-Thursday, 10 AM - 2 PM
- Follow up but don't be pushy

### Quality Over Quantity
- 10 well-researched emails > 50 generic ones
- Personalization is key
- Reference specific work or deals

### Tracking is Critical
- Use the built-in tracking system
- Note what works and what doesn't
- Follow up consistently

## 🛠️ Advanced Usage

### Modifying Follow-up Timing

Edit `FOLLOWUP_TIMING` in `config.py`:

```python
FOLLOWUP_TIMING = {
    "initial_outreach": 5,      # Change to your preference
    "coffee_chat_followup": 2,
    # ...
}
```

### Adding New Scenarios

1. Add scenario name to `EMAIL_SCENARIOS` in `config.py`
2. Create template in `email_templates.py`
3. Add follow-up timing if needed

### Custom Tone by Seniority

Modify `TONE_FORMALITY` in `config.py`:

```python
TONE_FORMALITY = {
    "Analyst": "friendly",
    "Associate": "friendly-professional",
    "Vice President": "professional",
    # ...
}
```

## 💪 Recruiting Season Workflow

### Week 1-2: Initial Outreach
1. Build target list in CSV
2. Batch generate initial outreach emails
3. Send 5-10 per day (quality over quantity)

### Week 3-4: Follow-ups
1. Check "Pending Follow-ups" daily
2. Send follow-up emails as needed
3. Track responses

### Week 5+: Coffee Chats & Interviews
1. Use thank-you templates after meetings
2. Keep tracking updated
3. Monitor statistics

### Throughout
- Update tracking after every email sent
- Note responses immediately
- Add any new contacts discovered

## 🤝 Contributing

Feel free to customize templates and add features! Common customizations:
- New email scenarios
- Additional personalization fields
- Industry-specific templates
- More banks/groups in examples

## 📝 License

Free to use and modify for personal recruiting purposes.

## 🙏 Acknowledgments

Built for students and career changers navigating investment banking recruiting. Good luck with your networking!

---

## 🆘 Troubleshooting

### "File not found" error
- Make sure all .py files are in the same directory
- Use full path for CSV files

### Emails seem too formal/informal
- Adjust `TONE_FORMALITY` in config.py
- Modify templates in email_templates.py

### Need to reset tracking
- Delete `contact_tracking.csv`
- System will create new one automatically

---

**Questions or Issues?**
Review the code comments - everything is documented!
Modify templates in `email_templates.py` to match your style.

**Good luck with your recruiting! 🚀**
