from rest_framework.views import APIView
from rest_framework.response import Response
from django.http import HttpResponse
from icalendar import Calendar, Event
from datetime import datetime, timedelta
from apps.applications.models import Application
from apps.journal.models import JournalEntry


class CalendarFeedView(APIView):
    """Generate iCal feed of deadlines and interviews."""

    def get(self, request):
        cal = Calendar()
        cal.add('prodid', '-//InternFlow//Calendar//EN')
        cal.add('version', '2.0')
        cal.add('calscale', 'GREGORIAN')

        user_id = request.user.id

        # Add application deadlines
        apps = Application.objects.filter(user_id=user_id, deadline__isnull=False)
        for app in apps:
            event = Event()
            event.add('summary', f"Deadline: {app.role_title} at {app.company_name}")
            event.add('dtstart', app.deadline)
            event.add('dtend', app.deadline)
            event.add('description', f"Application deadline for {app.role_title} at {app.company_name}")
            event.add('uid', f"app-deadline-{app.id}@internflow")
            cal.add_component(event)

        # Add interview dates
        entries = JournalEntry.objects.filter(user_id=user_id, date__isnull=False)
        for entry in entries:
            event = Event()
            event.add('summary', f"Interview: {entry.round_type} (Round {entry.round_number})")
            event.add('dtstart', entry.date)
            duration = entry.duration_minutes or 60
            event.add('dtend', entry.date + timedelta(minutes=duration))
            event.add('description', entry.notes[:500] if entry.notes else '')
            event.add('uid', f"interview-{entry.id}@internflow")
            cal.add_component(event)

        response = HttpResponse(cal.to_ical(), content_type='text/calendar')
        response['Content-Disposition'] = 'attachment; filename="internflow.ics"'
        return response


class CalendarEventsView(APIView):
    """Get calendar events as JSON for the frontend calendar view."""

    def get(self, request):
        user_id = request.user.id
        events = []

        # Deadlines
        apps = Application.objects.filter(user_id=user_id, deadline__isnull=False)
        for app in apps:
            events.append({
                'id': f"deadline-{app.id}",
                'title': f"Deadline: {app.role_title}",
                'start': app.deadline.isoformat(),
                'type': 'deadline',
                'company': app.company_name,
                'color': '#ef4444',
            })

        # Interviews
        entries = JournalEntry.objects.filter(user_id=user_id, date__isnull=False)
        for entry in entries:
            events.append({
                'id': f"interview-{entry.id}",
                'title': f"{entry.round_type} Interview",
                'start': entry.date.isoformat(),
                'duration': entry.duration_minutes or 60,
                'type': 'interview',
                'color': '#3b82f6',
            })

        return Response(events)
