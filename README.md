# YouTube Watch History Viewer - Setup Guide

## What This Project Does
This Python script fetches and displays your **last 10 watched YouTube videos** with information like:
- Video title
- Channel name
- When it was published
- Direct YouTube link

## Prerequisites
- Python 3.6 or later
- A Google account (to access YouTube API)

## Setup Instructions

### Step 1: Install Required Libraries
Open PowerShell in this folder and run:

```powershell
pip install google-auth-oauthlib google-auth-httplib2 google-api-python-client
```

### Step 2: Set Up Google API Credentials
1. Go to [Google Cloud Console](https://console.cloud.google.com/)
2. Create a new project:
   - Click the project dropdown at the top
   - Click "NEW PROJECT"
   - Give it a name like "YouTube-Viewer"
   - Click CREATE
3. Enable the YouTube API:
   - In the search bar, type "YouTube Data API v3"
   - Click on it and press ENABLE
4. Create OAuth2 Credentials:
   - Go to "Credentials" in the left menu
   - Click "Create Credentials" → "OAuth 2.0 Client ID"
   - You may need to create an OAuth consent screen first:
     - Choose "External"
     - Fill in required fields (you can use basic info)
     - Add YouTube API scope: `https://www.googleapis.com/auth/youtube.readonly`
   - For application type, choose "Desktop App"
   - Click CREATE
5. Download the credentials:
   - Click the download icon next to your OAuth 2.0 Client ID
   - It will download a JSON file
   - **Rename it to `credentials.json`** and place it in this same folder

### Step 3: Run the Script
In PowerShell, run:

```powershell
python main.py
```

**First time only:**
- Your browser will open asking you to sign in to Google
- Click "Allow" when asked for permissions
- A token will be saved locally for future runs

**After first run:**
- The script will use your saved token automatically
- No browser popup needed

## How It Works (Beginner Explanation)

1. **Authentication**: The script uses OAuth2 to securely log into your YouTube account
2. **Fetch History**: Uses YouTube API to get your watch history playlist
3. **Display**: Shows you the last 10 videos you watched with useful info

## Troubleshooting

**"credentials.json not found"**
- Download it from Google Cloud Console (see Step 2)
- Make sure it's named exactly `credentials.json`

**"Error: Invalid grant"**
- Delete `token.pickle` file
- Run the script again to re-authenticate

**API not enabled**
- Go back to Google Cloud Console
- Make sure YouTube Data API v3 is enabled for your project

## Next Steps to Extend This
Once you understand this, you could:
- Add search functionality to find videos by title
- Get video statistics (views, likes, comments)
- Filter videos by channel
- Save video data to a CSV file

Happy learning! 🚀
