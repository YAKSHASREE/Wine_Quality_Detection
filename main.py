import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import sys
import sklearn
from sklearn.model_selection import train_test_split
from sklearn.neighbors import KNeighborsClassifier
from sklearn.metrics import confusion_matrix,accuracy_score,classification_report
import pickle
import warnings
warnings.filterwarnings('ignore')
class ML:
    def __init__(self,path):
        try:
            self.df=pd.read_csv(path)
            self.df=self.df.drop(['Id'],axis=1)
            self.X=self.df.iloc[:,:-1]
            self.y=self.df.iloc[:,-1]
            self.X_train,self.X_test,self.y_train,self.y_test=train_test_split(self.X,self.y,test_size=0.2,random_state=42)
            print(self.X.info())
        except Exception as e:
            er_type,er_msg,er_line=sys.exc_info()
            print(f"Error in Line no:{er_line.tb_lineno} Due to {er_type} and the reason was:{er_msg}")
    def training_data(self):
        try:
            self.reg=KNeighborsClassifier(n_neighbors=5)
            self.reg.fit(self.X_train,self.y_train)
            self.train_predictions=self.reg.predict(self.X_train)
            print(f"Confusion Matrix:{confusion_matrix(self.y_train,self.train_predictions)}")
            print(f"Accuracy:{accuracy_score(self.y_train,self.train_predictions)}")
            print(f"Classification Report:{classification_report(self.y_train,self.train_predictions)}")
        except Exception as e:
            er_type,er_msg,er_line=sys.exc_info()
            print(f"Error in Line no:{er_line.tb_lineno} Due to {er_type} and the reason was:{er_msg}")
    def testing_data(self):
        try:
            self.test_predictions=self.reg.predict(self.X_test)
            print(f"Confusion Matrix:{confusion_matrix(self.y_test, self.test_predictions)}")
            print(f"Accuracy:{accuracy_score(self.y_test, self.test_predictions)}")
            print(f"Classification Report:{classification_report(self.y_test, self.test_predictions)}")
        except Exception as e:
            er_type, er_msg, er_line = sys.exc_info()
            print(f"Error in Line no:{er_line.tb_lineno} Due to {er_type} and the reason was:{er_msg}")
    def model(self):
        try:
            with open("ML.pkl","wb") as f:
                pickle.dump(self.reg,f)
            with open("ML.pkl","rb") as p:
                m=pickle.load(p)
            result=m.predict([[8.0,0.50,0.30,2.2,0.080,15,40,0.9965,3.30,0.65,10.5]])[0]
            print(f"Prediction value:{result}")
        except Exception as e:
            er_type, er_msg, er_line = sys.exc_info()
            print(f"Error in Line no:{er_line.tb_lineno} Due to {er_type} and the reason was:{er_msg}")
if __name__=="__main__":
    try:
        dataset_path="WineQT.csv"
        obj=ML(dataset_path)
        obj.training_data()
        obj.testing_data()
        obj.model()
    except Exception as e:
        er_type, er_msg, er_line = sys.exc_info()
        print(f"Error in Line no:{er_line.tb_lineno} Due to {er_type} and the reason was:{er_msg}")