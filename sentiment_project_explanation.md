# Universal Sentiment Analysis Platform - Project Explanation

## Overview
This project is a web-based sentiment analysis platform built with Python and Flask. It accepts comments from users, classifies them into positive, negative, or neutral categories, and displays results using an interactive dashboard.

The project is organized into a Flask backend, a text processing pipeline, a sentiment analysis engine, comment fetchers for social platforms, and a frontend UI built with HTML, CSS, and JavaScript.

---

## How to run the app

1. Open a terminal in `c:\Users\abhijeet\Downloads\sentimental\Edunet\sma`
2. Install dependencies:
   ```powershell
   python -m pip install flask flask-cors vaderSentiment pandas numpy matplotlib beautifulsoup4 lxml requests instaloader youtube-comment-downloader
   ```
3. Start the app:
   ```powershell
   python .\app.py
   ```
4. Open the browser at:
   ```
   http://127.0.0.1:5000
   ```

> Note: `run.bat` also starts the app using `.venv\Scripts\python.exe app.py` if the virtual environment exists.

---

## Architecture

The app architecture can be summarized as:

- `index.html` + `app.js` → user input / comment submission
- `app.py` → Flask server, handles API requests
- `sentiment_engine.py` → sentiment classification logic
- `text_processor.py` → cleans raw comment text before classification
- `comment_fetcher.py` → retrieves comments from URLs (YouTube, Reddit, Instagram)
- `creator_analytics.py` → aggregates multiple sources and computes business metrics
- `dashboard.html` + `dashboard.js` → displays results and charts

---

## File-by-file explanation

### `app.py`
- Main application entry point.
- Uses Flask to host the web app and API endpoints.
- Supports these routes:
  - `/` → home page (`index.html`)
  - `/dashboard` → results page (`dashboard.html`)
  - `/api/analyze` → analyze manually entered comments
  - `/api/analyze-url` → fetch comments from a URL and analyze them
  - `/api/demo` → run a demo analysis with sample comments
  - `/api/session/<session_id>` → retrieve past results stored in memory
  - `/api/creator/analyze` → analyze a creator based on multiple content URLs and manual sources
- Initializes:
  - `SentimentAnalyzer()` from `sentiment_engine.py`
  - `CreatorAnalyzer()` from `creator_analytics.py`
- Stores session results in the `sessions` dictionary.

### `sentiment_engine.py`
- Loads the pre-trained sentiment model from `model_pickle`.
- Provides `SentimentAnalyzer.analyze_comments(comments)`.
- Workflow:
  1. Clean each comment with `text_processor.clean()`.
  2. Use the VADER model to compute a compound sentiment score.
  3. Classify comments:
     - `score > 0` → positive
     - `score < 0` → negative
     - `score == 0` → neutral
- Returns structured results with lists and counts.

### `text_processor.py`
- Core text normalization and cleaning module.
- Purpose: improve sentiment model accuracy by removing noise and normalizing text.
- Key features:
  - Removes emoji characters.
  - Fixes broken encoding artifacts from social media text.
  - Expands contractions (`don't` → `do not`, `I'm` → `I am`).
  - Converts HTML entities (`&gt;`, `&lt;`, `&amp;`) back to normal characters.
  - Normalizes slang and typos.
  - Extracts plain text from HTML with BeautifulSoup.
  - Removes punctuation and converts text to lowercase.
- Why this matters:
  - Unclean input leads to worse sentiment scores.
  - The cleaning step makes the VADER model more reliable for messy social content.

### `comment_fetcher.py`
- Fetches comments from supported URLs.
- Supports three platforms:
  - Reddit
  - YouTube
  - Instagram
- How each fetcher works:
  - `fetch_reddit_comments`: uses Reddit post JSON endpoint and `requests`.
  - `fetch_youtube_comments`: uses `youtube_comment_downloader` to load video comments.
  - `fetch_instagram_comments`: uses `instaloader` to read post captions and comments (may require login).
- The module decides platform by parsing the URL host.
- Returns a title and list of comments or an error message.

### `creator_analytics.py`
- Adds business-level analytics on top of comment sentiment.
- Accepts multiple content source URLs and manual comment groups.
- Aggregates all sentiment results across sources.
- Tracks platform-specific breakdowns for YouTube, Reddit, and other sources.
- Calculates a brand safety score and recommendation:
  - `brand_safe_percentage = (positive + neutral) / total * 100`
  - Categorizes into `excellent`, `good`, or `danger`.
- Returns a report with:
  - `creator_name`
  - `total_count`
  - `platform_breakdown`
  - `business_analysis`
  - `errors`
- Purpose: provide a higher-level “creator/business” report rather than a single comment batch.

### `main.py`
- Alternative UI using Streamlit.
- Loads `model_pickle` and contains older text cleaning logic.
- Includes Reddit and comment processing code from the prior version.
- Not directly used by the current Flask app.
- Keep this file only if you want the older Streamlit version or reference the original logic.

### `model_pickle`
- Binary file containing the pre-trained VADER sentiment model.
- Required by `sentiment_engine.py` and the sentiment analysis pipeline.
- Do not remove this file unless you replace the model with a different one.

