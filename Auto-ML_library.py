
#Model Building with Hyperparameter Tuning
import pandas as pd
from sklearn.model_selection import train_test_split, GridSearchCV
from sklearn.linear_model import LinearRegression
from sklearn.tree import DecisionTreeClassifier
from sklearn.ensemble import RandomForestClassifier
from sklearn.svm import SVC
from sklearn.naive_bayes import GaussianNB
import xgboost as xgb
from sklearn.metrics import mean_squared_error, r2_score, accuracy_score, classification_report
import pickle
from sklearn.model_selection import train_test_split
from xgboost import XGBClassifier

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
print("Linear Regression - Mean Squared Error:", mse_lr) #0.14584834518451076
print("Linear Regression - R^2 Score:", r2_lr)  #0.37135623524317285, Underfitting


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
print("Decision Tree - Accuracy:", accuracy_dt)   #0.9711751662971175,  well-fitted or good fit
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
print("SVM - Accuracy:", accuracy_svm)   #0.8457132298595713, Good fit
print("SVM - Classification Report:\n", report_svm)

# Naive Bayes
model5 = GaussianNB()
model5.fit(X_train, y_train)
y_pred_nai = model5.predict(X_test)
accuracy_nai = accuracy_score(y_test, y_pred_nai)
report_nai = classification_report(y_test, y_pred_nai)
print("Naive Bayes - Accuracy:", accuracy_nai)  # 0.6003325942350333, Overfitting
print("Naive Bayes - Classification Report:\n", report_nai)

#XGBOOST Model
import pandas as pd
import pickle
from sklearn.model_selection import train_test_split
from xgboost import XGBClassifier

# Load the dataset
df = pd.read_csv(r"D:\Second project@360\New Dataset\GPVS_Faults_Final\cleaned_data.csv")

# Preprocess the data
# Assuming 'X' contains the features and 'y' contains the target variable
X = df[['Time', 'Ipv', 'Vpv', 'Vdc', 'ia', 'ib', 'ic', 'va', 'vb', 'vc', 'Iabc', 'If', 'Vabc', 'Vf']]
y = df['Defective_Non_Defective']

# Split the data into training and testing sets
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

# Initialize the XGBoost classifier
xgb_model = XGBClassifier()

# Train the model
xgb_model.fit(X_train, y_train)

# Evaluate the model's accuracy on the test set
y_pred = xgb_model.predict(X_test)
accuracy = accuracy_score(y_test, y_pred)
print("XGBoost Model Accuracy:", accuracy)

# Save the trained model to a pickle file
with open('xgb_model.pkl', 'wb') as f:
    pickle.dump(xgb_model, f)

#Auto-ML 
from tpot import TPOTClassifier
# Model Building
# Split data into features (X) and target variable (y)
X = df.drop(columns=['Defective_Non_Defective', 'Time'])  # Exclude 'Date' column
y = df['Defective_Non_Defective']

# Split data into training and testing sets
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

# Instantiate TPOTClassifier
tpot = TPOTClassifier(generations=5, population_size=20, verbosity=2, random_state=42, n_jobs=-1)

# Fit TPOTClassifier on the training data
tpot.fit(X_train, y_train)


'''Optimization Progress:   0%|          | 0/120 [00:00<?, ?pipeline/s]

Generation 1 - Current best internal CV score: 0.9849394891427223

Generation 2 - Current best internal CV score: 0.9849394891427223

Generation 3 - Current best internal CV score: 0.9849394891427223

Generation 4 - Current best internal CV score: 0.9854015109442361

Generation 5 - Current best internal CV score: 0.9854015109442361

Best pipeline: BernoulliNB(XGBClassifier(input_matrix, learning_rate=0.5, max_depth=4, min_child_weight=8, n_estimators=100, n_jobs=1, subsample=0.55, verbosity=0), alpha=10.0, fit_prior=False)
Out[15]: 
TPOTClassifier(generations=5, n_jobs=-1, population_size=20, random_state=42,
               verbosity=2)
C:\Users\SHREYAS\anaconda3\Lib\site-packages\tpot\builtins\__init__.py:36: UserWarning: Warning: optional dependency `torch` is not available. - skipping import of NN models.
  warnings.warn("Warning: optional dependency `torch` is not available. - skipping import of NN models.")
C:\Users\SHREYAS\anaconda3\Lib\site-packages\tpot\builtins\__init__.py:36: UserWarning: Warning: optional dependency `torch` is not available. - skipping import of NN models.
  warnings.warn("Warning: optional dependency `torch` is not available. - skipping import of NN models.")
C:\Users\SHREYAS\anaconda3\Lib\site-packages\tpot\builtins\__init__.py:36: UserWarning: Warning: optional dependency `torch` is not available. - skipping import of NN models.
  warnings.warn("Warning: optional dependency `torch` is not available. - skipping import of NN models.")
C:\Users\SHREYAS\anaconda3\Lib\site-packages\tpot\builtins\__init__.py:36: UserWarning: Warning: optional dependency `torch` is not available. - skipping import of NN models.
  warnings.warn("Warning: optional dependency `torch` is not available. - skipping import of NN models.")
C:\Users\SHREYAS\anaconda3\Lib\site-packages\tpot\builtins\__init__.py:36: UserWarning: Warning: optional dependency `torch` is not available. - skipping import of NN models.
  warnings.warn("Warning: optional dependency `torch` is not available. - skipping import of NN models.")
C:\Users\SHREYAS\anaconda3\Lib\site-packages\tpot\builtins\__init__.py:36: UserWarning: Warning: optional dependency `torch` is not available. - skipping import of NN models.
  warnings.warn("Warning: optional dependency `torch` is not available. - skipping import of NN models.")
C:\Users\SHREYAS\anaconda3\Lib\site-packages\tpot\builtins\__init__.py:36: UserWarning: Warning: optional dependency `torch` is not available. - skipping import of NN models.
  warnings.warn("Warning: optional dependency `torch` is not available. - skipping import of NN models.")
C:\Users\SHREYAS\anaconda3\Lib\site-packages\tpot\builtins\__init__.py:36: UserWarning: Warning: optional dependency `torch` is not available. - skipping import of NN models.
  warnings.warn("Warning: optional dependency `torch` is not available. - skipping import of NN models.")'''
  
# Evaluate TPOTClassifier on the testing data
accuracy = tpot.score(X_test, y_test)
print("Accuracy:", accuracy)

# Export the pipeline as a Python script
tpot.export('tpot_pipeline.py')

import pickle

# Assuming best_model is your best-performing model
best_model = tpot.fitted_pipeline_

# Save the model to a file
with open('best_model.pkl', 'wb') as f:
    pickle.dump(best_model, f)
    

decision_tree_model=accuracy_dt

with open('decision_tree_model.pkl', 'wb') as f:
    pickle.dump(accuracy_dt, f)    

