"""LangChain tools service for Google Calendar and Gmail."""

import base64
from datetime import datetime, timedelta
from typing import List, Optional, Type
from email.mime.text import MIMEText

from langchain_core.tools import BaseTool
from pydantic import BaseModel, Field
from googleapiclient.discovery import build
from google.oauth2.credentials import Credentials

from .auth_service import GoogleAuthService


class CalendarToolInput(BaseModel):
    """Input schema for calendar event creation."""
    title: str = Field(..., description="Title of the calendar event")
    start_time: str = Field(..., description="Start time in ISO format (e.g., '2024-01-15T14:30:00')")
    end_time: str = Field(..., description="End time in ISO format (e.g., '2024-01-15T14:30:00')")
    attendees: Optional[List[str]] = Field(None, description="List of attendee email addresses")
    description: Optional[str] = Field(None, description="Description of the event")
    location: Optional[str] = Field(None, description="Location of the event")


class AvailabilityToolInput(BaseModel):
    """Input schema for availability checking."""
    start_time: str = Field(..., description="Start time in ISO format (e.g., '2024-01-15T14:30:00')")
    end_time: str = Field(..., description="End time in ISO format (e.g., '2024-01-15T14:30:00')")
    attendees: Optional[List[str]] = Field(None, description="List of attendee email addresses to check availability for")


class ListMeetingsToolInput(BaseModel):
    """Input schema for listing meetings on a specific date."""
    date: str = Field(..., description="Date in YYYY-MM-DD format (e.g., '2024-01-15')")


class GmailToolInput(BaseModel):
    """Input schema for sending emails."""
    to: str = Field(..., description="Recipient email address")
    subject: str = Field(..., description="Email subject")
    body: str = Field(..., description="Email body content")


class GoogleCalendarTool(BaseTool):
    """Tool for creating calendar events with smart timezone handling."""
    
    name: str = "create_calendar_event"
    description: str = """Use this tool ONLY when the user explicitly wants to CREATE or SCHEDULE a new meeting/event.
    This tool creates new calendar events. Do NOT use this for checking availability or listing existing meetings.
    Required input: title, start_time, end_time. Optional: attendees, description, location.
    Example use cases: "Schedule a meeting", "Create an event", "Book a time slot"."""
    args_schema: Type[BaseModel] = CalendarToolInput
    
    def _get_user_timezone(self, service):
        """Get the user's primary calendar timezone dynamically."""
        try:
            calendar = service.calendarList().get(calendarId='primary').execute()
            user_tz = calendar.get('timeZone', 'UTC')
            print(f"DEBUG: Detected user calendar timezone: {user_tz}")
            return user_tz
        except Exception as e:
            print(f"DEBUG: Failed to get user timezone, using UTC: {e}")
            return 'UTC'
    
    def _run(self, **kwargs) -> str:
        """Create a calendar event with smart timezone detection."""
        try:
            auth_service = GoogleAuthService()
            creds = auth_service.load_credentials()
            if not creds:
                return "Please authenticate with Google first by visiting /api/v1/auth/init"
            
            service = build('calendar', 'v3', credentials=creds)
            
            # Get user's actual timezone from their Google Calendar
            user_timezone = self._get_user_timezone(service)
            
            # Create the event with the user's actual timezone
            event = {
                'summary': kwargs['title'],
                'start': {
                    'dateTime': kwargs['start_time'],
                    'timeZone': user_timezone,
                },
                'end': {
                    'dateTime': kwargs['end_time'],
                    'timeZone': user_timezone,
                }
            }
            
            if kwargs.get('attendees'):
                event['attendees'] = [{'email': email} for email in kwargs['attendees']]
            if kwargs.get('description'):
                event['description'] = kwargs['description']
            if kwargs.get('location'):
                event['location'] = kwargs['location']
            
            result = service.events().insert(calendarId='primary', body=event).execute()
            
            event_id = result.get('id', '')
            html_link = result.get('htmlLink', 'N/A')
            
            return f"Calendar event created successfully! Event ID: {event_id}, Link: {html_link}"
            
        except Exception as e:
            return f"Error creating calendar event: {str(e)}"


