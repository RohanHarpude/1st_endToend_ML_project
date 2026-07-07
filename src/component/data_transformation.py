import pandas as pd
import numpy as np 
from sklearn.compose import ColumnTransformer
from sklearn.impute import SimpleImputer
from sklearn.pipeline import Pipeline
from dataclasses import dataclass
from src.logger import logging 
from sklearn.preprocessing import OneHotEncoder,StandardScaler
from src.exception import CustomException
import os
import sys
from src.utils import save_object
from src.component.data_ingestion import DataIngestion


@dataclass
class DataTransformationConfig:
    preprocessor_obj_file_path=os.path.join('artifacts',"preprocessor.pkl")

class DataTransformation:
    def __init__ (self):
        self.data_transformnation_config= DataTransformationConfig()

    def get_data_transformation_obj(self):
        try:
            num_fea=["writing_score","reading_score"]
            cat_fea=["gender","race_ethinicity","parental_level_of_education","lunch","test_preparation_course"]
            num_pipeline=Pipeline(
                steps=[
                    (
                        "imputer",SimpleImputer(strategy="median")
                    ),
                    (
                        "scaler",StandardScaler()
                    )

                ]
            )

            cat_pipeline=Pipeline(
                steps=[
                    (
                        "imputer",SimpleImputer(strategy="most_frequent")
                    ),
                    (
                        "encoding",OneHotEncoder()
                    ),
                    (
                        "scaler",StandardScaler()
                     )

                ]
            )
            logging.info("Numerical columns Standard Scaling completed")
            logging.info("Categoriacal columns Encoding completed")

            prerocessor=ColumnTransformer(
                [
                    (
                        "num_pipeline",num_pipeline,num_fea
                    ),
                    (
                        "cat_pipeline",cat_pipeline,cat_fea
                    )
                ]
            )
            return prerocessor

        except Exception as e:
            raise CustomException(e,sys)
        
    def initiate_data_transformation(self,train_path,test_path):
        try:
            train_df=pd.read_csv(train_path)
            test_df=pd.read_csv(test_path)
            logging.info("traning and test data completed")

            logging.info("Obtaining preprocessing obj")

            preprocesor_obj=self.get_data_transformation_obj()

            num_col=['reading_score','writing_score']

            input_feature_train_df=train_df.drop('math_score',axis=1)
            target_feature_train_df=train_df['math_score']

            input_feature_test_df=test_df.drop('math_score',axis=1)
            target_feature_test_df=test_df['math_score']


            logging.info("applying preprocessor on train and test data")

            input_feature_train_arr=preprocesor_obj.fit_transform(input_feature_test_df)
            input_feature_test_arr=preprocesor_obj.transform(input_feature_test_df)

            train_arr=np.c_[target_feature_train_df,np.array(target_feature_train_df)]

            test_arr=np.c_[target_feature_test_df,np.array(target_feature_test_df)]
            logging.info("Saved preprocessor object")
            save_object(
                file_path=self.data_transformnation_config.preprocessor_obj_file_path,obj=preprocesor_obj
            )
            return (
                train_arr,
                test_arr,
                self.data_transformnation_config.preprocessor_obj_file_path
            )


        except Exception as e:
            raise CustomException(e,sys)
            

if __name__=="main":
    obj=DataIngestion()
    train_data,test_data=obj.initiate_data_ingestion()
    data_transformation=DataTransformation()
    X_train,X_test=data_transformation.initiate_data_transformation(train_data,test_data)
    