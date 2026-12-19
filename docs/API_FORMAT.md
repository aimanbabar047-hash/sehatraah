\# SehatRaah API Format



\## POST /navigate



Request:

```json

{ "query": "mujhe blood test karwana hai" }

```



Response:

```json

{

&#x20; "status": "ok",

&#x20; "ai": {

&#x20;   "category": "lab",

&#x20;   "explanation": "Aap ko blood test ke liye laboratory chahiye.",

&#x20;   "urgent": false,

&#x20;   "urgent\_message": null,

&#x20;   "keywords": \["blood test", "lab"],

&#x20;   "language": "roman\_ur"

&#x20; },

&#x20; "facilities": \[

&#x20;   {

&#x20;     "name": "Facility name",

&#x20;     "type": "lab",

&#x20;     "address": "Address",

&#x20;     "phone": "Phone number",

&#x20;     "services": \["service 1", "service 2"],

&#x20;     "hours": "9am - 9pm",

&#x20;     "source": "Where this info came from",

&#x20;     "verified": true

&#x20;   }

&#x20; ]

}

```



Rules:

\- category can only be: lab, clinic, hospital, pharmacy, unknown

\- language can only be: ur, roman\_ur, en

\- If a detail is not known, use null. Do not guess.



\## Error response

```json

{ "status": "error", "message": "Something went wrong" }

```



\## GET /facilities

Returns a list of facilities in the same format as above.

