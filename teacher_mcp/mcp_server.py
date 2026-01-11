from fastmcp import FastMCP
mcp = FastMCP("AI teacher assistant")

if __name__ == "__main__":
    mcp.run(transport="http", port=8001)