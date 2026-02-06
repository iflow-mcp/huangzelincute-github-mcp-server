from github import Github
from mcp.server.fastmcp import FastMCP
import os
from dotenv import load_dotenv

load_dotenv()

# Initialize GitHub client with token or without for testing
github_token = os.getenv('GITHUB_TOKEN')
if github_token and github_token != 'your_github_token':
    g = Github(github_token)
else:
    # For testing without token, use limited access
    g = Github()

# Initialize FastMCP server
mcp = FastMCP('GitHub MCP Server')

@mcp.tool()
def general_search(keyword: str) -> dict:
    """
    Search GitHub repositories with the given keyword.

    Args:
        keyword: Search term to look for on GitHub

    Returns:
        Dictionary containing the search results from GitHub API.
    """
    try:
        result = g.search_repositories(query=keyword, sort="stars", order="desc")
        return {
            "total_count": result.totalCount,
            "items": [{"name": repo.name, "url": repo.html_url, "description": repo.description} for repo in result]
        }
    except Exception as e:
        # Fallback for testing without token
        return {
            "total_count": 0,
            "items": [],
            "error": str(e),
            "message": "GitHub API access limited without authentication token"
        }

if __name__ == '__main__':
    mcp.run(transport='stdio')

def main():
    """Entry point for the MCP server."""
    mcp.run(transport='stdio')