class ListMeetingsTool(BaseTool):
    """Tool for listing all meetings on a specific date."""
    
    name: str = "list_meetings"
    description: str = """Use this tool ONLY when the user wants to SEE or LIST their existing meetings/events for a specific date.
    This tool shows all meetings already scheduled on a given date. Do NOT use this for creating new events or checking availability.
    Required input: date in YYYY-MM-DD format.
    Example use cases: "What are my meetings today?", "Show me my schedule for tomorrow", "List all events on Friday"."""
    args_schema: Type[BaseModel] = ListMeetingsToolInput
    
    def _get_user_timezone(self, service):
        """Get the user's primary calendar timezone dynamically."""
        try:
            calendar = service.calendarList().get(calendarId='primary').execute()
            user_tz = calendar.get('timeZone', 'UTC')
            print(f"DEBUG: Detected user calendar timezone: {user_tz}")
            return user_tz
        except Exception as e:
            print(f"DEBUG: Failed to get user timezone, using UTC: {e}")
            return 'UTC'
    
    def _run(self, **kwargs) -> str:
        """List all meetings on a specific date."""
        try:
            auth_service = GoogleAuthService()
            creds = auth_service.load_credentials()
            if not creds:
                return "Please authenticate with Google first by visiting /api/v1/auth/init"
            
            service = build('calendar', 'v3', credentials=creds)
            
            # Get user's actual timezone from their Google Calendar
            user_timezone = self._get_user_timezone(service)
            
            # Parse the date and create time range for the entire day
            date_str = kwargs['date']
            start_datetime = f"{date_str}T00:00:00"
            end_datetime = f"{date_str}T23:59:59"
            
            # Add timezone information
            import pytz
            user_tz = pytz.timezone(user_timezone)
            start_dt = user_tz.localize(datetime.fromisoformat(start_datetime))
            end_dt = user_tz.localize(datetime.fromisoformat(end_datetime))
            
            # Convert to RFC3339 format
            start_rfc3339 = start_dt.isoformat()
            end_rfc3339 = end_dt.isoformat()
            
            print(f"DEBUG: Listing meetings from {start_rfc3339} to {end_rfc3339}")
            
            # Get all events for the date
            events_result = service.events().list(
                calendarId='primary',
                timeMin=start_rfc3339,
                timeMax=end_rfc3339,
                singleEvents=True,
                orderBy='startTime'
            ).execute()
            
            events = events_result.get('items', [])
            print(f"DEBUG: Found {len(events)} events for {date_str}")
            
            if not events:
                return f"📅 No meetings scheduled for {date_str} ({user_timezone})"
            
            # Format the events list
            events_list = []
            for event in events:
                event_start = event['start'].get('dateTime', event['start'].get('date'))
                event_end = event['end'].get('dateTime', event['end'].get('date'))
                
                # Convert to datetime if needed
                if isinstance(event_start, str):
                    event_start = datetime.fromisoformat(event_start.replace('Z', '+00:00'))
                if isinstance(event_end, str):
                    event_end = datetime.fromisoformat(event_end.replace('Z', '+00:00'))
                
                # Format time in user's timezone
                start_str = event_start.strftime('%I:%M %p')
                end_str = event_end.strftime('%I:%M %p')
                
                event_summary = event.get('summary', 'No title')
                attendees = event.get('attendees', [])
                attendee_emails = [att.get('email', '') for att in attendees if att.get('email')]
                
                event_info = f"• {start_str} - {end_str}: {event_summary}"
                if attendee_emails:
                    event_info += f" (with: {', '.join(attendee_emails)})"
                
                events_list.append(event_info)
            
            return f"📅 Meetings scheduled for {date_str} ({user_timezone}):\n" + "\n".join(events_list)
            
        except Exception as e:
            print(f"DEBUG: List meetings error: {str(e)}")
            return f"Error listing meetings: {str(e)}"


class GmailTool(BaseTool):
    """Tool for sending emails."""
    
    name: str = "send_email"
    description: str = """Use this tool ONLY when the user wants to SEND an email.
    This tool sends emails via Gmail. Do NOT use this for calendar operations.
    Required input: to (recipient), subject, and body.
    Example use cases: "Send an email", "Email someone", "Write to"."""
    args_schema: Type[BaseModel] = GmailToolInput
    
    def _run(self, **kwargs) -> str:
        """Send an email."""
        try:
            auth_service = GoogleAuthService()
            creds = auth_service.load_credentials()
            if not creds:
                return "Please authenticate with Google first by visiting /api/v1/auth/init"
            
            service = build('gmail', 'v1', credentials=creds)
            
            # Create the email message in proper MIME format
            message = MIMEText(kwargs['body'])
            message['to'] = kwargs['to']
            message['subject'] = kwargs['subject']
            
            # Convert to RFC822 format string
            raw_message = base64.urlsafe_b64encode(message.as_bytes()).decode('utf-8')
            
            # Send the email using the raw message
            result = service.users().messages().send(userId='me', body={'raw': raw_message}).execute()
            
            return f"Email sent successfully! Message ID: {result.get('id', 'N/A')}"
            
        except Exception as e:
            return f"Error sending email: {str(e)}"


