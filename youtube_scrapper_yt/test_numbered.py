#!/usr/bin/env python3
"""
Test script to demonstrate the numbered format
"""

from youtube_scrapper import YouTubePlaylistScrapper

def test_numbered_format():
    """Test the numbered format with a simple example"""
    
    # Create scrapper instance
    scrapper = YouTubePlaylistScrapper()
    
    # Let's just use the existing data and reformat it
    # Read the existing file and reformat with numbers
    try:
        with open('output/video_titles_20251003_152611.txt', 'r', encoding='utf-8') as f:
            titles = [line.strip() for line in f.readlines() if line.strip()]
        
        # Create numbered version
        numbered_filename = 'output/numbered_video_titles.txt'
        with open(numbered_filename, 'w', encoding='utf-8') as f:
            for i, title in enumerate(titles, 1):
                f.write(f"{i}. {title}\n")
        
        print(f"✅ Created numbered format with {len(titles)} titles!")
        print(f"📁 File: {numbered_filename}")
        
        # Show first few lines
        print("\n📝 First 10 titles with numbers:")
        for i, title in enumerate(titles[:10], 1):
            print(f"{i}. {title}")
        
        if len(titles) > 10:
            print(f"... and {len(titles) - 10} more videos")
            
    except FileNotFoundError:
        print("❌ Previous output file not found. Please run the main scrapper first.")

if __name__ == "__main__":
    test_numbered_format()
