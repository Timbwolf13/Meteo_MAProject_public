# SOURCE:  https://user.eumetsat.int/resources/user-guides/eumetsat-data-access-client-eumdac-guide
# old :    https://eumetsatspace.atlassian.net/wiki/spaces/EUMDAC/pages/1760198661/Python+Library

# GitLab:  https://gitlab.eumetsat.int/eumetlab/data-services

import os
import eumdac
import datetime
import shutil

# Insert your personal key and secret into the single quotes
consumer_key = 'M_Rjg7bCEku2f2qD5fdrsUAHTNca'
consumer_secret = 'b11cxSn0AmpVsHcd6QHjs8xElvQa'

credentials = (consumer_key, consumer_secret)

token = eumdac.AccessToken(credentials)

datastore = eumdac.DataStore(token)

# Selecet Satalite, other possible channels see 'eumdac_available_channels.txt' file 
selected_collection = datastore.get_collection('EO:EUM:DAT:MSG:HRSEVIRI')

# Current Time
now = datetime.datetime.now()
year = now.year
month = now.month
day = now.day
hour = now.hour
minute = now.minute

print(datetime.datetime(year, month, day, hour, minute, 0))
print()

selected_collection = datastore.get_collection('EO:EUM:DAT:MSG:HRSEVIRI')  # Selection of data collection

# Define the geometry of the area for which you want to retrieve data
geometry = [[9, 48], [9, 49], [11, 49], [11, 48], [9, 48]]

# Retrieving records that match our filter criteria
products = selected_collection.search(
    geo='POLYGON(({}))'.format(','.join(["{} {}".format(*coord) for coord in geometry])),
    dtstart = datetime.datetime(year, month, day, hour-1, minute-20, 0),
    dtend = datetime.datetime(year, month, day, hour, minute, 0)
)
    
print(f'Found Datasets: {len(products)} datasets for the given time range')

for product in products:
    print(str(product))


jahreszeit = 'now'  # or 'small_winter' 
base_path = '' #'/Volumes/4TB SSD/Masterprojekt_Databackup/' + jahreszeit

for product in products:
    with product.open() as fsrc:
        # Create the full path for the target file, including the filename
        destination_file_path = os.path.join(base_path, os.path.basename(fsrc.name))
        
        with open(destination_file_path, mode='wb') as fdst:
            shutil.copyfileobj(fsrc, fdst)
            print(f'Download of product {product} finished.')

print('All downloads are finished.')
