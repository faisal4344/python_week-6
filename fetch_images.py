import requests
import os
from urllib.parse import urlparse
import hashlib

def create_folder(folder_name="Fetched_Images"):
    """Create folder if it doesn't exist and return its path."""
    os.makedirs(folder_name, exist_ok=True)
    return folder_name

def get_filename(url, folder):
    """Extract filename from URL or generate one. Avoid overwriting existing files."""
    parsed_url = urlparse(url)
    filename = os.path.basename(parsed_url.path)
    
    if not filename:
        filename = "downloaded_image.jpg"
    
    filepath = os.path.join(folder, filename)
    count = 1
    while os.path.exists(filepath):
        name, ext = os.path.splitext(filename)
        filepath = os.path.join(folder, f"{name}_{count}{ext}")
        count += 1
    
    return filepath

def download_image(url, folder):
    """Download an image from URL, handle errors, avoid duplicates."""
    try:
        response = requests.get(url, timeout=10)
        response.raise_for_status()
        
        # Ensure the URL points to an image
        if 'image' not in response.headers.get('Content-Type', ''):
            print(f"✗ URL does not contain an image: {url}")
            return
        
        filepath = get_filename(url, folder)
        
        # Check for duplicate content
        image_hash = hashlib.md5(response.content).hexdigest()
        existing_hashes = [
            hashlib.md5(open(os.path.join(folder, f), 'rb').read()).hexdigest()
            for f in os.listdir(folder)
        ]
        if image_hash in existing_hashes:
            print(f"✗ Duplicate image skipped: {filepath}")
            return
        
        # Save image
        with open(filepath, 'wb') as f:
            f.write(response.content)
        
        print(f"✓ Successfully fetched: {os.path.basename(filepath)}")
        print(f"✓ Image saved to {filepath}\n")
        
    except requests.exceptions.RequestException as e:
        print(f"✗ Connection error: {e}")
    except Exception as e:
        print(f"✗ An error occurred: {e}")

def main():
    print("Welcome to the Ubuntu Image Fetcher")
    print("A tool for mindfully collecting images from the web\n")
    
    folder = create_folder()
    
    urls = input("Please enter image URLs (comma-separated): ")
    urls_list = [url.strip() for url in urls.split(',') if url.strip()]
    
    for url in urls_list:
        download_image(url, folder)
    
    print("Connection strengthened. Community enriched.")

if __name__ == "__main__":
    main()
