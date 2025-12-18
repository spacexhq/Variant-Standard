import os
import asyncio
from TikTokApi import TikTokApi
from .config import get_ms_token

async def fetch_user_videos(username, count=10):
    """
    Fetch latest videos for a given TikTok username.
    
    Args:
        username (str): TikTok username.
        count (int): Number of videos to fetch.
        
    Returns:
        tuple: (user_info_dict, list_of_video_objects)
    """
    ms_token = get_ms_token()
    
    async with TikTokApi() as api:
        await api.create_sessions(ms_tokens=[ms_token], num_sessions=1, sleep_after=3, headless=False)
        user = api.user(username)
        
        try:
            user_info = await user.info()
            videos = []
            async for video in user.videos(count=count):
                videos.append(video)
            return user_info, videos
        except Exception as e:
            print(f"Error fetching data for {username}: {e}")
            return None, []
