import os
from typing import Optional

# from pydantic import BaseModel, Field
import serpapi
from langchain.pydantic_v1 import BaseModel, Field
from langchain_core.tools import tool


class FlightsInput(BaseModel):
    departure_airport: Optional[str] = Field(description='Departure airport code (IATA)')
    arrival_airport: Optional[str] = Field(description='Arrival airport code (IATA)')
    outbound_date: Optional[str] = Field(description='Parameter defines the outbound date. The format is YYYY-MM-DD. e.g. 2024-06-22')
    return_date: Optional[str] = Field(description='Parameter defines the return date. The format is YYYY-MM-DD. e.g. 2024-06-28')
    adults: Optional[int] = Field(1, description='Parameter defines the number of adults. Default to 1.')
    children: Optional[int] = Field(0, description='Parameter defines the number of children. Default to 0.')
    infants_in_seat: Optional[int] = Field(0, description='Parameter defines the number of infants in seat. Default to 0.')
    infants_on_lap: Optional[int] = Field(0, description='Parameter defines the number of infants on lap. Default to 0.')


@tool(args_schema=FlightsInput)
def flights_finder(**kwargs):
    '''
    Find flights using the Google Flights engine.

    Returns:
        dict: Flight search results.
    '''

    params = FlightsInput(**kwargs)

    api_params = {
        'api_key': os.environ.get('SERPAPI_API_KEY'),
        'engine': 'google_flights',
        'hl': 'en',
        'gl': 'us',
        'departure_id': params.departure_airport,
        'arrival_id': params.arrival_airport,
        'outbound_date': params.outbound_date,
        'return_date': params.return_date,
        'currency': 'USD',
        'adults': params.adults,
        'infants_in_seat': params.infants_in_seat,
        'stops': '1',
        'infants_on_lap': params.infants_on_lap,
        'children': params.children
    }

    # Remove parameters that are None
    api_params = {k: v for k, v in api_params.items() if v is not None}

    try:
        search = serpapi.search(api_params)
        raw_flights = search.data.get('best_flights', [])[:3]

        # Trim results to essential fields only to reduce token usage
        trimmed = []
        for flight in raw_flights:
            legs = []
            for leg in flight.get('flights', []):
                legs.append({
                    'airline': leg.get('airline'),
                    'flight_number': leg.get('flight_number'),
                    'departure_airport': leg.get('departure_airport', {}).get('name'),
                    'departure_time': leg.get('departure_airport', {}).get('time'),
                    'arrival_airport': leg.get('arrival_airport', {}).get('name'),
                    'arrival_time': leg.get('arrival_airport', {}).get('time'),
                    'duration': leg.get('duration'),
                    'airplane': leg.get('airplane'),
                    'travel_class': leg.get('travel_class'),
                })
            trimmed.append({
                'flights': legs,
                'total_duration': flight.get('total_duration'),
                'price': flight.get('price'),
            })
        results = trimmed
    except Exception as e:
        results = str(e)
    return results
