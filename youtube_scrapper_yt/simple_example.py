#!/usr/bin/env python3
"""
Simple usage example for YouTube Playlist Scrapper
"""

from youtube_scrapper import YouTubePlaylistScrapper

def main():
    """Simple example of how to use the scrapper"""
    
    # Your playlist URL
    playlist_url = "https://www.youtube.com/playlist?list=PLpIkg8OmuX-JhFpkhgrAwZRtukO0SkwAt"
    
    # Create scrapper instance
    scrapper = YouTubePlaylistScrapper()
    
    # Extract video titles and save to file
    print("🚀 Starting playlist scraping...")
    
    results = scrapper.scrape_playlist(
        playlist_url=playlist_url,
        save_titles=True,      # Save titles to text file
        save_details=False     # Don't save detailed JSON (set to True if needed)
    )
    
    if results['success']:
        print(f"\n✅ Success! Scraped {results['videos_count']} video titles")
        
        # Print first few titles as preview
        print("\n📝 First few video titles:")
        for i, video in enumerate(results['videos'][:5], 1):
            print(f"{i}. {video.title}")
        
        if len(results['videos']) > 5:
            print(f"... and {len(results['videos']) - 5} more videos")
        
        print(f"\n📁 Output files:")
        for file_path in results['files_created']:
            print(f"   - {file_path}")
    else:
        print("❌ Failed to scrape playlist")

if __name__ == "__main__":
    main()
