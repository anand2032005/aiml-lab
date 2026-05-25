from sklearn.preprocessing import StandardScaler
from sklearn.model_selection import train_test_split
from sklearn.ensemble import BaggingClassifier, AdaBoostClassifier, StackingClassifier,RandomForestClassifier
from sklearn.tree import DecisionTreeClassifier
from sklearn.linear_model import LogisticRegression
from sklearn import datasets
from sklearn.svm import SVC
from sklearn.metrics import accuracy_score,precision_score,recall_score,f1_score

iris = datasets.load_iris()
X = iris.data
y = iris.target

sc = StandardScaler()
X_train,X_test,y_train,y_test = train_test_split(X,y,test_size=0.2,random_state=42)
X_train = sc.fit_transform(X_train)
X_test = sc.transform(X_test)

rf = RandomForestClassifier(random_state=42)
dt = DecisionTreeClassifier(random_state=42)
bagging = BaggingClassifier(estimator=DecisionTreeClassifier(),random_state=42)
boosting = AdaBoostClassifier(estimator=DecisionTreeClassifier(),random_state=42)

estimators = [
    ('dt',DecisionTreeClassifier(random_state=42)),
    ('svm',SVC(probability=True,random_state=42))
]
stacking = StackingClassifier(estimators=estimators,final_estimator=LogisticRegression())

rf.fit(X_train,y_train)
dt.fit(X_train,y_train)
bagging.fit(X_train,y_train)
boosting.fit(X_train,y_train)
stacking.fit(X_train,y_train)

rf_pred = rf.predict(X_test)
dt_pred = dt.predict(X_test)
bagging_pred = bagging.predict(X_test)
boosting_pred = boosting.predict(X_test)
stacking_pred = stacking.predict(X_test)

def get_metrics(pred,model_name):
    print(f'{model_name}')
    print(f'Precision: {precision_score(y_test,pred,average='macro')}')
    print(f'Recall: {recall_score(y_test,pred,average='macro')}')
    print(f'Accuracy: {accuracy_score(y_test,pred)}')
    print(f'F1 Score: {f1_score(y_test,pred,average='macro')}')

get_metrics(rf_pred,'Random Forest')
get_metrics(dt_pred,'Decision Tree')
get_metrics(bagging_pred,'Bagging')
get_metrics(boosting_pred,'Boosting')
get_metrics(stacking_pred,'Stacking')