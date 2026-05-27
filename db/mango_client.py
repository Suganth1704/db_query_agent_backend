import os
from pymongo import MongoClient

from dotenv import load_dotenv, find_dotenv
load_dotenv(find_dotenv())

USER=os.environ.get('MANGO_DB_ADMIN')
PW=os.environ.get('MANGO_DB_ADM_PW')


client = MongoClient(f"mongodb+srv://{USER}:{PW}@cluster0.vm0yjn0.mongodb.net/?appName=Cluster0/")
db = client['sample_mflix']

