import os
from typing import Optional

import serpapi
from langchain.pydantic_v1 import BaseModel, Field
from langchain_core.tools import tool

# from pydantic import BaseModel, Field


class HotelsInput(BaseModel):
    q: str = Field(description='Location of the hotel')
    check_in_date: str = Field(description='Check-in date. The format is YYYY-MM-DD. e.g. 2024-06-22')
    check_out_date: str = Field(description='Check-out date. The format is YYYY-MM-DD. e.g. 2024-06-28')
    sort_by: Optional[int] = Field(8, description='Parameter is used for sorting the results. Default is sort by highest rating')
    adults: Optional[int] = Field(1, description='Number of adults. Default to 1.')
    children: Optional[int] = Field(0, description='Number of children. Default to 0.')
    rooms: Optional[int] = Field(1, description='Number of rooms. Default to 1.')
    hotel_class: Optional[str] = Field(
        None, description='Parameter defines to include only certain hotel class in the results. For example- 2,3,4. DO NOT include stars or asterisks, ONLY numbers.')


@tool(args_schema=HotelsInput)
def hotels_finder(**kwargs):
    '''
    Find hotels using the Google Hotels engine.

    Returns:
        dict: Hotel search results.
    '''

    params = HotelsInput(**kwargs)

    hotel_class_sanitized = ''.join(filter(str.isdigit, params.hotel_class)) if params.hotel_class else None

    api_params = {
        'api_key': os.environ.get('SERPAPI_API_KEY'),
        'engine': 'google_hotels',
        'hl': 'en',
        'gl': 'us',
        'q': params.q,
        'check_in_date': params.check_in_date,
        'check_out_date': params.check_out_date,
        'currency': 'USD',
        'adults': params.adults,
        'children': params.children,
        'rooms': params.rooms,
        'sort_by': params.sort_by,
        'hotel_class': hotel_class_sanitized
    }

    # Remove parameters that are None
    api_params = {k: v for k, v in api_params.items() if v is not None}

    search = serpapi.search(api_params)
    results = search.data
    properties = results.get('properties', [])[:3]

    # Trim results to essential fields only to reduce token usage
    trimmed = []
    for h in properties:
        trimmed.append({
            'name': h.get('name'),
            'description': h.get('description'),
            'rate_per_night': h.get('rate_per_night', {}).get('lowest'),
            'total_rate': h.get('total_rate', {}).get('lowest'),
            'overall_rating': h.get('overall_rating'),
            'reviews': h.get('reviews'),
            'link': h.get('link'),
            'hotel_class': h.get('hotel_class'),
            'amenities': h.get('amenities', [])[:5],
        })
    return trimmed
