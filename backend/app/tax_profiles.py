from __future__ import annotations

# Offline approximation dataset ported from backend_old TS implementation.
NY_TAX_PROFILES = [
  {
    "city": "Manhattan",
    "county": "New York",
    "latitude": 40.7831,
    "longitude": -73.9712,
    "stateRate": 0.04,
    "countyRate": 0.045,
    "cityRate": 0,
    "specialRates": 0.00375,
    "notes": "NYC composite ~8.875%"
  },
  {
    "city": "Brooklyn",
    "county": "Kings",
    "latitude": 40.6782,
    "longitude": -73.9442,
    "stateRate": 0.04,
    "countyRate": 0.045,
    "cityRate": 0,
    "specialRates": 0.00375
  },
  {
    "city": "Queens",
    "county": "Queens",
    "latitude": 40.7282,
    "longitude": -73.7949,
    "stateRate": 0.04,
    "countyRate": 0.045,
    "cityRate": 0,
    "specialRates": 0.00375
  },
  {
    "city": "Bronx",
    "county": "Bronx",
    "latitude": 40.8448,
    "longitude": -73.8648,
    "stateRate": 0.04,
    "countyRate": 0.045,
    "cityRate": 0,
    "specialRates": 0.00375
  },
  {
    "city": "Staten Island",
    "county": "Richmond",
    "latitude": 40.5795,
    "longitude": -74.1502,
    "stateRate": 0.04,
    "countyRate": 0.045,
    "cityRate": 0,
    "specialRates": 0.00375
  },
  {
    "city": "Yonkers",
    "county": "Westchester",
    "latitude": 40.9312,
    "longitude": -73.8988,
    "stateRate": 0.04,
    "countyRate": 0.04,
    "cityRate": 0,
    "specialRates": 0.00375
  },
  {
    "city": "White Plains",
    "county": "Westchester",
    "latitude": 41.033,
    "longitude": -73.7629,
    "stateRate": 0.04,
    "countyRate": 0.04,
    "cityRate": 0,
    "specialRates": 0.00375
  },
  {
    "city": "New Rochelle",
    "county": "Westchester",
    "latitude": 40.9115,
    "longitude": -73.7824,
    "stateRate": 0.04,
    "countyRate": 0.04,
    "cityRate": 0,
    "specialRates": 0.00375
  },
  {
    "city": "Hempstead",
    "county": "Nassau",
    "latitude": 40.7062,
    "longitude": -73.6187,
    "stateRate": 0.04,
    "countyRate": 0.0425,
    "cityRate": 0,
    "specialRates": 0.00375
  },
  {
    "city": "Mineola",
    "county": "Nassau",
    "latitude": 40.7493,
    "longitude": -73.6407,
    "stateRate": 0.04,
    "countyRate": 0.0425,
    "cityRate": 0,
    "specialRates": 0.00375
  },
  {
    "city": "Huntington",
    "county": "Suffolk",
    "latitude": 40.8682,
    "longitude": -73.4257,
    "stateRate": 0.04,
    "countyRate": 0.0425,
    "cityRate": 0,
    "specialRates": 0.00375
  },
  {
    "city": "Islip",
    "county": "Suffolk",
    "latitude": 40.7304,
    "longitude": -73.2109,
    "stateRate": 0.04,
    "countyRate": 0.0425,
    "cityRate": 0,
    "specialRates": 0.00375
  },
  {
    "city": "Riverhead",
    "county": "Suffolk",
    "latitude": 40.917,
    "longitude": -72.662,
    "stateRate": 0.04,
    "countyRate": 0.0425,
    "cityRate": 0,
    "specialRates": 0.00375
  },
  {
    "city": "Poughkeepsie",
    "county": "Dutchess",
    "latitude": 41.7004,
    "longitude": -73.921,
    "stateRate": 0.04,
    "countyRate": 0.04,
    "cityRate": 0,
    "specialRates": 0.00125
  },
  {
    "city": "Newburgh",
    "county": "Orange",
    "latitude": 41.5034,
    "longitude": -74.0104,
    "stateRate": 0.04,
    "countyRate": 0.04,
    "cityRate": 0,
    "specialRates": 0.00125
  },
  {
    "city": "Middletown",
    "county": "Orange",
    "latitude": 41.4459,
    "longitude": -74.4229,
    "stateRate": 0.04,
    "countyRate": 0.04,
    "cityRate": 0,
    "specialRates": 0.00125
  },
  {
    "city": "Kingston",
    "county": "Ulster",
    "latitude": 41.927,
    "longitude": -73.9974,
    "stateRate": 0.04,
    "countyRate": 0.04,
    "cityRate": 0,
    "specialRates": 0
  },
  {
    "city": "Monticello",
    "county": "Sullivan",
    "latitude": 41.6557,
    "longitude": -74.6893,
    "stateRate": 0.04,
    "countyRate": 0.04,
    "cityRate": 0,
    "specialRates": 0
  },
  {
    "city": "Albany",
    "county": "Albany",
    "latitude": 42.6526,
    "longitude": -73.7562,
    "stateRate": 0.04,
    "countyRate": 0.04,
    "cityRate": 0,
    "specialRates": 0
  },
  {
    "city": "Schenectady",
    "county": "Schenectady",
    "latitude": 42.8142,
    "longitude": -73.9396,
    "stateRate": 0.04,
    "countyRate": 0.04,
    "cityRate": 0,
    "specialRates": 0
  },
  {
    "city": "Troy",
    "county": "Rensselaer",
    "latitude": 42.7284,
    "longitude": -73.6918,
    "stateRate": 0.04,
    "countyRate": 0.04,
    "cityRate": 0,
    "specialRates": 0
  },
  {
    "city": "Saratoga Springs",
    "county": "Saratoga",
    "latitude": 43.0831,
    "longitude": -73.7846,
    "stateRate": 0.04,
    "countyRate": 0.03,
    "cityRate": 0,
    "specialRates": 0
  },
  {
    "city": "Glens Falls",
    "county": "Warren",
    "latitude": 43.3095,
    "longitude": -73.644,
    "stateRate": 0.04,
    "countyRate": 0.03,
    "cityRate": 0,
    "specialRates": 0
  },
  {
    "city": "Hudson",
    "county": "Columbia",
    "latitude": 42.2529,
    "longitude": -73.7909,
    "stateRate": 0.04,
    "countyRate": 0.04,
    "cityRate": 0,
    "specialRates": 0
  },
  {
    "city": "Catskill",
    "county": "Greene",
    "latitude": 42.2173,
    "longitude": -73.8646,
    "stateRate": 0.04,
    "countyRate": 0.04,
    "cityRate": 0,
    "specialRates": 0
  },
  {
    "city": "Binghamton",
    "county": "Broome",
    "latitude": 42.0987,
    "longitude": -75.918,
    "stateRate": 0.04,
    "countyRate": 0.04,
    "cityRate": 0,
    "specialRates": 0
  },
  {
    "city": "Ithaca",
    "county": "Tompkins",
    "latitude": 42.4439,
    "longitude": -76.5019,
    "stateRate": 0.04,
    "countyRate": 0.04,
    "cityRate": 0,
    "specialRates": 0
  },
  {
    "city": "Elmira",
    "county": "Chemung",
    "latitude": 42.0898,
    "longitude": -76.8077,
    "stateRate": 0.04,
    "countyRate": 0.04,
    "cityRate": 0,
    "specialRates": 0
  },
  {
    "city": "Oneonta",
    "county": "Otsego",
    "latitude": 42.4529,
    "longitude": -75.0638,
    "stateRate": 0.04,
    "countyRate": 0.04,
    "cityRate": 0,
    "specialRates": 0
  },
  {
    "city": "Utica",
    "county": "Oneida",
    "latitude": 43.1009,
    "longitude": -75.2327,
    "stateRate": 0.04,
    "countyRate": 0.0475,
    "cityRate": 0,
    "specialRates": 0
  },
  {
    "city": "Rome",
    "county": "Oneida",
    "latitude": 43.2128,
    "longitude": -75.4557,
    "stateRate": 0.04,
    "countyRate": 0.0475,
    "cityRate": 0,
    "specialRates": 0
  },
  {
    "city": "Syracuse",
    "county": "Onondaga",
    "latitude": 43.0481,
    "longitude": -76.1474,
    "stateRate": 0.04,
    "countyRate": 0.04,
    "cityRate": 0,
    "specialRates": 0
  },
  {
    "city": "Auburn",
    "county": "Cayuga",
    "latitude": 42.9317,
    "longitude": -76.5661,
    "stateRate": 0.04,
    "countyRate": 0.04,
    "cityRate": 0,
    "specialRates": 0
  },
  {
    "city": "Watertown",
    "county": "Jefferson",
    "latitude": 43.9748,
    "longitude": -75.9108,
    "stateRate": 0.04,
    "countyRate": 0.04,
    "cityRate": 0,
    "specialRates": 0
  },
  {
    "city": "Plattsburgh",
    "county": "Clinton",
    "latitude": 44.6995,
    "longitude": -73.4529,
    "stateRate": 0.04,
    "countyRate": 0.04,
    "cityRate": 0,
    "specialRates": 0
  },
  {
    "city": "Malone",
    "county": "Franklin",
    "latitude": 44.8487,
    "longitude": -74.2949,
    "stateRate": 0.04,
    "countyRate": 0.04,
    "cityRate": 0,
    "specialRates": 0
  },
  {
    "city": "Lake Placid",
    "county": "Essex",
    "latitude": 44.2795,
    "longitude": -73.9799,
    "stateRate": 0.04,
    "countyRate": 0.04,
    "cityRate": 0,
    "specialRates": 0
  },
  {
    "city": "Ogdensburg",
    "county": "St. Lawrence",
    "latitude": 44.6942,
    "longitude": -75.486,
    "stateRate": 0.04,
    "countyRate": 0.04,
    "cityRate": 0,
    "specialRates": 0
  },
  {
    "city": "Rochester",
    "county": "Monroe",
    "latitude": 43.1566,
    "longitude": -77.6088,
    "stateRate": 0.04,
    "countyRate": 0.04,
    "cityRate": 0,
    "specialRates": 0
  },
  {
    "city": "Canandaigua",
    "county": "Ontario",
    "latitude": 42.8875,
    "longitude": -77.281,
    "stateRate": 0.04,
    "countyRate": 0.035,
    "cityRate": 0,
    "specialRates": 0
  },
  {
    "city": "Geneva",
    "county": "Ontario",
    "latitude": 42.8689,
    "longitude": -76.985,
    "stateRate": 0.04,
    "countyRate": 0.035,
    "cityRate": 0,
    "specialRates": 0
  },
  {
    "city": "Batavia",
    "county": "Genesee",
    "latitude": 42.9981,
    "longitude": -78.1875,
    "stateRate": 0.04,
    "countyRate": 0.04,
    "cityRate": 0,
    "specialRates": 0
  },
  {
    "city": "Buffalo",
    "county": "Erie",
    "latitude": 42.8864,
    "longitude": -78.8784,
    "stateRate": 0.04,
    "countyRate": 0.0475,
    "cityRate": 0,
    "specialRates": 0
  },
  {
    "city": "Cheektowaga",
    "county": "Erie",
    "latitude": 42.9034,
    "longitude": -78.7548,
    "stateRate": 0.04,
    "countyRate": 0.0475,
    "cityRate": 0,
    "specialRates": 0
  },
  {
    "city": "Niagara Falls",
    "county": "Niagara",
    "latitude": 43.0962,
    "longitude": -79.0377,
    "stateRate": 0.04,
    "countyRate": 0.04,
    "cityRate": 0,
    "specialRates": 0
  },
  {
    "city": "Jamestown",
    "county": "Chautauqua",
    "latitude": 42.097,
    "longitude": -79.2353,
    "stateRate": 0.04,
    "countyRate": 0.04,
    "cityRate": 0,
    "specialRates": 0
  },
  {
    "city": "Olean",
    "county": "Cattaraugus",
    "latitude": 42.077,
    "longitude": -78.4297,
    "stateRate": 0.04,
    "countyRate": 0.04,
    "cityRate": 0,
    "specialRates": 0
  },
  {
    "city": "Corning",
    "county": "Steuben",
    "latitude": 42.1429,
    "longitude": -77.0547,
    "stateRate": 0.04,
    "countyRate": 0.04,
    "cityRate": 0,
    "specialRates": 0
  }
]
