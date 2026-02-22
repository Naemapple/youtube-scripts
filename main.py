"""
YouTube Liked Videos Viewer
Display your liked videos from YouTube with details like title, channel, and duration.
"""

import os
import pickle
import re
import requests
from google_auth_oauthlib.flow import InstalledAppFlow
from google.auth.transport.requests import Request
from google.oauth2.credentials import Credentials
from googleapiclient.discovery import build

# YouTube API scope - allows reading user's liked videos
SCOPES = ['https://www.googleapis.com/auth/youtube.readonly']

# File paths for authentication
TOKEN_FILE = 'token.pickle'
CREDENTIALS_FILE = 'credentials.json'


def authenticate_youtube():
    """
    Authenticate with YouTube API using OAuth2.
    
    Returns:
        google.oauth2.credentials.Credentials: Authenticated credentials
    """
    creds = None
    
    # Load saved token if available
    if os.path.exists(TOKEN_FILE):
        with open(TOKEN_FILE, 'rb') as token:
            creds = pickle.load(token)
    
    # Get new credentials if needed
    if not creds or not creds.valid:
        if creds and creds.expired and creds.refresh_token:
            creds.refresh(Request())
        else:
            flow = InstalledAppFlow.from_client_secrets_file(
                CREDENTIALS_FILE, SCOPES)
            creds = flow.run_local_server(port=0)
        
        # Save credentials for future use
        with open(TOKEN_FILE, 'wb') as token:
            pickle.dump(creds, token)
    
    return creds


def check_if_short(video_id):
    """
    Check if a video is a YouTube Short by attempting to access the shorts URL.
    
    Args:
        video_id (str): The YouTube video ID
    
    Returns:
        bool: True if it's a short, False if it's a regular video
    """
    url = f"https://www.youtube.com/shorts/{video_id}"
    
    try:
        response = requests.head(url, allow_redirects=False, timeout=5)
        
        # If status is 200, it's a short
        if response.status_code == 200:
            return True
        # If status is 301/302/303 redirect, it's a regular video
        elif response.status_code in [301, 302, 303]:
            return False
        else:
            return False
            
    except requests.exceptions.RequestException:
        # On error, assume not a short
        return False


def get_watch_history(num_videos=10):
    """
    Fetch your liked videos from YouTube, excluding shorts.
    
    Args:
        num_videos (int): Number of videos to retrieve (default: 10)
    
    Returns:
        list: List of video information dictionaries
    """
    try:
        creds = authenticate_youtube()
        youtube = build('youtube', 'v3', credentials=creds)
        
        # Fetch liked videos from the 'LL' (Liked Later) playlist
        request = youtube.playlistItems().list(
            playlistId='LL',
            part='snippet,contentDetails',
            maxResults=num_videos * 2  # Get extra to filter out shorts
        )
        
        response = request.execute()
        video_ids = [item['snippet']['resourceId']['videoId'] for item in response.get('items', [])]
        
        if not video_ids:
            return []
        
        # Get video details for duration display
        videos_request = youtube.videos().list(
            part='snippet,contentDetails',
            id=','.join(video_ids)
        )
        videos_response = videos_request.execute()
        
        # Create a map of video details for quick lookup
        video_details_map = {video['id']: video for video in videos_response.get('items', [])}
        
        videos = []
        
        for item in response.get('items', []):
            video_id = item['snippet']['resourceId']['videoId']
            snippet = item['snippet']
            
            if video_id not in video_details_map:
                continue
            
            # Skip shorts using the check_if_short function
            if check_if_short(video_id):
                continue
            
            # Parse and format duration
            duration_str = video_details_map[video_id]['contentDetails']['duration']
            match = re.match(r'PT(?:(\d+)H)?(?:(\d+)M)?(?:(\d+)S)?', duration_str)
            
            hours = int(match.group(1) or 0)
            minutes = int(match.group(2) or 0)
            seconds = int(match.group(3) or 0)
            
            duration_display = f"{minutes}:{seconds:02d}"
            if hours > 0:
                duration_display = f"{hours}:{minutes:02d}:{seconds:02d}"
            
            video_info = {
                'title': snippet['title'],
                'channel': snippet['channelTitle'],
                'video_id': video_id,
                'published_at': snippet['publishedAt'],
                'duration': duration_display
            }
            videos.append(video_info)
            
            if len(videos) >= num_videos:
                break
        
        return videos
    
    except Exception as e:
        print(f"Error: {e}")
        return []


def display_videos(videos):
    """Display the liked videos in a readable format."""
    if not videos:
        print("No videos found.")
        return
    
    print("\n" + "="*80)
    print(f"Your {len(videos)} Liked Videos")
    print("="*80 + "\n")
    
    for i, video in enumerate(videos, 1):
        print(f"{i}. {video['title']}")
        print(f"   Channel: {video['channel']}")
        print(f"   Duration: {video['duration']}")
        print(f"   Link: https://www.youtube.com/watch?v={video['video_id']}")
        print()


def main():
    """Main entry point."""
    videos = get_watch_history(num_videos=15)
    display_videos(videos)


if __name__ == '__main__':
    main()
