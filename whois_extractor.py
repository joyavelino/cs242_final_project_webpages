# to place preprocessing and extraction URL

import pickle
import re
import os
import gc
import time
import nltk
import json
#Whois processing
import time
import whois
import zipfile
import pandas as pd
import datetime as dt
import dateutil.parser as dparser
from nltk.tokenize import RegexpTokenizer
#from nltk.stem import WordNetLemmatizer,PorterStemmer
from nltk.corpus import stopwords
import warnings
from multiprocessing import Pool, freeze_support
warnings.filterwarnings('ignore')

def extract_whois_info(input_arr):
    who_is, who_is_creation_date, who_is_updated_date, who_is_expiration_date = None, None, None, None
    try:
        domain = whois.whois(input_arr[1])
        if len(str(domain.registrar)) > 1:
            who_is = 'complete'
            who_is_creation_date = (
                domain.creation_date[0] if type(domain.creation_date) == list else domain.creation_date).strftime(
                "%Y/%m/%d")
            who_is_updated_date = (
                domain.updated_date[0] if type(domain.updated_date) == list else domain.updated_date).strftime("%Y/%m/%d")
            who_is_expiration_date = (
                domain.expiration_date[0] if type(domain.expiration_date) == list else domain.expiration_date).strftime(
                "%Y/%m/%d")
        else:
            who_is= 'incomplete'
    except Exception as msg:
        print(input_arr,", Error: ",msg)
        who_is = 'incomplete'
    #print(x,df['who_is'][x])
    # website is the .html
    time.sleep(5)
    return {'website': input_arr[0],
            'who_is': who_is,
            'who_is_creation_date': who_is_creation_date,
            'who_is_updated_date': who_is_updated_date,
            'who_is_expiration_date': who_is_expiration_date}

def main():
    freeze_support()
    start_time = time.time()
    with open("data/242_df_wfeat.pkl", "rb") as f:
        df = pickle.load(f)

    website_list = df['website'].to_list()
    url_list = df['urlp_netloc'].to_list()
    '''
    input_zip = zip(website_list, url_list)
    print(input_zip[0])
    '''
    input_list = list(map(lambda x, y: (x, y), website_list, url_list))
    #print(input_list)

    testpool = Pool(10)
    result = testpool.map(extract_whois_info, input_list)

    with open("data/242_whois_result.pkl", "wb") as f:
        pickle.dump(result, f)

    whois_df = pd.DataFrame(result)
    whois_df.to_csv("data/242_whois_result.csv", index=False)

    print("dumped results")
    print("***Total Time taken --- %s seconds ---***" % (time.time() - start_time))
    #df

if __name__ == '__main__':
    main()