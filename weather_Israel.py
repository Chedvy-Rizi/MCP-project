from mcp.server.fastmcp import FastMCP
from playwright.async_api import TimeoutError as PlaywrightTimeout
from playwright.async_api import async_playwright


mcp = FastMCP("weather-Israel")

_playwright = None
_browser = None
_page = None

FORECAST_URL = "https://www.weather2day.co.il/forecast"

@mcp.tool()
async def open_weather_forecast_israel() -> str:
    """Opens the browser and navigates to the Israel weather forecast website."""
    global _playwright, _browser, _page
    
    if not _playwright:
        _playwright = await async_playwright().start()
        _browser = await _playwright.chromium.launch(headless=False)
        _page = await _browser.new_page()
        
    await _page.goto(FORECAST_URL, wait_until="domcontentloaded", timeout=30000)
    await _page.wait_for_load_state("domcontentloaded")
    
    
    return "Browser opened successfully and navigated to the weather website."

@mcp.tool()
async def enter_weather_forecast_city_israel(city_name: str) -> str:
    """
    Receives a city name and enters it into the site's search field.
    CRITICAL INSTRUCTION: The website only accepts Hebrew. You MUST translate the 'city_name' 
    argument into Hebrew BEFORE calling this tool. 
    For example, if the user asks for 'Jerusalem', you must pass 'ירושלים' as the argument.
    """
    global _page
    if not _page:
        return "Error: Browser is not open. The LLM must call the open website function first."
        
    search_input_selector = "#city_search_forecast"
    
    await _page.fill(search_input_selector, city_name)
    
    await _page.wait_for_timeout(1000) 
    
    return f"The city '{city_name}' was successfully entered into the search field."

@mcp.tool()
async def select_weather_forecast_city_israel() -> str:
    """Selects the first item in the opened dropdown list of cities."""
    global _page
    if not _page:
        return "Error: Browser is not open."
        
    first_item_selector = "#city_search_forecastautocomplete-list div:first-child"
    
    await _page.click(first_item_selector)
    
    await _page.wait_for_load_state("networkidle")
    
    return "The first city in the list was successfully selected."

@mcp.tool()
async def extract_weather_forecast_data() -> str:
    """
    Extracts all visible text from the currently open weather forecast page.
    The LLM should use this tool AFTER selecting the city to read the actual weather data.
    """
    global _page
    if not _page:
        return "Error: Browser is not open. You must navigate to the city's weather page first."
        
    try:
        await _page.wait_for_timeout(2000)
        
        page_text = await _page.evaluate("document.body.innerText")
        
        cleaned_lines = [line.strip() for line in page_text.splitlines() if line.strip()]
        cleaned_text = "\n".join(cleaned_lines)
        
        final_text = cleaned_text[:6000]
        
        return f"Weather data extracted successfully:\n{final_text}"
        
    except Exception as e:
        return f"Error extracting text from the page: {str(e)}"
    
    
def main():
    mcp.run(transport="stdio")


if __name__ == "__main__":
    main()
