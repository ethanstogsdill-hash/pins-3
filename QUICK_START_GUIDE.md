# IB Email Generator - Quick Start Guide 🚀

## Installation (30 seconds)

1. **No dependencies to install!** Uses Python standard library only.
2. Make sure you have Python 3.6+ installed: `python3 --version`
3. That's it!

## Run the Tool

```bash
python3 ib_email_generator.py
```

Or if made executable:
```bash
./ib_email_generator.py
```

## First Time Using? Try This:

### Generate Your First Email (2 minutes)

1. Run: `python3 ib_email_generator.py`
2. Select option **1** (Generate Single Email)
3. Follow the prompts:

**Example inputs:**
```
Email scenario: 1 (initial_outreach)
Relationship type: 1 (cold)
Target's first name: John
Bank/Firm: Goldman Sachs
Group: TMT M&A
Seniority: 3 (Vice President)
Your name: [Your Name]
Your background: rising junior at Yale studying Economics
Deal mention: [press Enter to skip or add specific deal]
Specific interest: enterprise software M&A
Number of variations: 3
```

4. You'll get 3 email variations with metrics!
5. Choose to save and/or track

## Common Scenarios

### Scenario 1: Alumni Outreach
```
Menu: 1
Scenario: 5 (alumni_connection) or 1 with relationship 4 (alumni)
Fill in: name, bank, group, seniority, your info, school name
```

### Scenario 2: Referral Introduction
```
Menu: 1
Scenario: 1 (initial_outreach)
Relationship: 3 (referral)
Don't forget: Referrer's name when prompted
```

### Scenario 3: Thank You After Coffee Chat
```
Menu: 1
Scenario: 2 (coffee_chat_followup)
Fill in: meeting time, key takeaway, specific topic discussed
```

### Scenario 4: Batch Generate for 10 Contacts
```
Menu: 2
Prepare CSV first (see sample_contacts.csv)
Follow prompts - all emails generated automatically!
```

## Quick Tips

### ✓ DO:
- **Be specific**: Mention actual deals or work you've researched
- **Keep it short**: Under 150 words is ideal
- **Personalize**: Use real connections or interests
- **Track everything**: Use the built-in tracking

### ✗ DON'T:
- Don't skip the deal_mention if you found something relevant
- Don't make emails too long (tool will warn you)
- Don't forget to follow up (tool tracks this!)

## Understanding the Metrics

After generating, you'll see:

```
📊 Email Metrics:
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
Word Count:       94 ✓ Ideal          ← Keep under 150
Characters:      547
Subject Length:   43 ✓ Good           ← Keep under 60
Readability:    65.3 (Standard) ✓     ← 60-70 is perfect
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
```

**Goal**: All ✓ checks!

## File Organization

After using the tool, you'll have:
```
your_folder/
├── ib_email_generator.py       ← Run this
├── contact_tracking.csv         ← Auto-created, tracks contacts
├── email_John_Smith_20240115.txt  ← Saved emails
└── batch_emails_20240115/      ← Batch generation output
```

## Batch Processing in 3 Steps

### Step 1: Create CSV
Use `sample_contacts.csv` as template or create:
```csv
name,bank,group,seniority,email
John Smith,Goldman Sachs,TMT M&A,Vice President,john.smith@gs.com
Sarah Lee,Morgan Stanley,Healthcare,Associate,sarah.lee@ms.com
```

### Step 2: Run Batch Generator
```bash
python3 ib_email_generator.py
Select: 2 (Batch Generate from CSV)
Enter CSV path: sample_contacts.csv
Select scenario and relationship type
Enter your name and background
```

### Step 3: Find Your Emails
All emails saved to `batch_emails_[timestamp]/`
All contacts automatically added to tracking!

## Tracking & Follow-ups

### View Your Contacts
```
Menu: 3 (View Contact Tracking)
```

### Check Who Needs Follow-up
```
Menu: 4 (View Pending Follow-ups)
```

### Search Contacts
```
Menu: 5 (Search Contacts)
Search by: Bank, Group, Seniority, or Name
```

### View Your Statistics
```
Menu: 7 (View Statistics)
```
See: Total contacts, response rate, breakdown by bank/scenario

## Customization

### Change Templates
Edit `email_templates.py`:
- Find your scenario (e.g., "initial_outreach")
- Modify subject_lines or body text
- Use {placeholders} for personalization

### Change Follow-up Timing
Edit `config.py`:
```python
FOLLOWUP_TIMING = {
    "initial_outreach": 5,  # Change to 3, 7, etc.
    # ...
}
```

