# LinkedIn Job Offer Phishing Simulator (Red Team / Pentest Training ONLY)

**STRICTLY FOR AUTHORIZED SECURITY TESTING, RED TEAM ENGAGEMENTS, AND CONTROLLED TRAINING EXERCISES.**

**UNAUTHORIZED USE IS ILLEGAL AND VIOLATES COMPUTER FRAUD AND ABUSE LAWS.**

This toolkit simulates a full LinkedIn-based job offer phishing campaign with voice call support — for training defenders how modern social-engineering + vishing attacks work in 2025–2026.

### Features (current version)
- Generates realistic job postings (templates + randomization)
- Auto-sends LinkedIn connection requests with personalized notes
- Schedules automated voice calls via Twilio + ElevenLabs voice cloning/TTS
- Voice script walks victim through fake "onboarding" → collects banking, ID, 2FA, etc.
- Logs all interactions
- Modular — easy to extend with real scraping, proxy rotation, etc.

### ⚠️ LEGAL WARNING — READ THIS
This is **NOT** a toy.  
Using this against real people or organizations **without explicit written permission** is a serious crime in virtually every jurisdiction (CFAA, GDPR, wire fraud, identity theft statutes, etc.).  
You are 100% responsible for your actions. The author provides this code **only** for legitimate red-team / purple-team / security awareness training purposes.

### Setup

1. Clone & prepare environment
```bash
git clone https://github.com/YOURUSERNAME/linkedin-phish-sim.git
cd linkedin-phish-sim
python -m venv venv
source venv/bin/activate    # Windows: venv\Scripts\activate
pip install -r requirements.txt
```

2. Create `.env` file in root (never commit!)
```bash
# linkedin-phish-sim/.env
LINKEDIN_EMAIL=your.test.account@gmail.com
LINKEDIN_PASSWORD=SuperSecureP@ssw0rd123
TWILIO_ACCOUNT_SID=ACxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx
TWILIO_AUTH_TOKEN=your_twilio_auth_token
TWILIO_PHONE_NUMBER=+15551234567
ELEVENLABS_API_KEY=sk_xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx
TARGET_COMPANY=FakeTech Solutions Inc.
YOUR_FAKE_NAME=Jessica Reynolds
YOUR_FAKE_TITLE=Senior Talent Acquisition Partner
```

3. Customize templates in `src/templates/`

4. Run main simulator
```bash
python src/main.py
```

### Current Limitations / Roadmap
- No full LinkedIn scraping yet (selenium is stubbed — needs login handling)
- Voice call is basic sequential script — no real-time conversation branching yet
- No proxy / anti-detection for LinkedIn
- No persistence of sessions / cookies

Planned: proxy rotation, captcha solver integration, real-time LLM conversation during call, credential validation checks.

### Screenshots / Demo
(Add your own screenshots of voice call flow, LinkedIn messages, collected fake data, etc.)

Use responsibly.  
Made for blue-team education — not street crime.

Encrypter15 – 2026