### `requirements.txt`
- Lists Python dependencies the project needs.
- Note: the file content is partially corrupted by null bytes in the current tree.
- The effective packages are:
  - `flask`
  - `flask-cors`
  - `vaderSentiment`
  - `pandas`
  - `numpy`
  - `matplotlib`
  - `beautifulsoup4`
  - `lxml`
  - `requests`
  - `instaloader`
  - `youtube-comment-downloader`
- Use the clean package list when installing dependencies.

### `templates/index.html`
- Main homepage UI.
- Contains two modes:
  - Single post analysis
  - Creator/business analysis
- Supports:
  - Manual comment paste
  - URL-based fetch and analysis
  - Demo analysis
  - CSV upload
- Connects to frontend logic in `static/js/app.js`.

### `templates/dashboard.html`
- Result dashboard page.
- Displays:
  - sentiment counts
  - bar and pie charts
  - comment filtering by sentiment
  - export button
  - creator report when using creator analysis mode
- Uses Chart.js from CDN for charts.

### `static/js/app.js`
- Frontend behavior for the home page.
- Handles button clicks, collects input, and calls backend APIs.
- Contains logic for:
  - comment text analysis
  - URL analysis via `/api/analyze-url`
  - demo data via `/api/demo`
  - CSV import and parsing
  - creator mode input collection
  - storing session IDs in localStorage
- Important: this file is the bridge between the user interface and the Flask backend.

### `static/js/dashboard.js`
- Displays analysis data on the dashboard.
- Loads session results from the backend using the stored session ID.
- Creates charts using Chart.js.
- Renders comment lists and filters them by sentiment.
- Provides export to CSV and navigation controls.
- Also handles the creator business report UI when session type is `creator`.

### `static/css/style.css`
- Provides the app theme and layout styling.
- Implements a dark dashboard design with neon gradients.
- Styles cards, buttons, form inputs, loading spinner, and responsive layout.
- Makes the application visually appealing and user-friendly.

### Windows helper scripts
- `run.bat`: starts the Flask app using the local `.venv` Python interpreter.
- `install.bat` / `install_simple.bat`: helper scripts to install dependencies.
- `get-pip.py`: installer script for `pip` if the environment lacks it.

---

## Basic features explained

### 1. Manual sentiment analysis
- Paste comments one per line.
- The backend cleans the text and uses VADER to score sentiment.
- Results are grouped into positive, negative, and neutral.
- Useful for quick analysis of audience feedback or comment lists.

### 2. URL-based analysis
- Enter a supported content URL (YouTube, Reddit, Instagram).
- The app fetches comments automatically and analyzes them.
- Saves time compared to manual copy/paste.
- Works best when the platform is supported and comments are accessible.

### 3. Dashboard visualization
- Bar chart for counts.
- Pie chart for proportions.
- Comment filtering to inspect examples.
- Export feature to save results.

---

## Intermediate features explained

### 1. Creator/business analysis mode
- Lets you analyze multiple URLs and manual comment sources together.
- Aggregates sentiment across multiple posts.
- Provides a brand safety score and recommendation.
- Helps decide whether a creator or topic is safe for collaboration.

### 2. Text cleaning pipeline
- The cleaning logic is essential because social comments are noisy.
- Converts slang, misspellings, emojis, and HTML artifacts into cleaner text.
- This improves the model’s ability to classify sentiment accurately.

### 3. Session storage
- The backend stores analysis sessions in memory.
- This allows the dashboard to retrieve results after redirecting from the home page.
- It is a temporary storage mechanism suitable for development; production would need a real database.

---

## Advanced features explained

### 1. Platform-specific comment fetching
- The project is not just a text analyzer; it also fetches data from URLs.
- `comment_fetcher.py` contains logic for multiple social platforms.
- This is an advanced feature because it adds real-world applicability.

### 2. Business recommendation scoring
- `creator_analytics.py` turns raw sentiment into a business decision.
- It calculates a “brand safe” percentage using positive and neutral comments.
- It categorizes creator fit into three tiers: excellent, good, and risky.

### 3. Clean separation of concerns
- The project separates routing, business logic, analysis, and UI.
- This makes it easier to maintain and extend.
- Example: you can replace the sentiment model or add a new UI without changing the whole app.

---

## Important notes and suggestions

- The Flask server is currently running in development mode (`debug=True`).
- `sessions` are stored in memory, so they are lost when the server restarts.
- Instagram comment fetching may fail without login; the app handles this by asking users to paste comments manually.
- The current `requirements.txt` has encoding issues; use the package list above if installation fails.
- `main.py` is a legacy Streamlit interface and is not required to run the current Flask app.

---

## Useful extension ideas

- Add a database for persistent sessions and saved reports.
- Add user login and saved analyses per user.
- Add more platform support (TikTok, Twitter/X, Facebook).
- Add model comparison or allow switching between sentiment models.
- Improve CSV parsing for quoted values and headers.

---

## Summary
This repository is built around a Flask web app that analyzes sentiment using VADER. The core design is:

- `app.py` serves the site and API.
- `sentiment_engine.py` runs sentiment scoring.
- `text_processor.py` cleans noisy comment text.
- `comment_fetcher.py` retrieves comments from URLs.
- `creator_analytics.py` aggregates multiple sources into business metrics.
- `templates/` and `static/` build the user-facing experience.

The app is ready to run after installing dependencies, and the code is structured to allow future extensions.
