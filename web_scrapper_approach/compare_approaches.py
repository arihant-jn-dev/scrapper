#!/usr/bin/env python3
"""
Comparison script showing both approaches side by side
"""

import sys
import os
from datetime import datetime

# Add the YouTube scrapper path
sys.path.append('../youtube_scrapper_yt')

try:
    from fast_scrapper import FastYouTubePlaylistScrapper
    YT_SCRAPPER_AVAILABLE = True
except ImportError:
    print("⚠️ YouTube scrapper not available")
    YT_SCRAPPER_AVAILABLE = False

from web_scrapper import WebScrapperYouTube

def compare_approaches():
    """Compare both scrapping approaches"""
    
    playlist_url = "https://www.youtube.com/playlist?list=PLpIkg8OmuX-JhFpkhgrAwZRtukO0SkwAt"
    
    print("🔄 COMPARING SCRAPPING APPROACHES")
    print("=" * 60)
    print(f"📋 Playlist: {playlist_url}")
    print("=" * 60)
    
    results = {}
    
    # Approach 1: yt-dlp (if available)
    if YT_SCRAPPER_AVAILABLE:
        print("\n🚀 APPROACH 1: yt-dlp (Fast)")
        print("-" * 40)
        
        try:
            yt_scrapper = FastYouTubePlaylistScrapper(output_dir="output")
            start_time = datetime.now()
            
            yt_results = yt_scrapper.scrape_fast(
                playlist_url, 
                custom_filename="comparison_ytdlp.txt"
            )
            
            end_time = datetime.now()
            duration = (end_time - start_time).total_seconds()
            
            results['yt-dlp'] = {
                'success': yt_results['success'],
                'count': yt_results.get('titles_count', 0),
                'duration': duration,
                'method': 'yt-dlp API'
            }
            
            print(f"✅ yt-dlp: {yt_results['titles_count']} videos in {duration:.2f}s")
            
        except Exception as e:
            print(f"❌ yt-dlp failed: {str(e)}")
            results['yt-dlp'] = {'success': False, 'error': str(e)}
    else:
        print("\n⚠️ APPROACH 1: yt-dlp - NOT AVAILABLE")
    
    # Approach 2: Web Scraping
    print("\n🌐 APPROACH 2: Web Scraping (Selenium)")
    print("-" * 40)
    
    web_scrapper = WebScrapperYouTube(output_dir="output", headless=True)
    
    try:
        start_time = datetime.now()
        
        web_results = web_scrapper.scrape_playlist(
            playlist_url,
            method="selenium",
            custom_filename="comparison_selenium.txt"
        )
        
        end_time = datetime.now()
        duration = (end_time - start_time).total_seconds()
        
        results['selenium'] = {
            'success': web_results['success'],
            'count': web_results.get('videos_count', 0),
            'duration': duration,
            'method': 'Selenium WebDriver'
        }
        
        if web_results['success']:
            print(f"✅ Selenium: {web_results['videos_count']} videos in {duration:.2f}s")
        else:
            print(f"❌ Selenium failed")
            
    except Exception as e:
        print(f"❌ Selenium failed: {str(e)}")
        results['selenium'] = {'success': False, 'error': str(e)}
    
    finally:
        web_scrapper.cleanup()
    
    # Approach 3: Requests (simpler but less reliable)
    print("\n📡 APPROACH 3: Web Scraping (Requests)")
    print("-" * 40)
    
    web_scrapper_requests = WebScrapperYouTube(output_dir="output")
    
    try:
        start_time = datetime.now()
        
        requests_results = web_scrapper_requests.scrape_playlist(
            playlist_url,
            method="requests",
            custom_filename="comparison_requests.txt"
        )
        
        end_time = datetime.now()
        duration = (end_time - start_time).total_seconds()
        
        results['requests'] = {
            'success': requests_results['success'],
            'count': requests_results.get('videos_count', 0),
            'duration': duration,
            'method': 'Requests + BeautifulSoup'
        }
        
        if requests_results['success']:
            print(f"✅ Requests: {requests_results['videos_count']} videos in {duration:.2f}s")
        else:
            print(f"❌ Requests method returned no results (expected - less reliable)")
            
    except Exception as e:
        print(f"❌ Requests failed: {str(e)}")
        results['requests'] = {'success': False, 'error': str(e)}
    
    # Summary
    print("\n" + "=" * 60)
    print("📊 COMPARISON SUMMARY")
    print("=" * 60)
    
    for approach, result in results.items():
        if result.get('success'):
            print(f"✅ {approach.upper():<10}: {result['count']:<3} videos in {result['duration']:<6.2f}s - {result['method']}")
        else:
            print(f"❌ {approach.upper():<10}: FAILED - {result.get('error', 'Unknown error')}")
    
    print("\n🎯 RECOMMENDATIONS:")
    print("1. yt-dlp: Fastest and most reliable (if you need just titles)")
    print("2. Selenium: Good alternative, works with dynamic content")
    print("3. Requests: Simplest but least reliable for YouTube")

if __name__ == "__main__":
    compare_approaches()
