#!/usr/bin/env python3
"""
Multi-playlist scrapper - Handle multiple YouTube playlists at once
"""

from youtube_scrapper import YouTubePlaylistScrapper
import os
from datetime import datetime

def scrape_multiple_playlists():
    """Scrape multiple playlists and save them with descriptive names"""
    
    # List of playlists to scrape
    playlists = [
        {
            "url": "https://www.youtube.com/playlist?list=PLpIkg8OmuX-K3Lo6IqP65xUAZq_YNkX3c",
            "name": "leetcode_problems"
        },
        {
            "url": "https://www.youtube.com/playlist?list=PLpIkg8OmuX-JhFpkhgrAwZRtukO0SkwAt", 
            "name": "dynamic_programming"
        }
    ]
    
    # Create scrapper instance
    scrapper = YouTubePlaylistScrapper()
    
    print("🚀 Starting multi-playlist scraping...")
    print(f"📝 Processing {len(playlists)} playlists")
    print("=" * 60)
    
    all_results = []
    
    for i, playlist in enumerate(playlists, 1):
        print(f"\n📋 [{i}/{len(playlists)}] Processing: {playlist['name']}")
        print(f"🔗 URL: {playlist['url']}")
        
        try:
            # Generate custom filename with timestamp
            timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
            titles_filename = f"{playlist['name']}_titles_{timestamp}.txt"
            
            results = scrapper.scrape_playlist(
                playlist_url=playlist['url'],
                save_titles=True,
                save_details=False,
                titles_filename=titles_filename
            )
            
            if results['success']:
                print(f"✅ Success! Scraped {results['videos_count']} videos")
                print(f"📁 Saved to: {results['files_created'][0]}")
                
                # Store results
                all_results.append({
                    'name': playlist['name'],
                    'url': playlist['url'],
                    'count': results['videos_count'],
                    'file': results['files_created'][0]
                })
                
            else:
                print(f"❌ Failed to scrape playlist: {playlist['name']}")
                
        except Exception as e:
            print(f"❌ Error processing {playlist['name']}: {str(e)}")
            continue
    
    # Summary
    print("\n" + "=" * 60)
    print("📊 SCRAPING SUMMARY")
    print("=" * 60)
    
    total_videos = 0
    for result in all_results:
        print(f"📋 {result['name']}: {result['count']} videos")
        print(f"   📁 File: {os.path.basename(result['file'])}")
        total_videos += result['count']
    
    print(f"\n🎯 Total videos scraped: {total_videos}")
    print(f"📁 All files saved in: output/")

if __name__ == "__main__":
    scrape_multiple_playlists()
