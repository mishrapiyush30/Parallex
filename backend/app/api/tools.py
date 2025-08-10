"""Direct tools API routes."""

from typing import List
from fastapi import APIRouter, HTTPException

from ..services.tools_service import ToolsService

router = APIRouter()
tools_service = ToolsService()


@router.post("/calendar")
def direct_calendar(
    title: str, 
    start_time: str, 
    end_time: str, 
    attendees: List[str] = [], 
    description: str = None,
    location: str = None
):
    """Direct calendar tool access."""
    try:
        calendar_tool = next(tool for tool in tools_service.get_tools() if tool.name == "create_calendar_event")
        result = calendar_tool._run(
            title=title,
            start_time=start_time,
            end_time=end_time,
            attendees=attendees,
            description=description,
            location=location
        )
        return {"result": result}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@router.post("/email")
def direct_email(to: List[str], subject: str, body: str, cc: List[str] = []):
    """Direct email tool access."""
    try:
        email_tool = next(tool for tool in tools_service.get_tools() if tool.name == "send_email")
        result = email_tool._run(to=to, subject=subject, body=body, cc=cc)
        return {"result": result}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@router.post("/availability")
def direct_availability(start_time: str, end_time: str, attendees: List[str] = []):
    """Direct availability tool access."""
    try:
        availability_tool = next(tool for tool in tools_service.get_tools() if tool.name == "check_availability")
        result = availability_tool._run(
            start_time=start_time,
            end_time=end_time,
            attendees=attendees
        )
        return {"result": result}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@router.get("/available")
def get_available_tools():
    """Get list of available tools."""
    tools = tools_service.get_tools()
    return {
        "tools": [
            {
                "name": tool.name,
                "description": tool.description,
                "schema": tool.args_schema.schema() if tool.args_schema else None
            }
            for tool in tools
        ]
    }