#!/usr/bin/env python3
"""
Test script to run the bot function directly.
This creates a simple HTML page with ACTIONS_LIST and tests the bot.
"""

import time
import json
from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager

# Import the bot function
from src.bot.bot import run_bot


def create_test_page():
    """Create a simple test HTML page with ACTIONS_LIST."""
    html_content = """
    <!DOCTYPE html>
    <html>
    <head>
        <title>Bot Test Page</title>
        <style>
            body { font-family: Arial, sans-serif; margin: 40px; }
            input { margin: 10px; padding: 5px; width: 200px; }
            button { margin: 10px; padding: 10px; background: #007bff; color: white; border: none; cursor: pointer; }
            .end-session { background: #dc3545; }
            .spacer { height: 2000px; background: linear-gradient(to bottom, #f0f0f0, #e0e0e0); }
        </style>
    </head>
    <body>
        <h1>Bot Test Form</h1>

        <div>
            <label for="username">Username:</label>
            <input type="text" id="username" placeholder="Enter username">
        </div>

        <div>
            <label for="email">Email:</label>
            <input type="email" id="email" placeholder="Enter email">
        </div>

        <div>
            <label for="message">Message:</label>
            <input type="text" id="message" placeholder="Enter message">
        </div>

        <button id="login-button">Submit Form</button>

        <div class="spacer"></div>

        <button class="end-session">End Session</button>

        <script>
            // Define ACTIONS_LIST for the bot
            window.ACTIONS_LIST = [
                {
                    "type": "input",
                    "selector": {"id": "username"},
                    "args": {"text": "testuser123"}
                },
                {
                    "type": "input",
                    "selector": {"id": "email"},
                    "args": {"text": "test@example.com"}
                },
                {
                    "type": "input",
                    "selector": {"id": "message"},
                    "args": {"text": "Hello, this is a test message!"}
                }
            ];
        </script>
    </body>
    </html>
    """

    # Write to a temporary HTML file
    with open("test_page.html", "w") as f:
        f.write(html_content)

    return "file://" + __import__("os").path.abspath("test_page.html")


def setup_driver():
    """Set up Chrome WebDriver with headless mode."""
    chrome_options = Options()
    chrome_options.add_argument("--headless")
    chrome_options.add_argument("--no-sandbox")
    chrome_options.add_argument("--disable-dev-shm-usage")
    chrome_options.add_argument("--disable-gpu")
    chrome_options.add_argument("--window-size=1920,1080")

    # Use webdriver-manager to automatically download ChromeDriver
    service = Service(ChromeDriverManager().install())
    driver = webdriver.Chrome(service=service, options=chrome_options)

    return driver


def main():
    """Main test function."""
    print("Setting up test environment...")

    # Create test page
    test_url = create_test_page()
    print(f"Test page created at: {test_url}")

    # Setup driver
    driver = setup_driver()
    print("Chrome WebDriver initialized")

    try:
        # Navigate to test page
        print("Navigating to test page...")
        driver.get(test_url)
        time.sleep(2)

        # Run the bot
        print("Running bot...")
        success = run_bot(driver)

        if success:
            print("✅ Bot completed successfully!")
        else:
            print("❌ Bot failed!")

    except Exception as e:
        print(f"❌ Error during bot execution: {e}")

    finally:
        # Clean up
        driver.quit()
        print("WebDriver closed")

        # Remove test file
        import os

        if os.path.exists("test_page.html"):
            os.remove("test_page.html")
            print("Test file cleaned up")


if __name__ == "__main__":
    main()
