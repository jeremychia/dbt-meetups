"""Meetup's gql2 endpoint, shared by the research scripts that read Meetup events and members."""

import json
import urllib.request

URL = "https://www.meetup.com/gql2"
HEADERS = {
    "content-type": "application/json",
    "user-agent": "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/124 Safari/537.36",
    # meetup answers calls without the web client's name with an empty 403
    "apollographql-client-name": "nextjs-web",
}


def gql_data(query, variables, timeout=30):
    """Run one gql2 query and return its data object, or {} when the answer has none."""
    body = json.dumps({"query": query, "variables": variables}).encode()
    request = urllib.request.Request(URL, body, HEADERS)
    return json.load(urllib.request.urlopen(request, timeout=timeout)).get("data") or {}
