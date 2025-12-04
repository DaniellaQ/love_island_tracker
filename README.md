# Project Overview

This project tracks the Instagram follower growth of a Love Island contestant using a simple, automated data pipeline. It collects follower counts at scheduled intervals, validates the data, and stores clean records for later analysis.

### What’s Been Built So Far
1. Data Ingestion (track_followers.py)

Fetches follower count using Instaloader

Validates results (skips invalid or rate-limited responses)

Logs clean data with timestamps into a CSV file

2. Scheduling (hourly_runner.py)

Automatically runs the ingestion script on a schedule

Logs each run to scheduler.log for traceability

3. Environment & Structure

Virtual environment managed via venv

All dependencies stored in requirements.txt

Project tracked and version-controlled in GitHub
