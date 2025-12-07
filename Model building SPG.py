
#Model Building
import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_squared_error, r2_score

# Load the dataset
df = pd.read_csv(r"D:\Second project@360\New Dataset\GPVS_Faults_Final\cleaned_data.csv")

# Preprocess the data
# Assuming 'X' contains the features and 'y' contains the target variable
# Selecting relevant columns for the model
X = df[['Time', 'Ipv', 'Vpv', 'Vdc', 'ia', 'ib', 'ic', 'va', 'vb', 'vc', 'Iabc', 'If', 'Vabc', 'Vf']]
y = df['Defective_Non_Defective']

# Split the data into training and testing sets
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

#Linear regaression

# Initialize and fit the linear regression model
model1 = LinearRegression()

# Train the model using the training data
model1.fit(X_train, y_train)

# Make predictions on the test set
y_pred = model1.predict(X_test)

# Evaluate the model
mse = mean_squared_error(y_test, y_pred)
r2 = r2_score(y_test, y_pred)

print("Mean Squared Error:", mse) #0,1458
print("R^2 Score:", r2) #0.3713

#Decision Tree

from sklearn.tree import DecisionTreeClassifier
from sklearn.metrics import accuracy_score, classification_report


# Initialize and fit the decision tree classifier model
model2 = DecisionTreeClassifier()
model2.fit(X_train, y_train)

# Make predictions using the test set
y_pred = model2.predict(X_test)

# Evaluate the model
accuracy_dec = accuracy_score(y_test, y_pred)
report = classification_report(y_test, y_pred)

print("Accuracy:", accuracy_dec) #0.9696
print("\nClassification Report:\n", report)

#Random Forest

from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score, classification_report

# Initialize and fit the Random Forest classifier model
model3 = RandomForestClassifier(n_estimators=100, random_state=42)
model3.fit(X_train, y_train)

# Make predictions using the test set
y_pred = model3.predict(X_test)

# Evaluate the model
accuracy_ran = accuracy_score(y_test, y_pred)
report = classification_report(y_test, y_pred)

print("Accuracy:", accuracy_ran)  #0.9870
print("\nClassification Report:\n", report)

#Support Vector Machine(SVM)

from sklearn.svm import SVC
from sklearn.metrics import accuracy_score, classification_report

# Initialize and fit the Support Vector Machine (SVM) classifier model
model4 = SVC(kernel='linear', random_state=42)
model4.fit(X_train, y_train)

# Make predictions using the test set
y_pred = model4.predict(X_test)

# Evaluate the model
accuracy_svm = accuracy_score(y_test, y_pred)
report = classification_report(y_test, y_pred)

print("Accuracy:", accuracy_svm) #0.8457
print("\nClassification Report:\n", report)

#Naive Bayes
from sklearn.naive_bayes import GaussianNB
from sklearn.metrics import accuracy_score, classification_report

# Initialize and fit the Naive Bayes classifier model
model5 = GaussianNB()
model5.fit(X_train, y_train)

# Make predictions using the test set
y_pred = model5.predict(X_test)

# Evaluate the model
accuracy_nai = accuracy_score(y_test, y_pred)
report = classification_report(y_test, y_pred)

print("Accuracy:", accuracy_nai)
#0.60033
print("\nClassification Report:\n", report)

#Model Building with Hyperparameter Tuning
import pandas as pd
from sklearn.model_selection import train_test_split, GridSearchCV
from sklearn.linear_model import LinearRegression
from sklearn.tree import DecisionTreeClassifier
from sklearn.ensemble import RandomForestClassifier
from sklearn.svm import SVC
from sklearn.naive_bayes import GaussianNB
from sklearn.metrics import mean_squared_error, r2_score, accuracy_score, classification_report

# Load the dataset
df = pd.read_csv(r"D:\Second project@360\New Dataset\GPVS_Faults_Final\cleaned_data.csv")

