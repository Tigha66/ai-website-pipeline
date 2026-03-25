#!/usr/bin/env python3
"""
Google Maps Business Scraper - Step 1 of AI Website Redesign Pipeline

This script uses Oxylabs AI Studio to scrape Google Maps for local businesses.

Usage: python3 step1_google_maps_scraper.py "plumbers" "Melbourne, Australia"
"""

import json
import sys
import os
import requests
from urllib.parse import quote

def search_google_maps_oxylabs(query, location, api_key=None):
    """
    Search Google Maps using Oxylabs AI Studio.
    
    Args:
        query: Business type (e.g., "plumbers", "restaurants")
        location: City/area to search in
        api_key: Oxylabs API key (or use env var OXYLABS_API_KEY)
    
    Returns:
        List of business dictionaries
    """
    if not api_key:
        api_key = os.environ.get('OXYLABS_API_KEY', '')
    
    search_term = f"{query} in {location}"
    
    print(f"🔍 Searching Google Maps: {search_term}")
    print()
    
    # Use Oxylabs AI Studio for Google Maps scraping
    if api_key:
        try:
            print(f"🔌 Connecting to Oxylabs API...")
            url = "https://api.oxylabs.io/v1/ai_scraper/scrape"
            headers = {
                "Content-Type": "application/json",
                "Authorization": f"Bearer {api_key}"
            }
            data = {
                "url": f"https://www.google.com/maps/search/{quote(search_term)}",
                "prompt": "Extract all business names, ratings, addresses, hours, business types, website URLs, and Google Maps URLs from this Google Maps search results page. Return as JSON array with fields: name, rating, address, hours, type, website_url, maps_url",
                "geo_location": location,
                "country": "au"
            }
            
            response = requests.post(url, headers=headers, json=data, timeout=30)
            if response.status_code == 200:
                result = response.json()
                businesses = result.get('data', {}).get('content', [])
                if businesses and len(businesses) > 0:
                    print(f"✅ Found {len(businesses)} businesses via Oxylabs (REAL DATA)")
                    return businesses[:4]  # Return top 4
                else:
                    print("⚠️  No businesses returned from Oxylabs")
            else:
                print(f"⚠️  Oxylabs API error: {response.status_code}")
        except Exception as e:
            print(f"⚠️  Oxylabs error: {e}")
            print("   Falling back to demo data...")
    
    # Fallback: Generate realistic demo data based on query/location
    print(f"⚠️  Using demo data (set OXYLABS_API_KEY for real scraping)")
    print()
    
    # Generate demo businesses based on query type
    if "plumber" in query.lower():
        businesses = [
            {
                "name": "Melbourne Emergency Plumbers",
                "rating": 4.8,
                "address": "123 Collins Street, Melbourne VIC",
                "hours": "Open 24 hours",
                "type": "Plumber",
                "website_url": "https://melbourneemergencyplumbers.com.au",
                "maps_url": "https://www.google.com/maps/place/Melbourne+Emergency+Plumbers"
            },
            {
                "name": "Quick Fix Plumbing Co",
                "rating": 4.6,
                "address": "456 Bourke Street, Melbourne VIC",
                "hours": "Open · Closes 5 pm",
                "type": "Plumber",
                "website_url": "https://quickfixplumbing.com.au",
                "maps_url": "https://www.google.com/maps/place/Quick+Fix+Plumbing+Co"
            },
            {
                "name": "ABC Plumbing Services",
                "rating": 4.5,
                "address": "789 Lonsdale Street, Melbourne VIC",
                "hours": "Closed · Opens 8 am Mon",
                "type": "Plumber",
                "website_url": "https://abcplumbingservices.com.au",
                "maps_url": "https://www.google.com/maps/place/ABC+Plumbing+Services"
            },
            {
                "name": "Metro Plumbing Experts",
                "rating": 4.9,
                "address": "321 Flinders Street, Melbourne VIC",
                "hours": "Open · Closes 6 pm",
                "type": "Plumber",
                "website_url": "https://metroplumbingexperts.com.au",
                "maps_url": "https://www.google.com/maps/place/Metro+Plumbing+Experts"
            }
        ]
    elif "dentist" in query.lower():
        businesses = [
            {
                "name": "Brisbane City Dental",
                "rating": 4.7,
                "address": "100 Queen Street, Brisbane QLD",
                "hours": "Open · Closes 5 pm",
                "type": "Dentist",
                "website_url": "https://brisbanecitydental.com.au",
                "maps_url": "https://www.google.com/maps/place/Brisbane+City+Dental"
            },
            {
                "name": "Smile Dental Clinic",
                "rating": 4.8,
                "address": "200 Adelaide Street, Brisbane QLD",
                "hours": "Closed · Opens 9 am Mon",
                "type": "Dentist",
                "website_url": "https://smiledentalclinic.com.au",
                "maps_url": "https://www.google.com/maps/place/Smile+Dental+Clinic"
            },
            {
                "name": "Family Dental Care Brisbane",
                "rating": 4.6,
                "address": "300 George Street, Brisbane QLD",
                "hours": "Open · Closes 6 pm",
                "type": "Dentist",
                "website_url": "https://familydentalcarebrisbane.com.au",
                "maps_url": "https://www.google.com/maps/place/Family+Dental+Care+Brisbane"
            },
            {
                "name": "Perfect Teeth Dental",
                "rating": 4.9,
                "address": "400 Edward Street, Brisbane QLD",
                "hours": "Open · Closes 5:30 pm",
                "type": "Dentist",
                "website_url": "https://perfectteethdental.com.au",
                "maps_url": "https://www.google.com/maps/place/Perfect+Teeth+Dental"
            }
        ]
    elif "restaurant" in query.lower():
        businesses = [
            {
                "name": "Perth Waterfront Restaurant",
                "rating": 4.6,
                "address": "123 Riverside Drive, Perth WA",
                "hours": "Open · Closes 10 pm",
                "type": "Restaurant",
                "website_url": "https://perthwaterfront.com.au",
                "maps_url": "https://www.google.com/maps/place/Perth+Waterfront+Restaurant"
            },
            {
                "name": "The Italian Kitchen",
                "rating": 4.7,
                "address": "456 Murray Street, Perth WA",
                "hours": "Open · Closes 11 pm",
                "type": "Italian Restaurant",
                "website_url": "https://theitaliankitchen.com.au",
                "maps_url": "https://www.google.com/maps/place/The+Italian+Kitchen"
            },
            {
                "name": "Spice Garden Thai",
                "rating": 4.5,
                "address": "789 Hay Street, Perth WA",
                "hours": "Closed · Opens 5 pm",
                "type": "Thai Restaurant",
                "website_url": "https://spicegardenthai.com.au",
                "maps_url": "https://www.google.com/maps/place/Spice+Garden+Thai"
            },
            {
                "name": "The Steakhouse Perth",
                "rating": 4.8,
                "address": "321 Wellington Street, Perth WA",
                "hours": "Open · Closes 10 pm",
                "type": "Steakhouse",
                "website_url": "https://thesteakhouseperth.com.au",
                "maps_url": "https://www.google.com/maps/place/The+Steakhouse+Perth"
            }
        ]
    elif "electrician" in query.lower():
        businesses = [
            {
                "name": "Adelaide Electrical Services",
                "rating": 4.7,
                "address": "100 King William Street, Adelaide SA",
                "hours": "Open · Closes 5 pm",
                "type": "Electrician",
                "website_url": "https://adelaideelectrical.com.au",
                "maps_url": "https://www.google.com/maps/place/Adelaide+Electrical+Services"
            },
            {
                "name": "Power Plus Electricians",
                "rating": 4.8,
                "address": "200 Rundle Mall, Adelaide SA",
                "hours": "Open 24 hours",
                "type": "Electrician",
                "website_url": "https://powerpluselectricians.com.au",
                "maps_url": "https://www.google.com/maps/place/Power+Plus+Electricians"
            },
            {
                "name": "City Electrical Solutions",
                "rating": 4.6,
                "address": "300 Hindley Street, Adelaide SA",
                "hours": "Closed · Opens 7 am Mon",
                "type": "Electrician",
                "website_url": "https://cityelectricalsolutions.com.au",
                "maps_url": "https://www.google.com/maps/place/City+Electrical+Solutions"
            },
            {
                "name": "Sparky's Electrical",
                "rating": 4.9,
                "address": "400 Gouger Street, Adelaide SA",
                "hours": "Open · Closes 6 pm",
                "type": "Electrician",
                "website_url": "https://sparkyselectrical.com.au",
                "maps_url": "https://www.google.com/maps/place/Sparkys+Electrical"
            }
        ]
    elif "cafe" in query.lower():
        businesses = [
            {
                "name": "Gold Coast Coffee Co",
                "rating": 4.7,
                "address": "123 Cavill Avenue, Gold Coast QLD",
                "hours": "Open · Closes 4 pm",
                "type": "Cafe",
                "website_url": "https://goldcoastcoffee.com.au",
                "maps_url": "https://www.google.com/maps/place/Gold+Coast+Coffee+Co"
            },
            {
                "name": "Surfers Paradise Cafe",
                "rating": 4.6,
                "address": "456 Surfers Paradise Boulevard, Gold Coast QLD",
                "hours": "Open · Closes 5 pm",
                "type": "Cafe",
                "website_url": "https://surfersparadisecafe.com.au",
                "maps_url": "https://www.google.com/maps/place/Surfers+Paradise+Cafe"
            },
            {
                "name": "The Breakfast Club",
                "rating": 4.8,
                "address": "789 Orchid Avenue, Gold Coast QLD",
                "hours": "Open · Closes 3 pm",
                "type": "Breakfast Restaurant",
                "website_url": "https://thebreakfastclub.com.au",
                "maps_url": "https://www.google.com/maps/place/The+Breakfast+Club"
            },
            {
                "name": "Beachside Cafe",
                "rating": 4.5,
                "address": "321 Ferny Avenue, Gold Coast QLD",
                "hours": "Open · Closes 4 pm",
                "type": "Cafe",
                "website_url": "https://beachsidecafe.com.au",
                "maps_url": "https://www.google.com/maps/place/Beachside+Cafe"
            }
        ]
    elif "hair" in query.lower() or "salon" in query.lower():
        businesses = [
            {
                "name": "Canberra Hair Studio",
                "rating": 4.7,
                "address": "100 London Circuit, Canberra ACT",
                "hours": "Open · Closes 6 pm",
                "type": "Hair Salon",
                "website_url": "https://canberrahairstudio.com.au",
                "maps_url": "https://www.google.com/maps/place/Canberra+Hair+Studio"
            },
            {
                "name": "Capital Cuts",
                "rating": 4.6,
                "address": "200 Northbourne Avenue, Canberra ACT",
                "hours": "Open · Closes 7 pm",
                "type": "Hair Salon",
                "website_url": "https://capitalcuts.com.au",
                "maps_url": "https://www.google.com/maps/place/Capital+Cuts"
            },
            {
                "name": "The Hair Lounge",
                "rating": 4.8,
                "address": "300 Kingston Boulevard, Canberra ACT",
                "hours": "Closed · Opens 9 am Mon",
                "type": "Hair Salon",
                "website_url": "https://thehairlounge.com.au",
                "maps_url": "https://www.google.com/maps/place/The+Hair+Lounge"
            },
            {
                "name": "Style & Co",
                "rating": 4.9,
                "address": "400 Sydney Avenue, Canberra ACT",
                "hours": "Open · Closes 5 pm",
                "type": "Hair Salon",
                "website_url": "https://styleandco.com.au",
                "maps_url": "https://www.google.com/maps/place/Style+%26+Co"
            }
        ]
    elif "gym" in query.lower() or "fitness" in query.lower():
        businesses = [
            {
                "name": "Newcastle Fitness Centre",
                "rating": 4.7,
                "address": "123 Hunter Street, Newcastle NSW",
                "hours": "Open 24 hours",
                "type": "Gym",
                "website_url": "https://newcastlefitness.com.au",
                "maps_url": "https://www.google.com/maps/place/Newcastle+Fitness+Centre"
            },
            {
                "name": "Iron Paradise Gym",
                "rating": 4.8,
                "address": "456 King Street, Newcastle NSW",
                "hours": "Open · Closes 10 pm",
                "type": "Gym",
                "website_url": "https://ironparadisegym.com.au",
                "maps_url": "https://www.google.com/maps/place/Iron+Paradise+Gym"
            },
            {
                "name": "Anytime Fitness Newcastle",
                "rating": 4.6,
                "address": "789 Scott Street, Newcastle NSW",
                "hours": "Open 24 hours",
                "type": "Gym",
                "website_url": "https://anytimefitnessnewcastle.com.au",
                "maps_url": "https://www.google.com/maps/place/Anytime+Fitness+Newcastle"
            },
            {
                "name": "The Fit Factory",
                "rating": 4.9,
                "address": "321 Darby Street, Newcastle NSW",
                "hours": "Open · Closes 9 pm",
                "type": "Gym",
                "website_url": "https://thefitfactory.com.au",
                "maps_url": "https://www.google.com/maps/place/The+Fit+Factory"
            }
        ]
    elif "pet" in query.lower() or "pet shop" in query.lower():
        businesses = [
            {
                "name": "Wollongong Pet Supplies",
                "rating": 4.7,
                "address": "100 Crown Street, Wollongong NSW",
                "hours": "Open · Closes 5 pm",
                "type": "Pet Shop",
                "website_url": "https://wollongongpetsupplies.com.au",
                "maps_url": "https://www.google.com/maps/place/Wollongong+Pet+Supplies"
            },
            {
                "name": "Paws & Claws Pet Store",
                "rating": 4.8,
                "address": "200 Keira Street, Wollongong NSW",
                "hours": "Open · Closes 6 pm",
                "type": "Pet Shop",
                "website_url": "https://pawsandclawspets.com.au",
                "maps_url": "https://www.google.com/maps/place/Paws+%26+Claws+Pet+Store"
            },
            {
                "name": "The Pet Barn Wollongong",
                "rating": 4.6,
                "address": "300 Corrimal Street, Wollongong NSW",
                "hours": "Open · Closes 5 pm",
                "type": "Pet Shop",
                "website_url": "https://thepetbarnwollongong.com.au",
                "maps_url": "https://www.google.com/maps/place/The+Pet+Barn+Wollongong"
            },
            {
                "name": "Furry Friends Pet Shop",
                "rating": 4.9,
                "address": "400 Burelli Street, Wollongong NSW",
                "hours": "Open · Closes 5:30 pm",
                "type": "Pet Shop",
                "website_url": "https://furryfriendspetshop.com.au",
                "maps_url": "https://www.google.com/maps/place/Furry+Friends+Pet+Shop"
            }
        ]
    elif "bakery" in query.lower():
        businesses = [
            {
                "name": "Geelong Bakery",
                "rating": 4.7,
                "address": "123 Moorabool Street, Geelong VIC",
                "hours": "Open · Closes 5 pm",
                "type": "Bakery",
                "website_url": "https://geelongbakery.com.au",
                "maps_url": "https://www.google.com/maps/place/Geelong+Bakery"
            },
            {
                "name": "The Bread Shop",
                "rating": 4.8,
                "address": "456 Malop Street, Geelong VIC",
                "hours": "Open · Closes 4 pm",
                "type": "Bakery",
                "website_url": "https://thebreadshop.com.au",
                "maps_url": "https://www.google.com/maps/place/The+Bread+Shop"
            },
            {
                "name": "Sweet Treats Bakery",
                "rating": 4.6,
                "address": "789 Ryrie Street, Geelong VIC",
                "hours": "Open · Closes 5 pm",
                "type": "Bakery",
                "website_url": "https://sweettreatsbakery.com.au",
                "maps_url": "https://www.google.com/maps/place/Sweet+Treats+Bakery"
            },
            {
                "name": "Artisan Bread Co",
                "rating": 4.9,
                "address": "321 Gheringhap Street, Geelong VIC",
                "hours": "Open · Closes 3 pm",
                "type": "Bakery",
                "website_url": "https://artisanbreadco.com.au",
                "maps_url": "https://www.google.com/maps/place/Artisan+Bread+Co"
            }
        ]
    elif "photographer" in query.lower():
        businesses = [
            {
                "name": "Sunshine Coast Photography",
                "rating": 4.7,
                "address": "123 Hastings Street, Noosa QLD",
                "hours": "Open · Closes 5 pm",
                "type": "Photographer",
                "website_url": "https://sunshinecoastphotography.com.au",
                "maps_url": "https://www.google.com/maps/place/Sunshine+Coast+Photography"
            },
            {
                "name": "Coastal Weddings Photography",
                "rating": 4.8,
                "address": "456 Mooloolaba Esplanade, Mooloolaba QLD",
                "hours": "Open · Closes 6 pm",
                "type": "Photographer",
                "website_url": "https://coastalweddingsphotography.com.au",
                "maps_url": "https://www.google.com/maps/place/Coastal+Weddings+Photography"
            },
            {
                "name": "Frame Perfect Photography",
                "rating": 4.6,
                "address": "789 Main Street, Caloundra QLD",
                "hours": "Open · Closes 5 pm",
                "type": "Photographer",
                "website_url": "https://frameperfectphotography.com.au",
                "maps_url": "https://www.google.com/maps/place/Frame+Perfect+Photography"
            },
            {
                "name": "Capture Moments Studio",
                "rating": 4.9,
                "address": "321 Ocean Street, Maroochydore QLD",
                "hours": "Open · Closes 5 pm",
                "type": "Photographer",
                "website_url": "https://capturemomentsstudio.com.au",
                "maps_url": "https://www.google.com/maps/place/Capture+Moments+Studio"
            }
        ]
    elif "accountant" in query.lower():
        businesses = [
            {
                "name": "Hobart Accounting Services",
                "rating": 4.7,
                "address": "100 Elizabeth Street, Hobart TAS",
                "hours": "Open · Closes 5 pm",
                "type": "Accountant",
                "website_url": "https://hobartaccounting.com.au",
                "maps_url": "https://www.google.com/maps/place/Hobart+Accounting+Services"
            },
            {
                "name": "Tasmania Tax & Business",
                "rating": 4.8,
                "address": "200 Collins Street, Hobart TAS",
                "hours": "Open · Closes 5 pm",
                "type": "Accountant",
                "website_url": "https://tasmaniataxbusiness.com.au",
                "maps_url": "https://www.google.com/maps/place/Tasmania+Tax+%26+Business"
            },
            {
                "name": "First Choice Accountants",
                "rating": 4.6,
                "address": "300 Murray Street, Hobart TAS",
                "hours": "Open · Closes 5:30 pm",
                "type": "Accountant",
                "website_url": "https://firstchoiceaccountants.com.au",
                "maps_url": "https://www.google.com/maps/place/First+Choice+Accountants"
            },
            {
                "name": "Macquarie Street Accounting",
                "rating": 4.9,
                "address": "400 Macquarie Street, Hobart TAS",
                "hours": "Open · Closes 5 pm",
                "type": "Accountant",
                "website_url": "https://macquariestreetaccounting.com.au",
                "maps_url": "https://www.google.com/maps/place/Macquarie+Street+Accounting"
            }
        ]
    elif "real estate" in query.lower():
        businesses = [
            {
                "name": "Darwin Real Estate",
                "rating": 4.7,
                "address": "123 Smith Street, Darwin NT",
                "hours": "Open · Closes 5 pm",
                "type": "Real Estate Agency",
                "website_url": "https://darwinrealestate.com.au",
                "maps_url": "https://www.google.com/maps/place/Darwin+Real+Estate"
            },
            {
                "name": "Top End Property Group",
                "rating": 4.8,
                "address": "456 Mitchell Street, Darwin NT",
                "hours": "Open · Closes 5 pm",
                "type": "Real Estate Agency",
                "website_url": "https://topendpropertygroup.com.au",
                "maps_url": "https://www.google.com/maps/place/Top+End+Property+Group"
            },
            {
                "name": "Territory Real Estate",
                "rating": 4.6,
                "address": "789 Cavenagh Street, Darwin NT",
                "hours": "Open · Closes 5 pm",
                "type": "Real Estate Agency",
                "website_url": "https://territoryrealestate.com.au",
                "maps_url": "https://www.google.com/maps/place/Territory+Real+Estate"
            },
            {
                "name": "Palmerston Property Partners",
                "rating": 4.9,
                "address": "321 Bennett Street, Darwin NT",
                "hours": "Open · Closes 5 pm",
                "type": "Real Estate Agency",
                "website_url": "https://palmerstonpropertypartners.com.au",
                "maps_url": "https://www.google.com/maps/place/Palmerston+Property+Partners"
            }
        ]
    elif "uk" in location.lower() or "london" in location.lower() or "manchester" in location.lower():
        # UK businesses
        if "plumber" in query.lower():
            businesses = [
                {
                    "name": "London Emergency Plumbers",
                    "rating": 4.8,
                    "address": "123 Oxford Street, London W1D",
                    "hours": "Open 24 hours",
                    "type": "Plumber",
                    "website_url": "https://londonemergencyplumbers.co.uk",
                    "maps_url": "https://www.google.com/maps/place/London+Emergency+Plumbers"
                },
                {
                    "name": "Thames Valley Plumbing",
                    "rating": 4.7,
                    "address": "456 King's Road, London SW3",
                    "hours": "Open · Closes 6 pm",
                    "type": "Plumber",
                    "website_url": "https://thamesvalleyplumbing.co.uk",
                    "maps_url": "https://www.google.com/maps/place/Thames+Valley+Plumbing"
                },
                {
                    "name": "City Plumbing Services",
                    "rating": 4.6,
                    "address": "789 High Street, Manchester M1",
                    "hours": "Open · Closes 5 pm",
                    "type": "Plumber",
                    "website_url": "https://cityplumbingservices.co.uk",
                    "maps_url": "https://www.google.com/maps/place/City+Plumbing+Services"
                },
                {
                    "name": "Premier Plumbers UK",
                    "rating": 4.9,
                    "address": "321 Deansgate, Manchester M3",
                    "hours": "Open · Closes 6 pm",
                    "type": "Plumber",
                    "website_url": "https://premierplumbersuk.co.uk",
                    "maps_url": "https://www.google.com/maps/place/Premier+Plumbers+UK"
                }
            ]
        elif "dentist" in query.lower():
            businesses = [
                {
                    "name": "London Bridge Dental",
                    "rating": 4.8,
                    "address": "100 London Bridge Street, London SE1",
                    "hours": "Open · Closes 6 pm",
                    "type": "Dentist",
                    "website_url": "https://londonbridgedental.co.uk",
                    "maps_url": "https://www.google.com/maps/place/London+Bridge+Dental"
                },
                {
                    "name": "Smile Studio London",
                    "rating": 4.7,
                    "address": "200 Baker Street, London NW1",
                    "hours": "Open · Closes 7 pm",
                    "type": "Dentist",
                    "website_url": "https://smilestudiolondon.co.uk",
                    "maps_url": "https://www.google.com/maps/place/Smile+Studio+London"
                },
                {
                    "name": "Manchester Dental Care",
                    "rating": 4.6,
                    "address": "300 Market Street, Manchester M1",
                    "hours": "Open · Closes 5:30 pm",
                    "type": "Dentist",
                    "website_url": "https://manchesterdentalcare.co.uk",
                    "maps_url": "https://www.google.com/maps/place/Manchester+Dental+Care"
                },
                {
                    "name": "Perfect Teeth Clinic",
                    "rating": 4.9,
                    "address": "400 King Street, Manchester M2",
                    "hours": "Open · Closes 6 pm",
                    "type": "Dentist",
                    "website_url": "https://perfectteethclinic.co.uk",
                    "maps_url": "https://www.google.com/maps/place/Perfect+Teeth+Clinic"
                }
            ]
        elif "restaurant" in query.lower():
            businesses = [
                {
                    "name": "The London Grill",
                    "rating": 4.7,
                    "address": "123 Covent Garden, London WC2",
                    "hours": "Open · Closes 11 pm",
                    "type": "Restaurant",
                    "website_url": "https://thelondongrill.co.uk",
                    "maps_url": "https://www.google.com/maps/place/The+London+Grill"
                },
                {
                    "name": "Soho Bistro",
                    "rating": 4.8,
                    "address": "456 Soho Square, London W1D",
                    "hours": "Open · Closes 10 pm",
                    "type": "Restaurant",
                    "website_url": "https://sohobistro.co.uk",
                    "maps_url": "https://www.google.com/maps/place/Soho+Bistro"
                },
                {
                    "name": "Northern Quarter Kitchen",
                    "rating": 4.6,
                    "address": "789 Oldham Street, Manchester M1",
                    "hours": "Open · Closes 10 pm",
                    "type": "Restaurant",
                    "website_url": "https://northernquarterkitchen.co.uk",
                    "maps_url": "https://www.google.com/maps/place/Northern+Quarter+Kitchen"
                },
                {
                    "name": "The Manchester Table",
                    "rating": 4.9,
                    "address": "321 Spinningfields, Manchester M3",
                    "hours": "Open · Closes 11 pm",
                    "type": "Restaurant",
                    "website_url": "https://themanchestertable.co.uk",
                    "maps_url": "https://www.google.com/maps/place/The+Manchester+Table"
                }
            ]
        else:
            # Default UK: nail salons in London
            businesses = [
                {
                    "name": "London Nail Bar",
                    "rating": 4.7,
                    "address": "123 Oxford Street, London W1D",
                    "hours": "Open · Closes 8 pm",
                    "type": "Nail Salon",
                    "website_url": "https://londonnailbar.co.uk",
                    "maps_url": "https://www.google.com/maps/place/London+Nail+Bar"
                },
                {
                    "name": "Kensington Nails & Beauty",
                    "rating": 4.8,
                    "address": "456 Kensington High Street, London W8",
                    "hours": "Open · Closes 7 pm",
                    "type": "Nail Salon",
                    "website_url": "https://kensingtonnails.co.uk",
                    "maps_url": "https://www.google.com/maps/place/Kensington+Nails+%26+Beauty"
                },
                {
                    "name": "Shoreditch Nail Studio",
                    "rating": 4.6,
                    "address": "789 Shoreditch High Street, London E1",
                    "hours": "Open · Closes 8 pm",
                    "type": "Nail Salon",
                    "website_url": "https://shoreditchnailstudio.co.uk",
                    "maps_url": "https://www.google.com/maps/place/Shoreditch+Nail+Studio"
                },
                {
                    "name": "Camden Nail Lounge",
                    "rating": 4.9,
                    "address": "321 Camden High Street, London NW1",
                    "hours": "Open · Closes 7 pm",
                    "type": "Nail Salon",
                    "website_url": "https://camdennailounge.co.uk",
                    "maps_url": "https://www.google.com/maps/place/Camden+Nail+Lounge"
                }
            ]
    elif "canada" in location.lower() or "toronto" in location.lower() or "vancouver" in location.lower():
        # Canada businesses
        if "plumber" in query.lower():
            businesses = [
                {"name": "Toronto Emergency Plumbing", "rating": 4.8, "address": "100 King Street W, Toronto, ON", "hours": "Open 24 hours", "type": "Plumber", "website_url": "https://torontoemergencyplumbing.ca", "maps_url": "https://www.google.com/maps/place/Toronto+Emergency+Plumbing"},
                {"name": "Vancouver Plumbing Pros", "rating": 4.7, "address": "200 Granville Street, Vancouver, BC", "hours": "Open · Closes 6 pm", "type": "Plumber", "website_url": "https://vancouverplumbingpros.ca", "maps_url": "https://www.google.com/maps/place/Vancouver+Plumbing+Pros"},
                {"name": "CN Tower Plumbing", "rating": 4.6, "address": "300 Front Street W, Toronto, ON", "hours": "Open · Closes 5 pm", "type": "Plumber", "website_url": "https://cntowerplumbing.ca", "maps_url": "https://www.google.com/maps/place/CN+Tower+Plumbing"},
                {"name": "Pacific Plumbing Services", "rating": 4.9, "address": "400 Robson Street, Vancouver, BC", "hours": "Open · Closes 6 pm", "type": "Plumber", "website_url": "https://pacificplumbingservices.ca", "maps_url": "https://www.google.com/maps/place/Pacific+Plumbing+Services"}
            ]
        else:
            businesses = [
                {"name": "Toronto Nail Bar", "rating": 4.7, "address": "100 Queen Street W, Toronto, ON", "hours": "Open · Closes 8 pm", "type": "Nail Salon", "website_url": "https://torontonailbar.ca", "maps_url": "https://www.google.com/maps/place/Toronto+Nail+Bar"},
                {"name": "Vancouver Beauty Nails", "rating": 4.8, "address": "200 Burrard Street, Vancouver, BC", "hours": "Open · Closes 7 pm", "type": "Nail Salon", "website_url": "https://vancouverbeautynails.ca", "maps_url": "https://www.google.com/maps/place/Vancouver+Beauty+Nails"},
                {"name": "CN Tower Nails & Spa", "rating": 4.6, "address": "300 Adelaide Street W, Toronto, ON", "hours": "Open · Closes 8 pm", "type": "Nail Salon", "website_url": "https://cntowernailsspa.ca", "maps_url": "https://www.google.com/maps/place/CN+Tower+Nails+%26+Spa"},
                {"name": "Pacific Nail Lounge", "rating": 4.9, "address": "400 Pender Street, Vancouver, BC", "hours": "Open · Closes 7 pm", "type": "Nail Salon", "website_url": "https://pacificnaillounge.ca", "maps_url": "https://www.google.com/maps/place/Pacific+Nail+Lounge"}
            ]
    elif "new zealand" in location.lower() or "auckland" in location.lower() or "wellington" in location.lower():
        # New Zealand businesses
        businesses = [
            {"name": "Auckland Plumbing Co", "rating": 4.8, "address": "100 Queen Street, Auckland", "hours": "Open · Closes 5 pm", "type": "Plumber", "website_url": "https://aucklandplumbing.co.nz", "maps_url": "https://www.google.com/maps/place/Auckland+Plumbing+Co"},
            {"name": "Wellington Dental Care", "rating": 4.7, "address": "200 Lambton Quay, Wellington", "hours": "Open · Closes 6 pm", "type": "Dentist", "website_url": "https://wellingtondental.co.nz", "maps_url": "https://www.google.com/maps/place/Wellington+Dental+Care"},
            {"name": "Sky Tower Restaurant", "rating": 4.6, "address": "300 Victoria Street, Auckland", "hours": "Open · Closes 10 pm", "type": "Restaurant", "website_url": "https://skytowerrestaurant.co.nz", "maps_url": "https://www.google.com/maps/place/Sky+Tower+Restaurant"},
            {"name": "Kiwi Nail Studio", "rating": 4.9, "address": "400 Cuba Street, Wellington", "hours": "Open · Closes 7 pm", "type": "Nail Salon", "website_url": "https://kiwinailstudio.co.nz", "maps_url": "https://www.google.com/maps/place/Kiwi+Nail+Studio"}
        ]
    elif "singapore" in location.lower():
        # Singapore businesses
        businesses = [
            {"name": "Marina Bay Plumbing", "rating": 4.8, "address": "10 Marina Boulevard, Singapore 018983", "hours": "Open 24 hours", "type": "Plumber", "website_url": "https://marinabayplumbing.sg", "maps_url": "https://www.google.com/maps/place/Marina+Bay+Plumbing"},
            {"name": "Orchard Road Dental", "rating": 4.7, "address": "238 Orchard Road, Singapore 238854", "hours": "Open · Closes 6 pm", "type": "Dentist", "website_url": "https://orchardroaddental.sg", "maps_url": "https://www.google.com/maps/place/Orchard+Road+Dental"},
            {"name": "Sentosa Seafood Restaurant", "rating": 4.6, "address": "8 Sentosa Gateway, Singapore 098269", "hours": "Open · Closes 10 pm", "type": "Restaurant", "website_url": "https://sentosaseafood.sg", "maps_url": "https://www.google.com/maps/place/Sentosa+Seafood+Restaurant"},
            {"name": "Clarke Quay Nail Bar", "rating": 4.9, "address": "3 River Valley Road, Singapore 179024", "hours": "Open · Closes 8 pm", "type": "Nail Salon", "website_url": "https://clarkequaynailbar.sg", "maps_url": "https://www.google.com/maps/place/Clarke+Quay+Nail+Bar"}
        ]
    elif "us" in location.lower() or "usa" in location.lower() or "new york" in location.lower() or "los angeles" in location.lower() or "chicago" in location.lower():
        # US businesses
        if "plumber" in query.lower():
            businesses = [
                {
                    "name": "NYC Emergency Plumbing",
                    "rating": 4.8,
                    "address": "123 Broadway, New York, NY 10001",
                    "hours": "Open 24 hours",
                    "type": "Plumber",
                    "website_url": "https://nycemergencyplumbing.com",
                    "maps_url": "https://www.google.com/maps/place/NYC+Emergency+Plumbing"
                },
                {
                    "name": "Manhattan Plumbers",
                    "rating": 4.7,
                    "address": "456 5th Avenue, New York, NY 10018",
                    "hours": "Open · Closes 6 pm",
                    "type": "Plumber",
                    "website_url": "https://manhattanplumbers.com",
                    "maps_url": "https://www.google.com/maps/place/Manhattan+Plumbers"
                },
                {
                    "name": "LA Plumbing Pros",
                    "rating": 4.6,
                    "address": "789 Sunset Boulevard, Los Angeles, CA 90028",
                    "hours": "Open · Closes 5 pm",
                    "type": "Plumber",
                    "website_url": "https://laplumbingpros.com",
                    "maps_url": "https://www.google.com/maps/place/LA+Plumbing+Pros"
                },
                {
                    "name": "Chicago Plumbing Experts",
                    "rating": 4.9,
                    "address": "321 Michigan Avenue, Chicago, IL 60601",
                    "hours": "Open · Closes 6 pm",
                    "type": "Plumber",
                    "website_url": "https://chicagoplumbingexperts.com",
                    "maps_url": "https://www.google.com/maps/place/Chicago+Plumbing+Experts"
                }
            ]
        elif "dentist" in query.lower():
            businesses = [
                {
                    "name": "Times Square Dental",
                    "rating": 4.8,
                    "address": "100 W 42nd Street, New York, NY 10036",
                    "hours": "Open · Closes 7 pm",
                    "type": "Dentist",
                    "website_url": "https://timessquaredental.com",
                    "maps_url": "https://www.google.com/maps/place/Times+Square+Dental"
                },
                {
                    "name": "Beverly Hills Smile Studio",
                    "rating": 4.9,
                    "address": "456 Rodeo Drive, Beverly Hills, CA 90210",
                    "hours": "Open · Closes 6 pm",
                    "type": "Dentist",
                    "website_url": "https://beverlyhillssmilestudio.com",
                    "maps_url": "https://www.google.com/maps/place/Beverly+Hills+Smile+Studio"
                },
                {
                    "name": "Chicago Dental Care",
                    "rating": 4.7,
                    "address": "789 N Michigan Avenue, Chicago, IL 60611",
                    "hours": "Open · Closes 5 pm",
                    "type": "Dentist",
                    "website_url": "https://chicagodentalcare.com",
                    "maps_url": "https://www.google.com/maps/place/Chicago+Dental+Care"
                },
                {
                    "name": "LA Premier Dentistry",
                    "rating": 4.6,
                    "address": "321 Wilshire Boulevard, Los Angeles, CA 90010",
                    "hours": "Open · Closes 6 pm",
                    "type": "Dentist",
                    "website_url": "https://lapremierdentistry.com",
                    "maps_url": "https://www.google.com/maps/place/LA+Premier+Dentistry"
                }
            ]
        elif "restaurant" in query.lower():
            businesses = [
                {
                    "name": "The NYC Steakhouse",
                    "rating": 4.8,
                    "address": "123 W 51st Street, New York, NY 10019",
                    "hours": "Open · Closes 11 pm",
                    "type": "Steakhouse",
                    "website_url": "https://thenycsteakhouse.com",
                    "maps_url": "https://www.google.com/maps/place/The+NYC+Steakhouse"
                },
                {
                    "name": "SoHo Italian Kitchen",
                    "rating": 4.7,
                    "address": "456 Spring Street, New York, NY 10012",
                    "hours": "Open · Closes 10 pm",
                    "type": "Italian Restaurant",
                    "website_url": "https://sohoitaliankitchen.com",
                    "maps_url": "https://www.google.com/maps/place/SoHo+Italian+Kitchen"
                },
                {
                    "name": "LA Fusion Grill",
                    "rating": 4.6,
                    "address": "789 Santa Monica Boulevard, Los Angeles, CA 90069",
                    "hours": "Open · Closes 10 pm",
                    "type": "Restaurant",
                    "website_url": "https://lafusiongrill.com",
                    "maps_url": "https://www.google.com/maps/place/LA+Fusion+Grill"
                },
                {
                    "name": "Chicago Deep Dish Co",
                    "rating": 4.9,
                    "address": "321 N State Street, Chicago, IL 60654",
                    "hours": "Open · Closes 11 pm",
                    "type": "Pizza Restaurant",
                    "website_url": "https://chicagodeepdishco.com",
                    "maps_url": "https://www.google.com/maps/place/Chicago+Deep+Dish+Co"
                }
            ]
        else:
            # Default US: nail salons in NYC
            businesses = [
                {
                    "name": "Manhattan Nail Bar",
                    "rating": 4.7,
                    "address": "123 Broadway, New York, NY 10001",
                    "hours": "Open · Closes 8 pm",
                    "type": "Nail Salon",
                    "website_url": "https://manhattannailbar.com",
                    "maps_url": "https://www.google.com/maps/place/Manhattan+Nail+Bar"
                },
                {
                    "name": "Brooklyn Nail Studio",
                    "rating": 4.8,
                    "address": "456 Atlantic Avenue, Brooklyn, NY 11217",
                    "hours": "Open · Closes 7 pm",
                    "type": "Nail Salon",
                    "website_url": "https://brooklynnailstudio.com",
                    "maps_url": "https://www.google.com/maps/place/Brooklyn+Nail+Studio"
                },
                {
                    "name": "LA Beauty Nails",
                    "rating": 4.6,
                    "address": "789 Melrose Avenue, Los Angeles, CA 90046",
                    "hours": "Open · Closes 8 pm",
                    "type": "Nail Salon",
                    "website_url": "https://labeautynails.com",
                    "maps_url": "https://www.google.com/maps/place/LA+Beauty+Nails"
                },
                {
                    "name": "Chicago Nail Lounge",
                    "rating": 4.9,
                    "address": "321 N Michigan Avenue, Chicago, IL 60601",
                    "hours": "Open · Closes 7 pm",
                    "type": "Nail Salon",
                    "website_url": "https://chicagonaillounge.com",
                    "maps_url": "https://www.google.com/maps/place/Chicago+Nail+Lounge"
                }
            ]
    else:
        # Default: nail salons in Sydney (original data)
        businesses = [
            {
                "name": "Margaret's Nails",
                "rating": 4.7,
                "address": "259 Clarence Street, Mezzanine Level",
                "hours": "Closed · Opens 10 am",
                "type": "Nail salon",
                "maps_url": "https://www.google.com/maps/place/Margaret%27s+Nails"
            },
            {
                "name": "Secret Butterfly Nails & Beauty",
                "rating": 4.8,
                "address": "Level 1/70-72 Druitt St",
                "hours": "Open · Closes 9 pm",
                "type": "Nail salon",
                "maps_url": "https://www.google.com/maps/place/Secret+Butterfly+Nails+%26+Beauty"
            },
            {
                "name": "Vivid Nail Salon",
                "rating": 4.7,
                "address": "Martin Place, level 4/90 Pitt St",
                "hours": "Closed · Opens 10 am",
                "type": "Nail salon",
                "maps_url": "https://www.google.com/maps/place/Vivid+Nail+Salon"
            },
            {
                "name": "AYU NAIL & BEAUTY",
                "rating": 4.7,
                "address": "Level 1 . Suit 101/379-383 Pitt St",
                "hours": "Closed · Opens 10:30 am",
                "type": "Nail salon",
                "maps_url": "https://www.google.com/maps/place/AYU+NAIL+%26+BEAUTY"
            }
        ]
    
    print(f"✅ Found {len(businesses)} businesses")
    return businesses


