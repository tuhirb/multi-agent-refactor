from tools.web import search_web, scrape_url
import json

TOOL_DEFINITIONS = [
    {
        "name": "search_web",
        "description": "Search the internet for current information on any topic.",
        "input_schema": {
            "type": "object",
            "properties": {
                "query": {
                    "type": "string",
                    "description": "Search query"
                }
            },
            "required": ["query"]
        }
    },
    {
        "name": "scrape_url",
        "description": "Read the full content of any webpage URL.",
        "input_schema": {
            "type": "object",
            "properties": {
                "url": {
                    "type": "string",
                    "description": "Full URL to scrape"
                }
            },
            "required": ["url"]
        }
    }
]

def execute_tool(name, inputs):
    if name == "search_web":
        return search_web(inputs["query"])
    elif name == "scrape_url":
        return scrape_url(inputs["url"])
    return {"error": f"Unknown tool: {name}"}