### Add New Placeholders
1. Add to `DEFAULT_PLACEHOLDERS` in `email_templates.py`
2. Use in templates with `{your_placeholder}`
3. Will be prompted when generating

## Troubleshooting

**Q: "Module not found" error**
A: Make sure all .py files are in the same folder

**Q: CSV file not found**
A: Use full path: `/Users/name/Downloads/contacts.csv`

**Q: Want to start fresh with tracking**
A: Delete `contact_tracking.csv` - it will recreate automatically

**Q: Emails too formal/informal**
A: Edit `TONE_FORMALITY` in `config.py`

**Q: Need different subject lines**
A: Add to `subject_lines` list in `email_templates.py`

## Best Practices for IB Recruiting

### Research First (10 min per contact)
1. LinkedIn profile (school, past roles, interests)
2. Bank website (recent deals in their group)
3. Google News (recent press releases)
4. Shared connections (ask for intro if possible)

### Timing Matters
- **Best**: Tuesday-Thursday, 10 AM - 2 PM
- **Avoid**: Monday mornings, Friday afternoons
- **Follow-up**: Tool suggests timing (typically 5 days)

### Quality Over Quantity
- **Don't**: Send 100 generic emails
- **Do**: Send 20 personalized, researched emails
- **Expected response rate**: 20-30% if well-researched

### Email Cadence
```
Day 1:  Initial outreach
Day 5:  Follow-up if no response (tool tracks this)
Day 12: Final gentle follow-up
        Then move on
```

### Track Everything
The tool helps you track:
- Who you contacted
- When you contacted them
- When to follow up
- Who responded
- Notes about each contact

Use it religiously during recruiting season!

## Sample Workflow: Recruiting Season

### Week 1-2: Build Target List
1. Research 30-50 contacts at target banks
2. Note specific deals, shared connections
3. Build CSV with all contacts
4. Prioritize: Alumni > Referrals > Warm > Cold

### Week 3-4: Initial Outreach
1. Send 5-10 emails per day using batch processor
2. Add all to tracking
3. Research next day's batch
4. Quality over quantity!

### Week 5-6: Follow-ups & Coffee Chats
1. Check "Pending Follow-ups" daily
2. Send follow-ups using tool
3. After coffee chats, use "coffee_chat_followup" template
4. Update tracking with responses

### Ongoing: Maintain Relationships
1. Use "View Statistics" to monitor response rate
2. Adjust approach if rate is low
3. Keep notes in tracking system
4. Send thank-yous after all interactions

## Advanced Features

### Export Tracking Data
```
Menu: 6 (Export Tracking Data)
```
Creates CSV export with all contacts for backup or analysis

### Multiple Variations
Generate 3-5 variations and pick the best, or A/B test with different contacts

### Batch Processing
Process 10-20 contacts at once during peak recruiting

## Getting Help

1. **Read the docs**: `IB_EMAIL_GENERATOR_README.md`
2. **Check code comments**: Everything is documented
3. **Modify templates**: Make them your own style
4. **Test with one email first**: Before batch processing

## Next Steps

1. ✓ Generate your first email
2. ✓ Save it and add to tracking
3. ✓ Actually send the email!
4. ✓ Set reminder to check for follow-up (tool tells you when)
5. ✓ Use "View Pending Follow-ups" regularly

---

## One More Thing...

This tool generates **drafts**. Always:
- Review before sending
- Personalize further if needed
- Check spelling/grammar
- Verify email address
- Research the person first

**The tool helps you scale quality, not spam.**

---

## Quick Reference Card

```
╔═══════════════════════════════════════════════════════╗
║           IB EMAIL GENERATOR CHEAT SHEET              ║
╠═══════════════════════════════════════════════════════╣
║ START:           python3 ib_email_generator.py       ║
║                                                       ║
║ SCENARIOS:                                            ║
║   1 - Initial outreach        (cold/warm/referral)   ║
║   2 - Coffee chat follow-up   (after meeting)        ║
║   3 - Post-interview thanks   (after interview)      ║
║   4 - Referral introduction   (someone intro'd you)  ║
║   5 - Alumni connection       (same school)          ║
║                                                       ║
║ TIPS:                                                 ║
║   • Keep under 150 words                             ║
║   • Reference specific deals                          ║
║   • Track everything                                  ║
║   • Follow up in 5 days                              ║
║   • Quality > Quantity                                ║
║                                                       ║
║ FILES:                                                ║
║   • config.py          (settings)                    ║
║   • email_templates.py (edit templates)              ║
║   • sample_contacts.csv(batch example)               ║
║   • contact_tracking.csv(auto-generated)             ║
╚═══════════════════════════════════════════════════════╝
```

**Good luck with your recruiting! 🎯**
