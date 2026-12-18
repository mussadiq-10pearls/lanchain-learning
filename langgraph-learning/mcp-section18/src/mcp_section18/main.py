from mcp.server.mcpserver import MCPServer

mcp = MCPServer("Employee Server")

employees = [
    {"id": 1, "name": "Mussadiq", "department": "IT"},
    {"id": 2, "name": "Mussadiq-2", "department": "IT"},
    {"id": 3, "name": "Mussadiq-3", "department": "IT"},
]


@mcp.tool()
def list_employees():
    """return all employees"""
    return employees


@mcp.tool()
def get_employee(employee_id: int) -> dict:
    """Find an employee by ID."""
    for employee in employees:
        if employee["id"] == employee_id:
            return employee

    return {"error": "Employee not found"}


@mcp.resource("employees://directory")
def employee_directory() -> str:
    """Provide the employee directory."""
    return str(employees)


@mcp.prompt()
def summarize_employee(employee_id: int) -> str:
    """Generate a prompt to summarize an employee."""
    return f"Summarize the profile of employee ID {employee_id}."


if __name__ == "__main__":
    mcp.run(transport="stdio")
