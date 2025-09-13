import requests
import os
from urllib.parse import urlparse

def main():
    print("Welcome to Sir Image Fetcher")
    print("A helper for mindfully collecting images from the web\n")
    
    # Get URL from user
    url = input("Please enter the image URL: ")
    
    try:
        # Create directory if it doesn't exist
        os.makedirs("Fetched_Images", exist_ok=True)
        
        # Fetch the image
        response = requests.get(url, timeout=10)
        # Check if the request was successful (e.g., status code 200)
        # If the server returned an error (like 404 or 500), this will raise an exception
        response.raise_for_status()
        
        # Break down the URL into parts (like domain, path, etc.)
        # This helps us extract the image filename from the URL path
        parsed_url = urlparse(url)
        filename = os.path.basename(parsed_url.path)
        
        if not filename:
            filename = "downloaded_image.jpg"
            
        # Save the image
        filepath = os.path.join("Fetched_Images", filename)
        
        with open(filepath, 'wb') as f:
            f.write(response.content)
            
        print(f"✓ Successfully fetched: {filename}")
        print(f"✓ Image saved to {filepath}")
        print("\nSir Image Fetcher says 'Happy Viewing!'")
        
    except requests.exceptions.RequestException as e:
        print(f"✗ Connection error: {e}")
    except Exception as e:
        print(f"✗ An error occurred: {e}")

if __name__ == "__main__":
    main()