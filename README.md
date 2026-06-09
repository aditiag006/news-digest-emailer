# 📰 Personalised News Digest Emailer

A Python script that fetches top news headlines on topics you care about 
and emails you a clean HTML newsletter every morning — automatically.

## Features
- Fetches live news from NewsAPI across multiple topics
- Builds a clean HTML email with article cards
- Sends to your Gmail inbox via SMTP
- Runs daily via Windows Task Scheduler
- Deduplicates articles across topics
- Logs errors to digest.log

## Setup
### 1. Clone the repo
git clone https://github.com/yourusername/news-digest-emailer.git

### 2. Install dependencies
pip install requests schedule python-dotenv

### 3. Add your secrets
Create a config_secrets.py file (never commit this):
NEWS_API_KEY = "your_newsapi_key"
GMAIL_ADDRESS = "youremail@gmail.com"
GMAIL_APP_PASSWORD = "your_app_password"

### 4. Edit config.json with your topics
### 5. Run
python main.py


## Project Structure
- fetch_news.py — fetches articles from NewsAPI
- build_email.py — builds the HTML email template
- send_email.py — sends the email via Gmail SMTP
- main.py — orchestrates everything + scheduler
- config.json — your topics and recipient email

## Tech Used
Python, NewsAPI, smtplib, schedule
