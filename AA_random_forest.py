import pandas as pd
import matplotlib.pyplot as plt
from sklearn.ensemble import RandomForestRegressor
from sklearn.model_selection import train_test_split
from sklearn.metrics import mean_absolute_error, r2_score
from sklearn.inspection import permutation_importance

file_path= "data/AA sens data 1.2 cleaned.csv"
df=pd.read_csv(file_path)
print("Dataset size:", df.shape)
#print(df.head())

X=df.iloc[:,0:5] #Temp, P in, condenser P, reboiler P, Reflux ratio
y=df.iloc[:,9]  #total power, dependent var


#split the data set into training and test data
X_train, X_test, y_train, y_test = train_test_split(X,y,test_size=0.2, random_state=42)

#create the random forest model
rf_model = RandomForestRegressor(n_estimators=100,random_state=42)

#fit the training data to the model
rf_model.fit(X_train,y_train)

#make predictions
y_pred = rf_model.predict(X_test)

#find the mae and r^@
mae=mean_absolute_error(y_test,y_pred)
r2=r2_score(y_test,y_pred)
#displaying mae and r^2
print("\nModel Performance:")
print("Mean Absolute Error:",mae)
print("R^2:",r2)

#find permutation feature importance
perm_importance=permutation_importance(rf_model,X_test,y_test,n_repeats=10,random_state=42, scoring="neg_mean_absolute_error")

#display permutation feature importance
print("\nFeature Importance:")
for i in range(len(X.columns)):
    print(X.columns[i], perm_importance.importances_mean[i])

    
#built in feature importance 
print("\nBuilt-In Feature importance:")
for i in range(len(X.columns)):
    print(X.columns[i], rf_model.feature_importances_[i])

    