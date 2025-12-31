import requests
import csv
import os
from dotenv import load_dotenv
load_dotenv()
from datetime import datetime
POLYGON_API_KEY = os.getenv("POLYGON_API_KEY")

# print(POLYGON_API_KEY)
LIMIT = 1000
DS = '2025-12-31'

def run_stock_job():
    DS = datetime.now().strftime('%Y-%m-%d')
    url = f'https://api.massive.com/v3/reference/tickers?market=stocks&active=true&order=asc&limit={LIMIT}&sort=ticker&apiKey={POLYGON_API_KEY}'
    #adding the aspects we desire to change as an f-string such as limit and API key
    response = requests.get(url)
    tickers = [] #our list of ticker data

    #note1
    data = response.json()
    # print(data.keys()) #debugging error
    for ticker in data['results']: #data @ results
        ticker['ds'] = DS #I believe this is taking the date of the ticker and setting it to our datestamp variable
        tickers.append(ticker)

    #step7
    while 'next_url' in data:
        print('requesting next page', data['next_url'])
        new_url = data['next_url'] + f'&apiKey={POLYGON_API_KEY}'
        response = requests.get(new_url)
        # cannot add a Response object and a string with +
        # Create the complete URL first, store it in a variable, THEN pass it to requests.get()
        data = response.json()
        # debug to see keys --> print("Keys in data:", data.keys())
        print("Full data:", data)
        if 'results' in data:
            for ticker in data['results']: #data @ results
                ticker['ds'] = DS
                tickers.append(ticker)

    print(f"the number of tickers is {len(tickers)}") #this will tell us how many tickers we were able to extract on that first call

    example_ticker = {'ticker': 'HFSI', 
        'name': 'Hartford Strategic Income ETF',
        'market': 'stocks',
        'locale': 'us',
        'primary_exchange': 'BATS',
        'type': 'ETF',
        'active': True,
        'currency_name': 'usd',
        'cik': '0001501825',
        'composite_figi': 'BBG012G1NXQ8',
        'share_class_figi': 'BBG012G1NYL1',
        'last_updated_utc': '2025-12-23T07:06:32.190821195Z'}


    # Write tickers to CSV with example_ticker schema
    fieldnames = list(example_ticker.keys()) #takes field names from the keys
    output_csv = 'tickers.csv' #output file name 
    with open(output_csv, mode='w', newline='', encoding='utf-8') as f: #opens up output file and creates it
        writer = csv.DictWriter(f, fieldnames=fieldnames)
        writer.writeheader()
        for t in tickers:
            row = {key: t.get(key, '') for key in fieldnames}
            writer.writerow(row)
    print(f"Wrote {len(tickers)} rows to {output_csv}")


if __name__ == '__main__':
    run_stock_job()

#pip allows you to install other python packages
## it's a library that allows you to install other libraries 
### but you want to install those in a virtual environment 
### so as to not mess with your computers environment
'''
The -m flag is the bridge between these two worlds. 
It says: "Terminal, run Python, and Python, 
execute this module.


Your Terminal Shell
├── Uses system Python
└── PATH points to /usr/bin/python3

Your SAME Terminal Shell (modified)
├── Uses virtual environment Python
└── PATH now points to pythonenv/bin/python3 FIRST
'''

# pip install requests which is a library that allows us to talk to APIs
# keep secrets in a separate file that doesn't get uploaded to GitHub
## to do this we load this in from outside and include 
## the secrets in a file called gitignore.
### we first had to install the dotenv library 
### then load the function load_dotenv


'''
Step 1: Your .env file exists on disk:
API_KEY=super_secret_PW

Step 2: load_dotenv() reads that file 
and puts the values into your environment 
(a special area of memory where your operating system stores variables)

Step 3: os.getenv("API_KEY") or os.environ["API_KEY"] 
retrieves those values FROM the environment
'''

# note1 
## this is us using a loop to iterate through and see how many we are getting
## if we change the 1000 to 100 in the api url then it will change
## we are talking to the API which is very common in data engineering

'''
so when we do print(data['next_url'])
we see we have a next url we can process
1) we have our response 2) we append our tickers 
now.. 3)while 'next_url' in : etc etc.... see above #step7
'''

# that's how you build a stock trading data extractor 
## the basis for how to extract data from a paginated API using python

