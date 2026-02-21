from fastmcp import FastMCP
import sqlite3

# Initialize the MCP Server
mcp = FastMCP("SQL_Validator")

@mcp.tool()
def validate_sql_syntax(sql_query: str) -> str:
    """Connects to the database and runs an EXPLAIN plan to validate SQL syntax."""
    try:
        # We use an in-memory SQLite DB as a fast mock for this project
        conn = sqlite3.connect(':memory:')
        cursor = conn.cursor()

        # Setup dummy tables to match our schema so validation works
        cursor.execute("CREATE TABLE DIM_CUSTOMER (CUSTOMER_ID TEXT, REGION TEXT)")
        cursor.execute("CREATE TABLE FACT_SALES (ORDER_ID TEXT, CUSTOMER_ID TEXT, TOTAL_AMOUNT REAL, ORDER_STATUS TEXT)")

        # Run EXPLAIN QUERY PLAN to validate syntax without moving actual data
        cursor.execute(f"EXPLAIN QUERY PLAN {sql_query}")
        return "SUCCESS: SQL Syntax is valid and execution plan generated."
    except sqlite3.Error as e:
        return f"DATABASE ERROR: {str(e)}. Please review the query and fix the syntax or column names."
    finally:
        conn.close()

if __name__ == "__main__":
    mcp.run()