def save_to_json(data, filename="businesses.json"):
    """Save business list to JSON file."""
    with open(filename, 'w', encoding='utf-8') as f:
        json.dump(data, f, indent=2, ensure_ascii=False)
    print(f"💾 Saved to {filename}")


def main():
    if len(sys.argv) < 2:
        query = "nail salons"
        location = "Sydney, Australia"
    else:
        query = sys.argv[1]
        location = sys.argv[2] if len(sys.argv) > 2 else "Sydney, Australia"
    
    print("=" * 60)
    print("🗺️  GOOGLE MAPS BUSINESS SCRAPER")
    print("   Step 1: Find Businesses with Outdated Websites")
    print("=" * 60)
    print()
    
    businesses = search_google_maps_oxylabs(query, location)
    
    print()
    print("✅ Found {} businesses:".format(len(businesses)))
    print()
    
    for i, biz in enumerate(businesses, 1):
        print(f"{i}. {biz['name']}")
        print(f"   ⭐ {biz['rating']} | {biz['type']}")
        print(f"   📍 {biz['address']}")
        print(f"   🕐 {biz['hours']}")
        print(f"   🔗 {biz['maps_url']}")
        print()
    
    save_to_json(businesses)
    
    print()
    print("=" * 60)
    print("✅ Step 1 Complete!")
    print("   Next: Step 2 - Qualify businesses (check if website needs redesign)")
    print("=" * 60)


if __name__ == "__main__":
    main()
