# app.py - Minimal Review Requester MVP
# Install: pip install -r requirements.txt
# Run: FLASK_ENV=development python app.py
# Configure SMTP and base URLs via .env

import sqlite3
from flask import Flask, request, jsonify, redirect, url_for, render_template_string
from itsdangerous import URLSafeSerializer
import smtplib
from email.message import EmailMessage
import os
from datetime import datetime
from dotenv import load_dotenv

load_dotenv()

DB = 'reviews.db'
SECRET = os.getenv('APP_SECRET', 'replace-with-a-strong-secret')
SENDER_EMAIL = os.getenv('SENDER_EMAIL')  # e.g., no-reply@yourdomain.com
SMTP_HOST = os.getenv('SMTP_HOST')
SMTP_PORT = int(os.getenv('SMTP_PORT', 587))
SMTP_USER = os.getenv('SMTP_USER')
SMTP_PASS = os.getenv('SMTP_PASS')

# Tips:
# - Set SENDER_EMAIL and SMTP_* in a .env file.
# - For Google review link you'll need the business Place ID. For Trustpilot encourage using the business review URL.

app =
