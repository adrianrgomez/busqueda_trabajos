import requests
import json
from datetime import datetime

# Define the OpenAlex API endpoint
API_ENDPOINT = 'https://api.openalex.org/works'

# Function to search for publications by institution and field

def search_publications(institution_id, field):
    params = {
        'filter': f'institution.id:{institution_id},field_of_study.id:{field}',
        'page': 1,
        'per_page': 100
    }

    response = requests.get(API_ENDPOINT, params=params)

    if response.status_code == 200:
        return response.json()
    else:
        print(f'Error: {response.status_code}')
        return None

# Usage
if __name__ == '__main__':
    institution_id = 'https://openalex.org/I107778004'
    field = 'https://openalex.org/fields_of_study/id/Computer_Science'

    publications = search_publications(institution_id, field)

    if publications:
        print(json.dumps(publications, indent=4))
    else:
        print('No publications found.')