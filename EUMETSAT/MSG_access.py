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
#print(datastore.collections)

# Selecet Satalite, other possible channels see 'eumdac_available_channels.txt' file 
selected_collection = datastore.get_collection('EO:EUM:DAT:MSG:HRSEVIRI')

# Download products which have a spatial extent overlapping the defined format
# does not cut away anything --> can not reduce file size
geometry = [[-1.0, -1.0],[4.0, -4.0],[8.0, -2.0],[9.0, 2.0],[6.0, 4.0],[1.0, 5.0],[-1.0, -1.0]]

# Set sensing start and end time
start = datetime.datetime(2023, 12, 1, 14, 0)
end = datetime.datetime(2023, 12, 1, 16, 59)

# Retrieve datasets that match our filter
products = selected_collection.search(
    geo='POLYGON(({}))'.format(','.join(["{} {}".format(*coord) for coord in geometry])),
    dtstart=start, 
    dtend=end)
    
print(f'Found Datasets: {len(products)} datasets for the given time range')

for product in products:
    print(str(product))

# define path output; for basepath '' jahreszeit does not matter
jahreszeit = 'winter'  # oder 'small_winter' 
base_path = '' #'/Volumes/4TB SSD/Masterprojekt_Databackup/' + jahreszeit

# Loop through each product in the list of products
for product in products:
    # Open the product for reading
    with product.open() as fsrc:
        # Construct the destination file path by joining the base path with the source file's basename
        destination_file_path = os.path.join(base_path, os.path.basename(fsrc.name))
        
        # Open the destination file for writing in binary mode
        with open(destination_file_path, mode='wb') as fdst:
            # Copy the content of the source file to the destination file
            shutil.copyfileobj(fsrc, fdst)
            # Print a message indicating that the download of the current product has finished
            print(f'Download of product {product} finished.')

# Print a message indicating that all downloads are finished
print('All downloads are finished.')
