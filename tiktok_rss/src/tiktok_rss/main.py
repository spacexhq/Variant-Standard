import argparse
import asyncio
import sys
import os
from .fetcher import fetch_user_videos
from .rss_builder import generate_rss
from .config import get_ms_token

async def generate_user_feed(username):
    """
    Orchestrator to fetch videos and generate RSS for a single user.
    """
    ms_token = get_ms_token()
    if not ms_token:
        print("ERROR: MS_TOKEN environment variable not set.")
        print("Please set your TikTok ms_token as an environment variable:")
        print("  export MS_TOKEN='your_token_here'")
        print("See .env.example for more details.")
        sys.exit(1)
    
    print(f"Processing user: {username}")
    user_info, videos = await fetch_user_videos(username)
    if user_info and videos:
        await generate_rss(username, user_info, videos)
    else:
        print(f"No data found for {username}")

def main():
    """
    Main CLI entry point.
    """
    parser = argparse.ArgumentParser(description="Generate RSS feeds from TikTok users.")
    parser.add_argument("username", nargs="?", help="TikTok username to process")
    parser.add_argument("--file", help="Path to a CSV file containing usernames (header: username)", default="subscriptions.csv")
    
    args = parser.parse_args()
    
    if args.username:
        asyncio.run(generate_user_feed(args.username))
    elif args.file:
        import csv
        if os.path.exists(args.file):
            usernames = []
            with open(args.file, 'r') as f:
                reader = csv.DictReader(f)
                if 'username' not in reader.fieldnames:
                     # Fallback if no header or different header, try first column
                     f.seek(0)
                     # Check if it has header
                     # Assuming "username" header as per original script
                     pass
                for row in reader:
                    if 'username' in row:
                        usernames.append(row['username'])
            
            for user in usernames:
                asyncio.run(generate_user_feed(user))
        else:
            print(f"File not found: {args.file}")
            print("Usage: tiktok-rss <username> OR tiktok-rss --file subscriptions.csv")
    else:
        parser.print_help()

if __name__ == "__main__":
    main()
