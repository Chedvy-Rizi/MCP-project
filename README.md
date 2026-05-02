# 🌦️ Weather Israel - MCP Server

## 📌 Overview
A custom Model Context Protocol (MCP) server that empowers AI agents to retrieve real-time weather forecasts for cities in Israel. 

Unlike standard API-based weather tools, this project demonstrates advanced agentic behavior by using **Playwright**. The AI autonomously opens a browser, navigates a Hebrew weather website, interacts with the UI (typing, clicking dropdowns), and extracts the relevant forecast data using RAG (Retrieval-Augmented Generation) concepts.

## 🎯 Features & Tools
The server exposes four specialized tools to the LLM:
1. `open_weather_forecast_israel`: Initializes the Chromium browser and navigates to the forecasting website.
2. `enter_weather_forecast_city_israel`: Translates the requested city to Hebrew and inputs it into the site's search field.
3. `select_weather_forecast_city_israel`: Interacts with the autocomplete UI to select the correct city from the dropdown list.
4. `extract_weather_forecast_data`: Scrapes, cleans, and extracts the visible textual data from the page, returning it to the LLM for processing and summarization.

## 🛠️ Tech Stack
* **Python**
* **MCP SDK** (FastMCP framework)
* **Playwright** (Async API for browser automation)

## 🚀 Getting Started

### Prerequisites
Make sure you have `uv` installed for dependency management.

### Installation
1. Clone this repository to your local machine.
2. Install the required dependencies:
```bash
uv sync
```
3. Install the Playwright Chromium browser:
```bash
 uv run playwright install chromium
```

### 🔑 Environment Setup
This project uses Anthropic's Claude as the reasoning agent. You will need an Anthropic API key to run the host successfully.

1. Create a `.env` file in the root directory of the project.
2. Add your API key to the file like this:
```env
ANTHROPIC_API_KEY=your_api_key_here
```

### Running the Project
To start the chat host and interact with the MCP server via the terminal, run:
```bash
uv run host.py
```

## 💬 Example Queries
Once the terminal chat is running, try asking the agent:

* "What is the weather forecast for Jerusalem today?"

* "Show me the 7-day forecast for Tel Aviv."

* "Is it going to rain in Haifa this week?"

Watch as the agent opens the browser, performs the search, reads the data, and provides you with a formatted, human-readable forecast!
