# Pixela Habit Tracker

A simple command-line interface (CLI) tool to track coding habits using the Pixela API. Add, update, delete, and retrieve pixel data for your habit graph.

## Installation

1. Clone the repository:

   git clone https://github.com/ariannamalagon/pixela_habit_tracker.git
   cd pixela_habit_tracker

2. Create a virtual environment and activate it:

   python -m venv venv
   venv\Scripts\activate  # On Windows

3. Install dependencies:

   pip install -r requirements.txt

4. Create a .env file in the project root with your Pixela credentials:

   ```
   PIXELA_USERNAME=your_username
   PIXELA_TOKEN=your_token
   PIXELA_GRAPH_ID=your_graph_id
   ```
   -- Get these from your Pixela account.

## Usage

Run the script:

```
python main.py
```

Follow the CLI menu to:

- Add a pixel (enter date and minutes).
- Update an existing pixel.
- Delete a pixel.
- Get pixel info.
- Exit.

## Features

- Input validation for dates and quantities.
- Retry logic for API requests (handles Pixela's random rejections).
- Error handling for interruptions.
- Modular code with functions in pixela_utils.py.

## Requirements

- Python 3.x
- Pixela account (free tier available, but supporter recommended for reliability)