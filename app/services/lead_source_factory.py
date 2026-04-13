from app.config import settings
from app.services.mock_source import MockLeadSource
from app.services.nextdoor_source import NextdoorLeadSource


def get_lead_source():
    if settings.LEAD_SOURCE == "nextdoor":
        return NextdoorLeadSource()

    return MockLeadSource()