# Preprocess the data
# Assuming 'X' contains the features and 'y' contains the target variable
# Selecting relevant columns for the model
X = df[['Time', 'Ipv', 'Vpv', 'Vdc', 'ia', 'ib', 'ic', 'va', 'vb', 'vc', 'Iabc', 'If', 'Vabc', 'Vf']]
y = df['Defective_Non_Defective']

# Split the data into training and testing sets
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

# Linear regression with Hyperparameter Tuning
param_grid_lr = {'fit_intercept': [True, False],
                 'positive': [True, False]}
grid_search_lr = GridSearchCV(LinearRegression(), param_grid_lr, cv=3)
grid_search_lr.fit(X_train, y_train)
best_lr_model = grid_search_lr.best_estimator_
y_pred_lr = best_lr_model.predict(X_test)
mse_lr = mean_squared_error(y_test, y_pred_lr)
r2_lr = r2_score(y_test, y_pred_lr)
print("Linear Regression - Best Parameters:", grid_search_lr.best_params_)
print("Linear Regression - Mean Squared Error:", mse_lr)  #0.14584834518451076
print("Linear Regression - R^2 Score:", r2_lr)   #0.37135623524317285, Underfitting

# Decision Tree with Hyperparameter Tuning
param_grid_dt = {'criterion': ['gini', 'entropy'],
                 'max_depth': [5, 10, 15, None],
                 'min_samples_split': [2, 5, 10],
                 'min_samples_leaf': [1, 2, 4]}
grid_search_dt = GridSearchCV(DecisionTreeClassifier(), param_grid_dt, cv=3)
grid_search_dt.fit(X_train, y_train)
best_dt_model = grid_search_dt.best_estimator_
y_pred_dt = best_dt_model.predict(X_test)
accuracy_dt = accuracy_score(y_test, y_pred_dt)
report_dt = classification_report(y_test, y_pred_dt)
print("Decision Tree - Best Parameters:", grid_search_dt.best_params_)
print("Decision Tree - Accuracy:", accuracy_dt)  #0.9711751662971175,  well-fitted or good fit
print("Decision Tree - Classification Report:\n", report_dt)

# Random Forest with Hyperparameter Tuning
param_grid_rf = {'n_estimators': [100, 200, 300],
                 'max_depth': [10, 20, 30, None],
                 'min_samples_split': [2, 5, 10],
                 'min_samples_leaf': [1, 2, 4],
                 'bootstrap': [True, False]}
grid_search_rf = GridSearchCV(RandomForestClassifier(), param_grid_rf, cv=3)
grid_search_rf.fit(X_train, y_train)
best_rf_model = grid_search_rf.best_estimator_
y_pred_rf = best_rf_model.predict(X_test)
accuracy_rf = accuracy_score(y_test, y_pred_rf)
report_rf = classification_report(y_test, y_pred_rf)
print("Random Forest - Best Parameters:", grid_search_rf.best_params_)
print("Random Forest - Accuracy:", accuracy_rf)
print("Random Forest - Classification Report:\n", report_rf)

# Support Vector Machine(SVM)
model4 = SVC(kernel='linear', random_state=42)
model4.fit(X_train, y_train)
y_pred_svm = model4.predict(X_test)
accuracy_svm = accuracy_score(y_test, y_pred_svm)
report_svm = classification_report(y_test, y_pred_svm)
print("SVM - Accuracy:", accuracy_svm)  #0.8457132298595713, Good fit
print("SVM - Classification Report:\n", report_svm)

# Naive Bayes
model5 = GaussianNB()
model5.fit(X_train, y_train)
y_pred_nai = model5.predict(X_test)
accuracy_nai = accuracy_score(y_test, y_pred_nai)
report_nai = classification_report(y_test, y_pred_nai)
print("Naive Bayes - Accuracy:", accuracy_nai)  #0.6003325942350333, Overfitting
print("Naive Bayes - Classification Report:\n", report_nai)

