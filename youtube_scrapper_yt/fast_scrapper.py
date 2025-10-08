#!/usr/bin/env python3
"""
Fast YouTube Playlist Scrapper - Optimized for speed when only titles are needed
"""

import os
import logging
from datetime import datetime
from typing import List
import yt_dlp


class FastYouTubePlaylistScrapper:
    """
    Optimized YouTube playlist scrapper focused on speed for title extraction.
    Uses flat extraction mode for much faster processing.
    """
    
    def __init__(self, output_dir: str = "output"):
        """Initialize the fast scrapper"""
        self.output_dir = output_dir
        self.setup_logging()
        self.setup_output_directory()
        
        # Optimized yt-dlp options for fast title extraction
        self.ydl_opts = {
            'quiet': True,
            'no_warnings': True,
            'extract_flat': True,  # KEY: This makes it much faster
            'ignoreerrors': True,
            'skip_download': True,
        }
    
    def setup_logging(self):
        """Setup logging"""
        logging.basicConfig(
            level=logging.INFO,
            format='%(asctime)s - %(levelname)s - %(message)s',
            datefmt='%Y-%m-%d %H:%M:%S'
        )
        self.logger = logging.getLogger(__name__)
    
    def setup_output_directory(self):
        """Create output directory"""
        os.makedirs(self.output_dir, exist_ok=True)
    
    def extract_titles_fast(self, playlist_url: str) -> List[str]:
        """
        Fast extraction of just video titles from playlist.
        
        Args:
            playlist_url: YouTube playlist URL
            
        Returns:
            List of video titles
        """
        self.logger.info(f"🚀 Fast extracting titles from: {playlist_url}")
        titles = []
        
        try:
            with yt_dlp.YoutubeDL(self.ydl_opts) as ydl:
                # Extract playlist info (flat mode = much faster)
                playlist_info = ydl.extract_info(playlist_url, download=False)
                
                if 'entries' not in playlist_info:
                    self.logger.error("No entries found in playlist")
                    return titles
                
                total_videos = len(playlist_info['entries'])
                self.logger.info(f"📊 Found {total_videos} videos in playlist")
                
                for i, entry in enumerate(playlist_info['entries'], 1):
                    if entry is None:
                        self.logger.debug(f"Skipping unavailable video {i}")
                        continue
                    
                    title = entry.get('title', f'Video {i} (Title unavailable)')
                    titles.append(title)
                    
                    # Progress indicator for large playlists
                    if i % 20 == 0:
                        self.logger.info(f"⏳ Processed {i}/{total_videos} videos...")
                
                self.logger.info(f"✅ Successfully extracted {len(titles)} titles")
                
        except Exception as e:
            self.logger.error(f"❌ Error extracting playlist: {str(e)}")
            raise
        
        return titles
    
    def save_numbered_titles(self, titles: List[str], filename: str = None) -> str:
        """Save titles with line numbers to file"""
        if filename is None:
            timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
            filename = f"fast_video_titles_{timestamp}.txt"
        
        filepath = os.path.join(self.output_dir, filename)
        
        try:
            with open(filepath, 'w', encoding='utf-8') as f:
                for i, title in enumerate(titles, 1):
                    f.write(f"{i}. {title}\n")
            
            self.logger.info(f"💾 Saved {len(titles)} titles to: {filepath}")
            return filepath
            
        except Exception as e:
            self.logger.error(f"❌ Error saving file: {str(e)}")
            raise
    
    def scrape_fast(self, playlist_url: str, custom_filename: str = None) -> dict:
        """
        Main fast scraping method.
        
        Args:
            playlist_url: YouTube playlist URL
            custom_filename: Optional custom filename
            
        Returns:
            Results dictionary
        """
        start_time = datetime.now()
        
        self.logger.info("🏃‍♂️ Starting FAST playlist scraping...")
        
        # Extract titles
        titles = self.extract_titles_fast(playlist_url)
        
        if not titles:
            return {
                'success': False,
                'titles_count': 0,
                'file_path': None,
                'duration': 0
            }
        
        # Save to file
        file_path = self.save_numbered_titles(titles, custom_filename)
        
        # Calculate duration
        end_time = datetime.now()
        duration = (end_time - start_time).total_seconds()
        
        self.logger.info(f"🎯 COMPLETED in {duration:.2f} seconds!")
        
        return {
            'success': True,
            'titles_count': len(titles),
            'file_path': file_path,
            'duration': duration,
            'titles': titles
        }


def main():
    """Demo the fast scrapper"""
    
    playlist_urls = [
        "https://www.youtube.com/playlist?list=PLpIkg8OmuX-K3Lo6IqP65xUAZq_YNkX3c",
        "https://www.youtube.com/playlist?list=PLpIkg8OmuX-JhFpkhgrAwZRtukO0SkwAt"
    ]
    
    scrapper = FastYouTubePlaylistScrapper()
    
    for i, url in enumerate(playlist_urls, 1):
        print(f"\n{'='*60}")
        print(f"Processing Playlist {i}/{len(playlist_urls)}")
        print('='*60)
        
        try:
            results = scrapper.scrape_fast(url, f"fast_playlist_{i}.txt")
            
            if results['success']:
                print(f"✅ SUCCESS!")
                print(f"📊 Videos: {results['titles_count']}")
                print(f"⏱️  Time: {results['duration']:.2f} seconds")
                print(f"📁 File: {os.path.basename(results['file_path'])}")
                
                # Show first 5 titles
                print(f"\n📝 First 5 titles:")
                for j, title in enumerate(results['titles'][:5], 1):
                    print(f"  {j}. {title}")
                
                if results['titles_count'] > 5:
                    print(f"  ... and {results['titles_count'] - 5} more")
            else:
                print("❌ FAILED")
                
        except Exception as e:
            print(f"❌ ERROR: {str(e)}")


if __name__ == "__main__":
    main()
