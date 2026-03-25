#!/usr/bin/env python3
"""
Email Reply Tracking System
Monitor inbox for responses to outreach emails
"""

import os
import json
from datetime import datetime
from pathlib import Path

# Configuration
TRACKING_FILE = "/home/admin/.openclaw/workspace/pipeline/reply-tracking.json"
EMAILS_SENT_LOG = "/home/admin/.openclaw/workspace/pipeline/emails-sent.log"
REPLIES_LOG = "/home/admin/.openclaw/workspace/pipeline/replies-received.log"

def load_tracking():
    """Load or create tracking data."""
    if os.path.exists(TRACKING_FILE):
        with open(TRACKING_FILE, 'r') as f:
            return json.load(f)
    else:
        return {
            "campaign_start": "2026-03-25",
            "total_sent": 0,
            "emails": [],
            "replies": [],
            "stats": {
                "sent": 0,
                "replied": 0,
                "positive": 0,
                "negative": 0,
                "no_reply": 0,
                "reply_rate": "0%"
            }
        }

def add_email_sent(business_name, email_address, demo_url, niche, city, sent_at=None):
    """Log a sent email."""
    data = load_tracking()
    
    email_record = {
        "business": business_name,
        "email": email_address,
        "demo_url": demo_url,
        "niche": niche,
        "city": city,
        "sent_at": sent_at or datetime.now().isoformat(),
        "status": "SENT",
        "followups": []
    }
    
    data["emails"].append(email_record)
    data["total_sent"] += 1
    data["stats"]["sent"] += 1
    
    save_tracking(data)
    print(f"✅ Logged: {business_name} ({email_address})")

def log_reply(business_name, reply_type="UNKNOWN", interest_level="UNKNOWN", notes=""):
    """Log a received reply."""
    data = load_tracking()
    
    reply_record = {
        "business": business_name,
        "reply_type": reply_type,  # POSITIVE, NEGATIVE, QUESTION, OUT_OF_OFFICE
        "interest_level": interest_level,  # HIGH, MEDIUM, LOW
        "notes": notes,
        "received_at": datetime.now().isoformat()
    }
    
    data["replies"].append(reply_record)
    data["stats"]["replied"] += 1
    
    if reply_type.upper() == "POSITIVE":
        data["stats"]["positive"] += 1
    elif reply_type.upper() == "NEGATIVE":
        data["stats"]["negative"] += 1
    
    # Update email status
    for email in data["emails"]:
        if email["business"] == business_name:
            email["status"] = f"REPLIED ({reply_type})"
            break
    
    # Calculate reply rate
    if data["stats"]["sent"] > 0:
        rate = (data["stats"]["replied"] / data["stats"]["sent"]) * 100
        data["stats"]["reply_rate"] = f"{rate:.1f}%"
    
    save_tracking(data)
    
    # Also log to text file
    with open(REPLIES_LOG, 'a') as f:
        f.write(f"{datetime.now().isoformat()} | {business_name} | {reply_type} | {interest_level} | {notes}\n")
    
    print(f"✅ Reply logged: {business_name} - {reply_type} ({interest_level})")

def add_followup(business_name, followup_type="DAY_3", sent_at=None):
    """Log a follow-up email."""
    data = load_tracking()
    
    for email in data["emails"]:
        if email["business"] == business_name:
            email["followups"].append({
                "type": followup_type,
                "sent_at": sent_at or datetime.now().isoformat()
            })
            break
    
    save_tracking(data)
    print(f"✅ Follow-up logged: {business_name} - {followup_type}")

def get_stats():
    """Print campaign statistics."""
    data = load_tracking()
    
    print("\n" + "="*60)
    print("📊 CAMPAIGN STATISTICS")
    print("="*60)
    print(f"Campaign Start: {data['campaign_start']}")
    print(f"Total Emails Sent: {data['stats']['sent']}")
    print(f"Total Replies: {data['stats']['replied']}")
    print(f"Reply Rate: {data['stats']['reply_rate']}")
    print()
    print("Reply Breakdown:")
    print(f"  Positive: {data['stats']['positive']}")
    print(f"  Negative: {data['stats']['negative']}")
    print(f"  No Reply: {data['stats']['sent'] - data['stats']['replied']}")
    print()
    
    if data['stats']['sent'] > 0:
        close_rate = (data['stats']['positive'] / data['stats']['sent']) * 100
        print(f"Estimated Close Rate: {close_rate:.1f}%")
        potential_deals = data['stats']['positive'] * 0.25  # 25% close rate
        print(f"Potential Deals: {potential_deals:.1f}")
        revenue_potential = potential_deals * 2497  # Average deal value
        print(f"Revenue Potential: £{revenue_potential:,.0f}")
    
    print("="*60 + "\n")

def save_tracking(data):
    """Save tracking data."""
    with open(TRACKING_FILE, 'w') as f:
        json.dump(data, f, indent=2)

def list_pending_followups(days=3):
    """List emails that need follow-up."""
    data = load_tracking()
    now = datetime.now()
    
    print(f"\n📧 Emails needing Day-{days} follow-up:")
    print("="*60)
    
    for email in data["emails"]:
        if email["status"] == "SENT":
            sent_date = datetime.fromisoformat(email["sent_at"])
            days_since = (now - sent_date).days
            
            if days_since >= days:
                has_followup = any(f["type"] == f"DAY_{days}" for f in email.get("followups", []))
                if not has_followup:
                    print(f"  • {email['business']} ({email['niche']} - {email['city']})")
                    print(f"    Sent: {email['sent_at'][:10]} | Demo: {email['demo_url']}")
    
    print("="*60 + "\n")

if __name__ == "__main__":
    import sys
    
    if len(sys.argv) < 2:
        print("Usage:")
        print("  python3 reply_tracker.py stats - Show campaign stats")
        print("  python3 reply_tracker.py reply <business> <type> <level> [notes]")
        print("  python3 reply_tracker.py followups <days> - Show pending follow-ups")
        print("  python3 reply_tracker.py add <business> <email> <demo_url> <niche> <city")
        sys.exit(1)
    
    command = sys.argv[1]
    
    if command == "stats":
        get_stats()
    elif command == "reply":
        if len(sys.argv) < 5:
            print("Usage: reply_tracker.py reply <business> <type> <level> [notes]")
            sys.exit(1)
        business = sys.argv[2]
        reply_type = sys.argv[3]
        interest = sys.argv[4]
        notes = " ".join(sys.argv[5:]) if len(sys.argv) > 5 else ""
        log_reply(business, reply_type, interest, notes)
    elif command == "followups":
        days = int(sys.argv[2]) if len(sys.argv) > 2 else 3
        list_pending_followups(days)
    elif command == "add":
        if len(sys.argv) < 7:
            print("Usage: add <business> <email> <demo_url> <niche> <city>")
            sys.exit(1)
        add_email_sent(sys.argv[2], sys.argv[3], sys.argv[4], sys.argv[5], sys.argv[6])
    else:
        print(f"Unknown command: {command}")
        sys.exit(1)
