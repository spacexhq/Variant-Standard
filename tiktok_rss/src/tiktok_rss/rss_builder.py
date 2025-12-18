import os
from datetime import datetime, timezone
from feedgen.feed import FeedGenerator
from .config import get_gh_raw_url
from .utils import capture_screenshot

async def generate_rss(username, user_info, videos, output_dir="rss"):
    """
    Generate an RSS feed for a user based on their videos.
    
    Args:
        username (str): TikTok username.
        user_info (dict): User information from TikTok API.
        videos (list): List of video objects.
        output_dir (str): Directory to save the RSS file.
    """
    gh_raw_url = get_gh_raw_url()
    
    fg = FeedGenerator()
    fg.id(f'https://www.tiktok.com/@{username}')
    fg.title(f'{username} TikTok')
    fg.author({'name': 'TikTok RSS Generator', 'email': 'example@example.com'})
    fg.link(href='http://tiktok.com', rel='alternate')
    fg.logo(f'{gh_raw_url}tiktok-rss.png')
    fg.subtitle(f'Latest TikToks from {username}')
    fg.link(href=f'{gh_raw_url}rss/{username}.xml', rel='self')
    fg.language('en')

    updated = None

    for video in videos:
        fe = fg.add_entry()
        video_dict = video.as_dict
        video_id = video.id
        link = f"https://tiktok.com/@{username}/video/{video_id}"
        
        fe.id(link)
        
        # Parse timestamp
        ts = datetime.fromtimestamp(video_dict['createTime'], timezone.utc)
        fe.published(ts)
        fe.updated(ts)
        
        updated = max(ts, updated) if updated else ts

        # Set Title
        desc = video_dict.get('desc', '')
        fe.title(desc[0:255] if desc else "No Title")
        fe.link(href=link)

        # Content and Screenshot
        content = desc[0:255] if desc else "No Description"
        
        if 'video' in video_dict and 'cover' in video_dict['video']:
            cover_url = video_dict['video']['cover']
            
            # Handle screenshot generation
            # Note: In a real reuse scenario, we might want to configure where thumbnails go.
            # Here we follow the original logic of 'thumbnails/username/screenshot_X.jpg'
            
            # Extract filename from URL or use video ID
            # Original logic used url path segments. 
            # We'll stick to a simpler safe path if possible, or use original logic.
            from urllib.parse import urlparse
            parsed_url = urlparse(cover_url)
            path_segments = parsed_url.path.split('/')
            last_segment = [seg for seg in path_segments if seg][-1]
            
            thumbnails_dir = os.path.join("thumbnails", username)
            os.makedirs(thumbnails_dir, exist_ok=True)
            
            screenshot_filename = f"screenshot_{last_segment}.jpg"
            screenshot_path = os.path.join(thumbnails_dir, screenshot_filename)
            
            # Check if exists, else capture
            if not os.path.isfile(screenshot_path):
                await capture_screenshot(cover_url, screenshot_path)
            
            screenshot_url = f"{gh_raw_url}thumbnails/{username}/{screenshot_filename}"
            content = f'<img src="{screenshot_url}" /> {content}'

        fe.content(content)

    if updated:
        fg.updated(updated)
    else:
        fg.updated(datetime.now(timezone.utc))

    os.makedirs(output_dir, exist_ok=True)
    rss_file_path = os.path.join(output_dir, f"{username}.xml")
    fg.rss_file(rss_file_path, pretty=True)
    print(f"Generated RSS feed: {rss_file_path}")
