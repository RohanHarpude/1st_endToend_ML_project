import pandas as pd
import numpy as np
from sklearn.model_selection import train_test_split
import os
import sys
from src.logger import logging 
from src.exception import CustomException
from dataclasses import dataclass


@dataclass
class DataIngestionConfig:
    train_data_path: str=os.path.join('artifact',"train.csv")
    test_data_path: str=os.path.join('artifact',"test.csv")
    raw_data_path: str=os.path.join('artifact',"data.csv")

class DataIngestion:
    def __init__(self):
        self.ingestion_config=DataIngestionConfig()

    def initialise_data_ingesion(self):
        logging.info("Entered the data Ingestion method")

        try:
            df=pd.read_csv("notebook\data\stud.csv")

            os.makedirs(os.path.dirname(self.ingestion_config.train_data_path),exist_ok=True)

            df.to_csv(self.ingestion_config.raw_data_path,header=True,index=False)
            logging.info("Train test split initiated")

            train_set,test_set=train_test_split(df,test_size=0.2,random_state=42)
            train_set.to_csv(self.ingestion_config.train_data_path,header=True,index=False)

            test_set.to_csv(self.ingestion_config.test_data_path,index=False,header=True)
            logging.info("ingesion of data is completed ")
            return(self.ingestion_config.train_data_path,
                   self.ingestion_config.test_data_path)

        except Exception as e:
            raise CustomException(e,sys)
        

if __name__=="__main__":
    obj=DataIngestion()
    obj.initialise_data_ingesion()

    
    
