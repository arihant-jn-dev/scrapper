#!/usr/bin/env python3
"""
Quick Selenium Demo - See It In Action!

A simple script to demonstrate Selenium working with a real website.
This will scrape some basic data from popular sites to show how it works.

Run this to see Selenium in action!
"""

from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager
import time
import json

def quick_demo():
    """Quick demonstration of Selenium scraping"""
    
    print("🚀 SELENIUM QUICK DEMO")
    print("="*50)
    
    # Setup Chrome options
    chrome_options = Options()
    chrome_options.add_argument("--headless")  # Run in background
    chrome_options.add_argument("--no-sandbox")
    chrome_options.add_argument("--disable-dev-shm-usage")
    
    # Setup driver
    service = Service(ChromeDriverManager().install())
    driver = webdriver.Chrome(service=service, options=chrome_options)
    
    results = {}
    
    try:
        # Demo 1: Scraping Quotes
        print("\n1️⃣ DEMO: Scraping Quotes from quotes.toscrape.com")
        print("-" * 40)
        
        driver.get("http://quotes.toscrape.com")
        
        # Wait for quotes to load
        wait = WebDriverWait(driver, 10)
        quotes = wait.until(EC.presence_of_all_elements_located((By.CLASS_NAME, "quote")))
        
        print(f"   📊 Found {len(quotes)} quotes on the page")
        
        quote_data = []
        for i, quote in enumerate(quotes[:3], 1):  # First 3 quotes
            text = quote.find_element(By.CLASS_NAME, "text").text
            author = quote.find_element(By.CLASS_NAME, "author").text
            quote_data.append({"text": text, "author": author})
            print(f"   {i}. \"{text[:50]}...\" - {author}")
        
        results["quotes"] = quote_data
        
        # Demo 2: Hacker News Headlines
        print("\n2️⃣ DEMO: Scraping Hacker News Headlines")
        print("-" * 40)
        
        driver.get("https://news.ycombinator.com")
        
        # Wait for stories to load
        stories = wait.until(EC.presence_of_all_elements_located((By.CLASS_NAME, "athing")))
        
        print(f"   📊 Found {len(stories)} stories on the page")
        
        news_data = []
        for i, story in enumerate(stories[:5], 1):  # First 5 stories
            try:
                title_element = story.find_element(By.CSS_SELECTOR, ".titleline > a")
                title = title_element.text
                url = title_element.get_attribute("href")
                news_data.append({"title": title, "url": url})
                print(f"   {i}. {title[:60]}...")
            except Exception as e:
                print(f"   ⚠️ Error extracting story {i}: {str(e)}")
        
        results["news"] = news_data
        
        # Demo 3: Simple Search Test
        print("\n3️⃣ DEMO: Testing Search Functionality")
        print("-" * 40)
        
        driver.get("https://httpbin.org/forms/post")
        
        # Find form elements
        try:
            # Fill out a simple form
            custname = driver.find_element(By.NAME, "custname")
            custtel = driver.find_element(By.NAME, "custtel")
            
            custname.send_keys("Selenium Test User")
            custtel.send_keys("123-456-7890")
            
            print("   ✅ Successfully filled out form fields")
            print("   👤 Name: Selenium Test User")
            print("   📞 Phone: 123-456-7890")
            
            results["form_test"] = "success"
            
        except Exception as e:
            print(f"   ⚠️ Form test failed: {str(e)}")
            results["form_test"] = "failed"
        
        # Demo 4: Getting Page Information
        print("\n4️⃣ DEMO: Extracting Page Metadata")
        print("-" * 40)
        
        driver.get("https://example.com")
        
        page_info = {
            "title": driver.title,
            "url": driver.current_url,
            "page_source_length": len(driver.page_source)
        }
        
        print(f"   📄 Page Title: {page_info['title']}")
        print(f"   🔗 URL: {page_info['url']}")
        print(f"   📏 Page Source Length: {page_info['page_source_length']} characters")
        
        results["page_info"] = page_info
        
    except Exception as e:
        print(f"❌ Demo failed: {str(e)}")
        results["error"] = str(e)
    
    finally:
        driver.quit()
        print("\n🧹 Browser closed")
    
    # Save results
    with open("selenium_demo_results.json", "w", encoding="utf-8") as f:
        json.dump(results, f, indent=2, ensure_ascii=False)
    
    print(f"\n💾 Results saved to: selenium_demo_results.json")
    
    print("\n✅ DEMO COMPLETED!")
    print("="*50)
    print("🎓 What you just saw:")
    print("   ✅ Selenium opening web pages automatically")
    print("   ✅ Finding and extracting data from elements")
    print("   ✅ Filling out forms programmatically")
    print("   ✅ Handling different types of websites")
    print("   ✅ Saving extracted data to files")
    
    print("\n🎯 This demonstrates:")
    print("   • How Selenium can automate any browser task")
    print("   • Why it's powerful for scraping dynamic content")
    print("   • How to structure a scraping workflow")
    print("   • The basics of element finding and interaction")

if __name__ == "__main__":
    quick_demo()