class AvailabilityTool(BaseTool):
    """Tool for checking calendar availability with intelligent timezone handling."""
    
    name: str = "check_availability"
    description: str = """Use this tool ONLY when the user wants to CHECK if they are AVAILABLE during a specific time slot.
    This tool checks for conflicts in existing calendar events. Do NOT use this for creating events or listing meetings.
    Required input: start_time and end_time in ISO format.
    Example use cases: "Am I free at 2 PM?", "Check if I'm available", "Is this time slot open?"."""
    args_schema: Type[BaseModel] = AvailabilityToolInput
    
    def _get_user_timezone(self, service):
        """Get the user's primary calendar timezone dynamically."""
        try:
            calendar = service.calendarList().get(calendarId='primary').execute()
            user_tz = calendar.get('timeZone', 'UTC')
            print(f"DEBUG: Detected user calendar timezone: {user_tz}")
            return user_tz
        except Exception as e:
            print(f"DEBUG: Failed to get user timezone, using UTC: {e}")
            return 'UTC'
    
    def _run(self, **kwargs) -> str:
        """Check availability with smart timezone detection."""
        try:
            auth_service = GoogleAuthService()
            creds = auth_service.load_credentials()
            if not creds:
                return "Please authenticate with Google first by visiting /api/v1/auth/init"
            
            service = build('calendar', 'v3', credentials=creds)
            
            # Get user's actual timezone from their Google Calendar
            user_timezone = self._get_user_timezone(service)
            
            # Parse the input times and add proper timezone information
            from datetime import datetime
            import pytz
            
            # Parse the datetime strings
            start_dt = datetime.fromisoformat(kwargs['start_time'].replace('Z', '+00:00'))
            end_dt = datetime.fromisoformat(kwargs['end_time'].replace('Z', '+00:00'))
            
            # Add the user's detected timezone to the datetime objects
            user_tz = pytz.timezone(user_timezone)
            start_dt = user_tz.localize(start_dt)
            end_dt = user_tz.localize(end_dt)
            
            # Convert to RFC3339 format with timezone for Google Calendar API
            start_rfc3339 = start_dt.isoformat()
            end_rfc3339 = end_dt.isoformat()
            
            print(f"DEBUG: Checking availability from {start_rfc3339} to {end_rfc3339}")
            
            # Get actual events from the calendar (not freebusy)
            events_result = service.events().list(
                calendarId='primary',
                timeMin=start_rfc3339,
                timeMax=end_rfc3339,
                singleEvents=True,
                orderBy='startTime'
            ).execute()
            
            events = events_result.get('items', [])
            print(f"DEBUG: Found {len(events)} events in the time range")
            
            if not events:
                return f"✅ Available! No conflicts found for {start_dt.strftime('%Y-%m-%d %H:%M')} to {end_dt.strftime('%H:%M')} ({user_timezone})"
            
            # Check for conflicts and provide detailed information
            conflicts = []
            for event in events:
                event_start = event['start'].get('dateTime', event['start'].get('date'))
                event_end = event['end'].get('dateTime', event['end'].get('date'))
                
                # Convert to datetime if needed
                if isinstance(event_start, str):
                    event_start = datetime.fromisoformat(event_start.replace('Z', '+00:00'))
                if isinstance(event_end, str):
                    event_end = datetime.fromisoformat(event_end.replace('Z', '+00:00'))
                
                # Check for overlap
                if event_start < end_dt and event_end > start_dt:
                    conflicts.append({
                        'summary': event.get('summary', 'No title'),
                        'start': event_start,
                        'end': event_end
                    })
            
            if not conflicts:
                return f"✅ Available! No conflicts found for {start_dt.strftime('%Y-%m-%d %H:%M')} to {end_dt.strftime('%H:%M')} ({user_timezone})"
            
            # Format conflict information with user's actual timezone and real event names
            conflict_details = []
            for conflict in conflicts:
                start_str = conflict['start'].strftime('%I:%M %p')  # 12-hour format
                end_str = conflict['end'].strftime('%I:%M %p')
                conflict_details.append(f"• {conflict['summary']} ({start_str}-{end_str})")
            
            return f"❌ Not available! Conflicts found in your {user_timezone} timezone:\n" + "\n".join(conflict_details)
            
        except Exception as e:
            print(f"DEBUG: Availability check error: {str(e)}")
            return f"Error checking availability: {str(e)}"


class ToolsService:
    """Service for managing tools with proper Pydantic models."""
    
    def get_tools(self):
        """Get all available tools with proper schemas."""
        return [
            GoogleCalendarTool(),
            ListMeetingsTool(),
            AvailabilityTool(),
            GmailTool()
        ]