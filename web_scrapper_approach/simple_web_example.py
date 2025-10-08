#!/usr/bin/env python3
"""
Simple example for Web Scraping approach
"""

from web_scrapper import WebScrapperYouTube

def main():
    """Simple example using web scraping"""
    
    # Your playlist URL
    playlist_url = "https://www.youtube.com/playlist?list=PLpIkg8OmuX-JhFpkhgrAwZRtukO0SkwAt"
    
    print("🌐 Starting Web Scraping Approach...")
    print("🔧 Using Selenium for dynamic content loading")
    
    # Create scrapper instance
    scrapper = WebScrapperYouTube(headless=True)  # Set to False to see browser
    
    try:
        # Scrape the playlist
        results = scrapper.scrape_playlist(
            playlist_url=playlist_url,
            method="selenium",  # or "requests" for simpler approach
            custom_filename="web_scraped_example.txt"
        )
        
        if results['success']:
            print(f"\n✅ Success! Scraped {results['videos_count']} video titles")
            print(f"⏱️  Time taken: {results['duration']:.2f} seconds")
            print(f"🔧 Method used: {results['method'].upper()}")
            
            # Show first few titles
            print(f"\n📝 First 5 titles:")
            for video in results['videos'][:5]:
                print(f"{video.position}. {video.title}")
            
            if results['videos_count'] > 5:
                print(f"... and {results['videos_count'] - 5} more videos")
            
            print(f"\n📁 File saved: {results['file_path']}")
            
        else:
            print("❌ Scraping failed")
            if 'error' in results:
                print(f"Error: {results['error']}")
    
    finally:
        # Always cleanup
        scrapper.cleanup()

if __name__ == "__main__":
    main()
