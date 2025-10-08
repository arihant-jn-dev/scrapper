# YouTube Playlist Scrapper

A comprehensive and extensible YouTube playlist scrapper built with Python. This tool extracts video titles and metadata from YouTube playlists and saves them in various formats.

## Features

- ✅ Extract video titles from YouTube playlists
- ✅ Save titles to text file (one per line)
- ✅ Optional detailed metadata extraction (JSON format)
- ✅ Robust error handling and logging
- ✅ Modular design for easy enhancements
- ✅ Support for private/unlisted videos in public playlists
- ✅ Automatic output directory creation
- ✅ Configurable logging levels

## Installation

1. Make sure you have Python 3.7+ installed
2. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

## Quick Start

### Method 1: Run the main script
```bash
python youtube_scrapper.py
```

### Method 2: Use the simple example
```bash
python simple_example.py
```

### Method 3: Use as a module
```python
from youtube_scrapper import YouTubePlaylistScrapper

# Create scrapper instance
scrapper = YouTubePlaylistScrapper()

# Scrape playlist
results = scrapper.scrape_playlist(
    playlist_url="YOUR_PLAYLIST_URL_HERE",
    save_titles=True,
    save_details=False
)

print(f"Scraped {results['videos_count']} videos!")
```

## Configuration

### Basic Usage
```python
scrapper = YouTubePlaylistScrapper(
    output_dir="output",     # Output directory
    log_level="INFO"         # Logging level: DEBUG, INFO, WARNING, ERROR
)
```

### Scraping Options
```python
results = scrapper.scrape_playlist(
    playlist_url="YOUR_URL",
    save_titles=True,           # Save titles to .txt file
    save_details=True,          # Save detailed info to .json file
    titles_filename="my_titles.txt",      # Custom filename
    details_filename="my_details.json"    # Custom filename
)
```

## Output Formats

### Text File (video_titles_TIMESTAMP.txt)
```
1. Video Title 1
2. Video Title 2
3. Video Title 3
...
```

### JSON File (video_details_TIMESTAMP.json)
```json
{
  "extracted_at": "2025-10-03T...",
  "total_videos": 3,
  "videos": [
    {
      "title": "Video Title 1",
      "video_id": "abc123",
      "url": "https://www.youtube.com/watch?v=abc123",
      "duration": "10:30",
      "upload_date": "20231015",
      "uploader": "Channel Name",
      "view_count": 12345,
      "description": "Video description..."
    }
  ]
}
```

## Error Handling

The scrapper includes robust error handling:
- Skips unavailable/private videos
- Continues processing even if some videos fail
- Logs all errors and warnings
- Graceful degradation for missing metadata

## Extending the Scrapper

The modular design makes it easy to add new features:

### 1. Add New Output Formats
```python
def save_to_csv(self, videos: List[VideoInfo], filename: str = None) -> str:
    # Implementation for CSV export
    pass
```

### 2. Add Filtering Options
```python
def filter_videos_by_duration(self, videos: List[VideoInfo], 
                             min_duration: int = None, 
                             max_duration: int = None) -> List[VideoInfo]:
    # Implementation for duration filtering
    pass
```

### 3. Add Download Capabilities
```python
def download_videos(self, videos: List[VideoInfo], 
                   quality: str = "best") -> List[str]:
    # Implementation for video downloading
    pass
```

### 4. Add Metadata Analysis
```python
def analyze_playlist_stats(self, videos: List[VideoInfo]) -> Dict[str, Any]:
    # Implementation for playlist statistics
    pass
```

## Future Enhancement Ideas

1. **Download Features**: Add video/audio downloading capabilities
2. **Filtering**: Filter by duration, upload date, view count, etc.
3. **Analytics**: Generate playlist statistics and insights
4. **Multiple Formats**: Support CSV, Excel, XML output formats
5. **Batch Processing**: Process multiple playlists at once
6. **Web Interface**: Add a simple web UI using Flask/FastAPI
7. **Database Storage**: Store results in SQLite/PostgreSQL
8. **Scheduling**: Add scheduled scraping with cron-like functionality
9. **API Integration**: Create REST API endpoints
10. **GUI Application**: Desktop app using tkinter or PyQt

## Dependencies

- `yt-dlp`: YouTube metadata extraction
- `requests`: HTTP requests (for future enhancements)

## Troubleshooting

### Common Issues

1. **"No videos found"**: Check if the playlist URL is correct and public
2. **"Permission denied"**: Make sure you have write permissions in the output directory
3. **"Module not found"**: Install dependencies using `pip install -r requirements.txt`

### Debug Mode
Enable debug logging for detailed output:
```python
scrapper = YouTubePlaylistScrapper(log_level="DEBUG")
```

## License

This project is open source and available under the MIT License.

## Contributing

Feel free to submit issues, fork the repository, and create pull requests for any improvements.
