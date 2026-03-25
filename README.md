# AI Website Redesign Pipeline 🚀

**Automated Local Business Website Modernization**

Find businesses with outdated websites → Auto-generate modern redesigns → Deploy to free hosting → Send personalized outreach emails

![Pipeline](https://img.shields.io/badge/Leads-95+-green)
![Deployment](https://img.shields.io/badge/Sites-95+-blue)
![Revenue](https://img.shields.io/badge/Potential-£6k--36k-purple)

---

## 🎯 What It Does

1. **Scrapes Google Maps** for local businesses in any city/niche
2. **AI Vision Scoring** - Rates website design quality (1-10)
3. **Auto-Redesign** - Generates modern, mobile-friendly websites
4. **Free Hosting** - Deploys to here.now (permanent URLs)
5. **Email Outreach** - Creates personalized outreach emails
6. **Reply Tracking** - Monitors responses and follow-ups

---

## 🚀 Quick Start

### Prerequisites
- Python 3.8+
- Node.js (for here.now deployment)
- Oxylabs API key (optional, for real Google Maps scraping)

### Installation

```bash
# Clone repository
git clone https://github.com/Tigha66/ai-website-pipeline.git
cd ai-website-pipeline

# Install dependencies
pip install -r requirements.txt

# Set environment variables (optional)
export OXYLABS_API_KEY="your_key_here"
```

### Run Pipeline

```bash
# Basic usage
python3 run_pipeline.py "nail salons" "Sydney, Australia"

# Advanced: Run daily at 9 AM
python3 run_pipeline.py "plumbers" "London, UK" --daily

# Check campaign stats
python3 reply_tracker.py stats
```

---

## 📁 Project Structure

```
ai-website-pipeline/
├── run_pipeline.py              # Main orchestrator
├── step1_google_maps_scraper.py # Finds businesses on Google Maps
├── step2_website_qualifier.py   # AI vision scoring
├── step3_website_redesigner.py  # Auto-generates websites
├── step4_website_deployer.py    # Deploys to here.now
├── reply_tracker.py             # Email reply tracking
├── requirements.txt             # Python dependencies
├── templates/                   # Email templates
│   └── outreach_template.txt
└── README.md                    # This file
```

---

## 📊 Campaign Results (Live Example)

| Metric | Value |
|--------|-------|
| **Businesses Found** | 95+ |
| **Emails Sent** | 52 |
| **Demo Sites Live** | 95+ |
| **Countries** | 6 (AU, UK, US, CA, NZ, SG) |
| **Cities** | 25+ |
| **Niches** | 13 |
| **Revenue Potential** | £6,000-£36,000 |

---

## 🌐 Live Demo Sites

All demo sites are permanently hosted on here.now:

- https://margarets-nails.here-now.app
- https://melbourne-emergency-plumbers.here-now.app
- https://london-emergency-plumbers.here-now.app
- https://nyc-emergency-plumbing.here-now.app
- ... and 90+ more!

---

## 📧 Email Templates

Includes 3-tier follow-up system:
- **Day 1:** Initial outreach with demo link
- **Day 3:** Friendly follow-up
- **Day 7:** Final attempt
- **Day 14:** Discount offer (optional)

---

## 💰 Business Model

1. Find local businesses with outdated websites
2. Create free demo redesign (takes 2-3 minutes)
3. Send personalized email with demo link
4. Close deals at £997-£4,997 per website
5. Deliver final website (based on demo)

**Conversion Rates:**
- Reply rate: 10-20%
- Close rate: 20-30%
- Average deal: £1,497-£2,497

---

## 🛠️ Customization

### Add New Niches
Edit `step1_google_maps_scraper.py` to add demo data for new business types.

### Change Email Templates
Edit `templates/outreach_template.txt` to customize your outreach message.

### Use Real Google Maps Data
Set `OXYLABS_API_KEY` environment variable for live scraping.

---

## 📈 Scaling

### Daily Targets
- Run 2-4 pipelines per day
- Generate 8-16 new leads daily
- Send follow-ups on Day 3, 7

### Monthly Goals
- 100+ leads generated
- 10-20 replies received
- 5-8 deals closed
- £10,000-£25,000 revenue

---

## 🔒 Privacy & Ethics

- ✅ Only use publicly available business data
- ✅ Respect unsubscribe requests
- ✅ Provide genuine value (free demo)
- ✅ No spam - personalized emails only
- ✅ Follow local email marketing laws

---

## 📞 Support

**Created by:** Abdelhaq (Tigha66)  
**GitHub:** https://github.com/Tigha66  
**Demo Portfolio:** https://marine-sierra-tchq.here.now.app/

---

## 📄 License

MIT License - Feel free to use, modify, and distribute!

---

**Built with ❤️ for local businesses worldwide**
