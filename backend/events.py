"""Starter cultural-events API. Uses demo data until a database is configured."""

from datetime import datetime, timezone
from typing import Optional

from fastapi import APIRouter, HTTPException, Query
from pydantic import BaseModel, Field

router = APIRouter(prefix="/events", tags=["events"])


class Event(BaseModel):
    id: str
    title: str
    description: str
    city: str
    country: str
    language: str = "pt"
    starts_at: datetime
    category: str = "music"


class EventSubmission(BaseModel):
    title: str = Field(min_length=3, max_length=120)
    description: str = Field(min_length=10, max_length=3000)
    city: str = Field(min_length=2, max_length=100)
    country: str = Field(min_length=2, max_length=100)
    language: str = Field(default="pt", max_length=10)
    starts_at: datetime
    category: str = Field(default="music", max_length=40)


DEMO_EVENTS = [
    Event(
        id="sample-brazilian-music-001",
        title="Encontro de Música Brasileira",
        description="Evento demonstrativo para apresentar música e cultura brasileira.",
        city="Milano",
        country="Italia",
        language="pt",
        starts_at=datetime(2027, 6, 12, 18, tzinfo=timezone.utc),
        category="music",
    )
]


@router.get("", response_model=list[Event])
def list_events(
    city: Optional[str] = Query(default=None, max_length=100),
    country: Optional[str] = Query(default=None, max_length=100),
    language: Optional[str] = Query(default=None, max_length=10),
):
    results = DEMO_EVENTS
    if city:
        results = [event for event in results if event.city.casefold() == city.casefold()]
    if country:
        results = [event for event in results if event.country.casefold() == country.casefold()]
    if language:
        results = [event for event in results if event.language.casefold() == language.casefold()]
    return results


@router.get("/{event_id}", response_model=Event)
def get_event(event_id: str):
    for event in DEMO_EVENTS:
        if event.id == event_id:
            return event
    raise HTTPException(status_code=404, detail="Event not found")


@router.post("", response_model=Event, status_code=501)
def submit_event(submission: EventSubmission):
    # Deliberately disabled until authentication, moderation, persistence,
    # organizer verification, and anti-spam controls are implemented.
    raise HTTPException(status_code=501, detail="Event submissions are not enabled in this prototype.")
