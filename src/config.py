# config.py
# Developer: Encrypter15 (encrypter15@gmail.com)
# License: MIT (for authorized use only)
# Description: Configuration and constants for LinkedIn phishing simulation
# Version: 1.0.0
# Recent Changes:
# - 1.0.0 (2026-03-08): Initial structure, env loading, constants

import os
from dotenv import load_dotenv

load_dotenv()

# LinkedIn credentials (use test/throwaway account)
LINKEDIN_EMAIL = os.getenv("LINKEDIN_EMAIL")
LINKEDIN_PASSWORD = os.getenv("LINKEDIN_PASSWORD")

# Twilio for outbound calls
TWILIO_ACCOUNT_SID = os.getenv("TWILIO_ACCOUNT_SID")
TWILIO_AUTH_TOKEN = os.getenv("TWILIO_AUTH_TOKEN")
TWILIO_PHONE_NUMBER = os.getenv("TWILIO_PHONE_NUMBER")

# ElevenLabs TTS / voice cloning
ELEVENLABS_API_KEY = os.getenv("ELEVENLABS_API_KEY")

# Campaign branding
TARGET_COMPANY = os.getenv("TARGET_COMPANY", "GlobalTech Innovations")
FAKE_RECRUITER_NAME = os.getenv("YOUR_FAKE_NAME", "Jessica Reynolds")
FAKE_RECRUITER_TITLE = os.getenv("YOUR_FAKE_TITLE", "Senior Talent Acquisition Partner")

# Paths
TEMPLATES_DIR = "src/templates"
VOICE_SCRIPTS_DIR = "src/voice_scripts"
LOGS_DIR = "logs"

# Ensure directories exist
os.makedirs(TEMPLATES_DIR, exist_ok=True)
os.makedirs(VOICE_SCRIPTS_DIR, exist_ok=True)
os.makedirs(LOGS_DIR, exist_ok=True)
