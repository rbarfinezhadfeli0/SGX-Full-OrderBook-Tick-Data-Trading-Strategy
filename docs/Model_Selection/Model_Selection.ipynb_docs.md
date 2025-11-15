# Documentation: Model_Selection.ipynb

## File Metadata
- **File Path**: `Model_Selection/Model_Selection.ipynb`
- **File Size**: 892,403 bytes
- **File Type**: .ipynb
- **Last Modified**: 2025-11-15T09:46:06.341622

## Overview

This file is part of the SGX Full OrderBook Tick Data Trading Strategy repository.

### Notebook Type: Jupyter Notebook

#### Purpose
Model_Selection.ipynb is a Jupyter notebook containing executable Python code and markdown documentation.

#### Structure
- **Total Cells**: 33
- **Code Cells**: 21
- **Markdown Cells**: 12

#### Content Summary

**Cell 1 (Markdown)**: ### Modeling High-Frequency Limit Order Book Dynamics Using Machine Learning ...

**Cell 2 (Code)**:
```python
%pylab inline
import pandas as pd
import numpy as np
import time
from sklearn.grid_search import GridSearchCV
from sklearn.ensemble import (RandomForestClassifier, ExtraTreesClassifier, AdaBoostClassi
```

**Cell 3 (Code)**:
```python
def read_csv(day_trade):
    data_up = []
    data_down = []
    path = '/home/rory/Demo/Data_Transformation/Train_Test_Builder/order_book_3_2014'
    for j,i in enumerate(day_trade):
        for k in
```

**Cell 4 (Markdown)**: ### Example : 2014/1/2 ...

**Cell 5 (Code)**:
```python
day_trade = [[2]]
```

**Cell 6 (Code)**:
```python
data_2014_up, data_2014_down = read_csv(day_trade)
```

**Cell 7 (Markdown)**: ### Column = 0 : label[0 : not traded,1 : traded] & Column = 1~ : Features values ...

**Cell 8 (Code)**:
```python
data_2014_up[0].head(10)
```

**Cell 9 (Markdown)**: ### Machine learning algorithms...

**Cell 10 (Code)**:
```python
models = {
    'RandomForestClassifier': RandomForestClassifier(random_state = 0),
    'ExtraTreesClassifier': ExtraTreesClassifier(random_state = 0),
    'AdaBoostClassifier': AdaBoostClassifier(base
```


... and 23 more cells.


#### Key Functions and Classes

**Functions**:
- `read_csv()`
- `__init__()`
- `Grid_fit()`
- `model_fit()`
- `pipline()`
- `set_list()`
- `set_list_day()`
- `score_summary()`
- `print_()`

**Classes**:
- `Model_Selection`


#### Usage

This notebook can be executed in Jupyter Lab or Jupyter Notebook:

```bash
jupyter notebook Model_Selection.ipynb
```

#### Dependencies

Common dependencies used in this notebook (detected from imports):

- `DecisionTreeClassifier`
- `GridSearchCV`
- `LogisticRegression`
- `SVC`
- `metrics`
- `numpy`
- `pandas`
- `sklearn`
- `time`



---

## Detailed Cell-by-Cell Analysis

This section provides an in-depth analysis of each cell in the notebook,
including code explanation, purpose, inputs, outputs, and usage patterns.

### Cell 1

**Type**: Markdown Cell

**Content**:

### Modeling High-Frequency Limit Order Book Dynamics Using Machine Learning 

---

### Cell 2

**Type**: Code Cell

**Purpose**: 
This cell imports necessary libraries and dependencies for the notebook.

**Imported Modules**:
- `LogisticRegression`: Used for specialized functionality
- `sklearn`: Machine learning library
- `numpy`: Numerical computing library for array operations
- `pandas`: Data manipulation and analysis library
- `time`: Used for specialized functionality
- `metrics`: Used for specialized functionality
- `SVC`: Used for specialized functionality
- `GridSearchCV`: Used for specialized functionality
- `DecisionTreeClassifier`: Used for specialized functionality

**Source Code**:
```python
%pylab inline
import pandas as pd
import numpy as np
import time
from sklearn.grid_search import GridSearchCV
from sklearn.ensemble import (RandomForestClassifier, ExtraTreesClassifier, AdaBoostClassifier,\
                              GradientBoostingClassifier)
from sklearn.tree import DecisionTreeClassifier
from sklearn.svm import SVC
from sklearn import metrics
from sklearn.linear_model import LogisticRegression
```

**Detailed Explanation**:

Line 1: `%pylab inline`

Line 2: `import pandas as pd`

Line 3: `import numpy as np`

Line 4: `import time`

Line 5: `from sklearn.grid_search import GridSearchCV`

Line 6: `from sklearn.ensemble import (RandomForestClassifier, ExtraT...`

Line 7: `GradientBoostingClassifier)`

Line 8: `from sklearn.tree import DecisionTreeClassifier`

Line 9: `from sklearn.svm import SVC`

Line 10: `from sklearn import metrics`

Line 11: `from sklearn.linear_model import LogisticRegression`

**Cell Outputs**:
- Output type: stream

---

### Cell 3

**Type**: Code Cell

**Purpose**: 
This cell defines the function `read_csv`.

**Function Signature**: `read_csv(day_trade)`

**Parameters**:
- `day_trade`: Input parameter

**Functionality**: Returns computed result. Iterates over data. Works with pandas DataFrames. 

**Source Code**:
```python
def read_csv(day_trade):
    data_up = []
    data_down = []
    path = '/home/rory/Demo/Data_Transformation/Train_Test_Builder/order_book_3_2014'
    for j,i in enumerate(day_trade):
        for k in range(0,len(i),1):
            path_up = path + '_' + str(j+1) + '_' + str(i[k]) + '_' + 'UP' + '.csv'
            path_down = path + '_' + str(j+1) + '_' + str(i[k]) + '_' + 'DOWN' + '.csv'
            data_up.append(pd.read_csv(path_up))
            data_down.append(pd.read_csv(path_down))
            #print path_down
    return data_up,data_down
```

**Detailed Explanation**:

Line 1: `def read_csv(day_trade):`

Line 2: `data_up = []`
  - Variable assignment or computation

Line 3: `data_down = []`
  - Variable assignment or computation

Line 4: `path = '/home/rory/Demo/Data_Transformation/Train_Test_Build...`
  - Variable assignment or computation

Line 5: `for j,i in enumerate(day_trade):`
  - Loop iteration begins

Line 6: `for k in range(0,len(i),1):`
  - Loop iteration begins

Line 7: `path_up = path + '_' + str(j+1) + '_' + str(i[k]) + '_' + 'U...`
  - Variable assignment or computation

Line 8: `path_down = path + '_' + str(j+1) + '_' + str(i[k]) + '_' + ...`
  - Variable assignment or computation

Line 9: `data_up.append(pd.read_csv(path_up))`

Line 10: `data_down.append(pd.read_csv(path_down))`

Line 12: `return data_up,data_down`
  - Returns value from function

---

### Cell 4

**Type**: Markdown Cell

**Content**:

### Example : 2014/1/2 

---

### Cell 5

**Type**: Code Cell

**Purpose**: 
This cell executes code logic.

**Source Code**:
```python
day_trade = [[2]]
```

**Detailed Explanation**:

Line 1: `day_trade = [[2]]`
  - Variable assignment or computation

---

### Cell 6

**Type**: Code Cell

**Purpose**: 
This cell executes code logic.

**Source Code**:
```python
data_2014_up, data_2014_down = read_csv(day_trade)
```

**Detailed Explanation**:

Line 1: `data_2014_up, data_2014_down = read_csv(day_trade)`
  - Variable assignment or computation

---

### Cell 7

**Type**: Markdown Cell

**Content**:

### Column = 0 : label[0 : not traded,1 : traded] & Column = 1~ : Features values 

---

### Cell 8

**Type**: Code Cell

**Purpose**: 
This cell executes code logic.

**Source Code**:
```python
data_2014_up[0].head(10)
```

**Detailed Explanation**:

Line 1: `data_2014_up[0].head(10)`

**Cell Outputs**:
- Output type: execute_result

---

### Cell 9

**Type**: Markdown Cell

**Content**:

### Machine learning algorithms

---

### Cell 10

**Type**: Code Cell

**Purpose**: 
This cell executes code logic.

**Source Code**:
```python
models = {
    'RandomForestClassifier': RandomForestClassifier(random_state = 0),
    'ExtraTreesClassifier': ExtraTreesClassifier(random_state = 0),
    'AdaBoostClassifier': AdaBoostClassifier(base_estimator = DecisionTreeClassifier(),\
                                             n_estimators = 10,random_state = 0),
    'GradientBoostingClassifier': GradientBoostingClassifier(random_state = 0),
    'SVC': SVC(probability=True,random_state = 0),
}
```

**Detailed Explanation**:

Line 1: `models = {`
  - Variable assignment or computation

Line 2: `'RandomForestClassifier': RandomForestClassifier(random_stat...`
  - Variable assignment or computation

Line 3: `'ExtraTreesClassifier': ExtraTreesClassifier(random_state = ...`
  - Variable assignment or computation

Line 4: `'AdaBoostClassifier': AdaBoostClassifier(base_estimator = De...`
  - Variable assignment or computation

Line 5: `n_estimators = 10,random_state = 0),`
  - Variable assignment or computation

Line 6: `'GradientBoostingClassifier': GradientBoostingClassifier(ran...`
  - Variable assignment or computation

Line 7: `'SVC': SVC(probability=True,random_state = 0),`
  - Variable assignment or computation

Line 8: `}`

---

### Cell 11

**Type**: Markdown Cell

**Content**:

### Grids for Hyperparameter Tuning

---

### Cell 12

**Type**: Code Cell

**Purpose**: 
This cell executes code logic.

**Source Code**:
```python
model_grid_params = {
    'RandomForestClassifier': {'max_features':[None],'n_estimators':[10],'max_depth':[10],\
                               'min_samples_split':[2],'criterion':['entropy'],\
                               'min_samples_leaf':[3]},
    'ExtraTreesClassifier': {'max_features':[None],'n_estimators':[10],'max_depth':[10],\
                             'min_samples_split':[2],'criterion':['entropy'],\
                             'min_samples_leaf':[3]},
    'AdaBoostClassifier': {"base_estimator__criterion" : ["entropy"],\
                           "base_estimator__max_depth": [None],\
                           "base_estimator__min_samples_leaf" : [3],\
                           "base_estimator__min_samples_split" : [2],\
                           "base_estimator__max_features" : [None]},
    'GradientBoostingClassifier': {'max_features':[None],'n_estimators':[10],'max_depth':[10],\
                                   'min_samples_split':[2],'min_samples_leaf':[3],\
                                   'learning_rate':[0.1],'subsample':[1.0]},
    'SVC': [{'kernel':['rbf'],'gamma':[1e-1],'C':[1]},\
            {'kernel':['linear'],'C':[1,10]}]
}
```

**Detailed Explanation**:

Line 1: `model_grid_params = {`
  - Variable assignment or computation

Line 2: `'RandomForestClassifier': {'max_features':[None],'n_estimato...`

Line 3: `'min_samples_split':[2],'criterion':['entropy'],\`

Line 4: `'min_samples_leaf':[3]},`

Line 5: `'ExtraTreesClassifier': {'max_features':[None],'n_estimators...`

Line 6: `'min_samples_split':[2],'criterion':['entropy'],\`

Line 7: `'min_samples_leaf':[3]},`

Line 8: `'AdaBoostClassifier': {"base_estimator__criterion" : ["entro...`

Line 9: `"base_estimator__max_depth": [None],\`

Line 10: `"base_estimator__min_samples_leaf" : [3],\`

Line 11: `"base_estimator__min_samples_split" : [2],\`

Line 12: `"base_estimator__max_features" : [None]},`

Line 13: `'GradientBoostingClassifier': {'max_features':[None],'n_esti...`

Line 14: `'min_samples_split':[2],'min_samples_leaf':[3],\`

Line 15: `'learning_rate':[0.1],'subsample':[1.0]},`

Line 16: `'SVC': [{'kernel':['rbf'],'gamma':[1e-1],'C':[1]},\`

Line 17: `{'kernel':['linear'],'C':[1,10]}]`

Line 18: `}`

---

### Cell 13

**Type**: Markdown Cell

**Content**:

### Model Selection Pipline

---

### Cell 14

**Type**: Code Cell

**Purpose**: 
This cell imports necessary libraries and dependencies for the notebook.

**Imported Modules**:

**Source Code**:
```python
class Model_Selection:
    
    def __init__(self,models,model_grid_params,data_2014,latest_sec,pred_sec,day):
        
        self.models = models
        self.model_grid = model_grid_params
        self.data_2014 = data_2014
        self.latest_sec = latest_sec
        self.pred_sec = pred_sec
        self.day = day
        self.keys = models.keys()
        self.best_score = {}
        self.grid = {}
        self.predict_values = {}
        self.cv_acc = {}
        self.acc = {}
        self.fscore = {}
        self.true_values = {}
        self.predict_values_day = {}
        self.cv_acc_day = {}
        self.acc_day = {}
        self.fscore_day = {}
        self.true_values_day = {}
        self.summary_day = []
        
    def Grid_fit(self,X_train,y_train,cv = 5,scoring = 'accuracy'):
        
        for key in self.keys:
            print "Running GridSearchCV for %s." %(key)
            model = self.models[key]
            model_grid = self.model_grid[key]
            Grid = GridSearchCV(model, model_grid, cv = cv, scoring = scoring)
            Grid.fit(X_train,y_train) 
            self.grid[key] = Grid
            print Grid.best_params_
            print 'CV Best Score = %s'%(Grid.best_score_)
            self.cv_acc[key].append(Grid.best_score_)  
    
    def model_fit(self,X_train, y_train, X_test, y_test):
        
        for key in self.keys:
            print "Running training & testing for %s." %(key)
            model = self.models[key]
            model.set_params(**self.grid[key].best_params_)
            model.fit(X_train, y_train)
            predictions = model.predict(X_test)
            #print 'Prediction latest 15 second = %s'%(predictions)
            self.predict_values[key].append(predictions.tolist())
            self.true_values[key].append(y_test.tolist())
            acc = metrics.accuracy_score(y_test,predictions)
            f_score = metrics.f1_score(y_test,predictions)
            print 'Accuracy = %s'%(acc)
            self.acc[key].append(acc)
            self.fscore[key].append(f_score)
            
            if key == 'SVC':
                if self.grid[key].best_params_.values()[0] == 'linear':
                    feature_imp = dict(zip([i for i in range(0,64,1)],model.coef_[0]))
                    Top_five = sorted(feature_imp.items(),key = lambda x : x[1] , reverse=True)[0:5]
                    #print 'Kernel is linear and top five importance features = %s'%(Top_five)
                else:
                    #print 'Kernel is rbf'
                    pass
            else: 
                feature_imp = dict(zip([i for i in range(0,64,1)],model.feature_importances_))
                Top_five = sorted(feature_imp.items(),key = lambda x : x[1] , reverse=True)[0:5]
                #print 'Top five importance features = %s'%(Top_five)
                pass

    def pipline(self):
        
        self.set_list_day() # store day values
        for day in range(0,self.day,1):
            self.set_list() # store values
            print 'Day = %s'%(day+1)
            for i in range(0,10,self.pred_sec):#9000-self.latest_sec-600,self.pred_sec):
                
                print '--------------------Rolling Window Time = %s--------------------'%(i/pred_sec)
                # Train data
                data_train = self.data_2014[day][i:i+self.latest_sec]
                X_train = data_train.drop(['0'],axis=1)#,'65','66','67'],axis=1)
                y_train = data_train['0']

                # Test data
                data_test = self.data_2014[day][i + self.latest_sec:i + self.latest_sec + self.pred_sec]
                X_test = data_test.drop(['0'],axis=1)#,'65','66','67'],axis=1)
                y_test = data_test['0']
                
                #start = time.time()
                self.Grid_fit(X_train, y_train, cv = 5, scoring = 'accuracy')
                self.model_fit(X_train, y_train,X_test,y_test)
                #end = time.time()
                #print 'Total Time = %s'%(end - start)
                
            for key in self.keys:
                
                self.cv_acc_day[key].append(self.cv_acc[key])
                self.acc_day[key].append(self.acc[key])
                self.fscore_day[key].append(self.fscore[key])
                self.true_values_day[key].append(self.true_values[key])
                self.predict_values_day[key].append(self.predict_values[key])
            
            self.summary_day.append(self.score_summary(sort_by = 'Accuracy_mean'))
    
    def set_list(self):
        
        for key in self.keys:
            self.predict_values[key] = []
            self.cv_acc[key] = []
            self.acc[key] = []
            self.fscore[key] = []
            self.true_values[key] = []
            
    def set_list_day(self):
        
        for key in self.keys:
            self.predict_values_day[key] = []
            self.cv_acc_day[key] = []
            self.acc_day[key] = []
            self.fscore_day[key] = []
            self.true_values_day[key] = []
            
    def score_summary(self,sort_by):
        
        summary = pd.concat([pd.DataFrame(self.acc.keys()),pd.DataFrame(map(lambda x: mean(self.acc[x]), self.acc)),\
                             pd.DataFrame(map(lambda x: std(self.acc[x]), self.acc)),\
                             pd.DataFrame(map(lambda x: max(self.acc[x]), self.acc)),\
                             pd.DataFrame(map(lambda x: min(self.acc[x]), self.acc)),\
                             pd.DataFrame(map(lambda x: mean(self.fscore[x]), self.fscore))],axis=1)
        summary.columns = ['Estimator','Accuracy_mean','Accuracy_std','Accuracy_max','Accuracy_min','F_score']
        summary.index.rename('Ranking', inplace=True)
        return summary.sort_values(by = [sort_by], ascending=False)
          
    def print_(self):
        print self.predict_values

```

**Detailed Explanation**:

Line 1: `class Model_Selection:`

Line 3: `def __init__(self,models,model_grid_params,data_2014,latest_...`

Line 5: `self.models = models`
  - Variable assignment or computation

Line 6: `self.model_grid = model_grid_params`
  - Variable assignment or computation

Line 7: `self.data_2014 = data_2014`
  - Variable assignment or computation

Line 8: `self.latest_sec = latest_sec`
  - Variable assignment or computation

Line 9: `self.pred_sec = pred_sec`
  - Variable assignment or computation

Line 10: `self.day = day`
  - Variable assignment or computation

Line 11: `self.keys = models.keys()`
  - Variable assignment or computation

Line 12: `self.best_score = {}`
  - Variable assignment or computation

Line 13: `self.grid = {}`
  - Variable assignment or computation

Line 14: `self.predict_values = {}`
  - Variable assignment or computation

Line 15: `self.cv_acc = {}`
  - Variable assignment or computation

Line 16: `self.acc = {}`
  - Variable assignment or computation

Line 17: `self.fscore = {}`
  - Variable assignment or computation

Line 18: `self.true_values = {}`
  - Variable assignment or computation

Line 19: `self.predict_values_day = {}`
  - Variable assignment or computation

Line 20: `self.cv_acc_day = {}`
  - Variable assignment or computation

... and 116 more lines

---

### Cell 15

**Type**: Code Cell

**Purpose**: 
This cell executes code logic.

**Source Code**:
```python
latest_sec = 60 * 30
pred_sec = 10
day = 1
data_2014_up, data_2014_down = read_csv(day_trade)
data_2014 = data_2014_up
pip = Model_Selection(models,model_grid_params,data_2014,latest_sec,pred_sec,day)
```

**Detailed Explanation**:

Line 1: `latest_sec = 60 * 30`
  - Variable assignment or computation

Line 2: `pred_sec = 10`
  - Variable assignment or computation

Line 3: `day = 1`
  - Variable assignment or computation

Line 4: `data_2014_up, data_2014_down = read_csv(day_trade)`
  - Variable assignment or computation

Line 5: `data_2014 = data_2014_up`
  - Variable assignment or computation

Line 6: `pip = Model_Selection(models,model_grid_params,data_2014,lat...`
  - Variable assignment or computation

---

### Cell 16

**Type**: Markdown Cell

**Content**:

### Start Machine Learning Pipline

---

### Cell 17

**Type**: Code Cell

**Purpose**: 
This cell executes code logic.

**Source Code**:
```python
start = time.time()
pip.pipline()
end = time.time()
print 'Total Time = %s'%(end-start)
```

**Detailed Explanation**:

Line 1: `start = time.time()`
  - Variable assignment or computation

Line 2: `pip.pipline()`

Line 3: `end = time.time()`
  - Variable assignment or computation

Line 4: `print 'Total Time = %s'%(end-start)`
  - Variable assignment or computation

**Cell Outputs**:
- Output type: stream

---

### Cell 18

**Type**: Markdown Cell

**Content**:

### Metrics 

---

### Cell 19

**Type**: Code Cell

**Purpose**: 
This cell executes code logic.

**Source Code**:
```python
pip.summary_day[0]#.reset_index(drop = True)
```

**Detailed Explanation**:

Line 1: `pip.summary_day[0]#.reset_index(drop = True)`
  - Variable assignment or computation

**Cell Outputs**:
- Output type: execute_result

---

### Cell 20

**Type**: Code Cell

**Purpose**: 
This cell executes code logic.

**Source Code**:
```python
pip.summary_day[1]#.reset_index(drop = True)
```

**Detailed Explanation**:

Line 1: `pip.summary_day[1]#.reset_index(drop = True)`
  - Variable assignment or computation

**Cell Outputs**:
- Output type: execute_result

---

### Cell 21

**Type**: Code Cell

**Purpose**: 
This cell executes code logic.

**Source Code**:
```python
pip.summary_day[2]#.reset_index(drop = True)
```

**Detailed Explanation**:

Line 1: `pip.summary_day[2]#.reset_index(drop = True)`
  - Variable assignment or computation

**Cell Outputs**:
- Output type: execute_result

---

### Cell 22

**Type**: Code Cell

**Purpose**: 
This cell executes code logic.

**Source Code**:
```python
sns.set_style("whitegrid")
plt.figure(figsize = (18,6))
color_ = ['r','b']
plot(data_2014[1]['66'],label = 'Best Ask',color = color_[1])
plot(data_2014[1]['67'],label = 'Best Bid',color = color_[0])
plt.legend(loc=0)
plt.xlabel('Time(s)',size = 15)
plt.ylabel('Price',size = 15)
```

**Detailed Explanation**:

Line 1: `sns.set_style("whitegrid")`

Line 2: `plt.figure(figsize = (18,6))`
  - Variable assignment or computation

Line 3: `color_ = ['r','b']`
  - Variable assignment or computation

Line 4: `plot(data_2014[1]['66'],label = 'Best Ask',color = color_[1]...`
  - Variable assignment or computation

Line 5: `plot(data_2014[1]['67'],label = 'Best Bid',color = color_[0]...`
  - Variable assignment or computation

Line 6: `plt.legend(loc=0)`
  - Variable assignment or computation

Line 7: `plt.xlabel('Time(s)',size = 15)`
  - Variable assignment or computation

Line 8: `plt.ylabel('Price',size = 15)`
  - Variable assignment or computation

**Cell Outputs**:
- Output type: execute_result
- Output type: display_data

---

### Cell 23

**Type**: Markdown Cell

**Content**:

### Accuracy in one day

---

### Cell 24

**Type**: Code Cell

**Purpose**: 
This cell executes code logic.

**Source Code**:
```python
sns.set_style("whitegrid")
plt.figure(figsize = (18,6))
color = []
for key in pip.keys:
    plot(np.array(pip.acc_day[key])[0],'-o',label = key,lw = 1,markersize = 3)
    plt.legend(loc=0)
plt.ylim(-0.5,1.5)
plt.legend(loc=0)
plt.xlabel('Rolling Window Numbers',size = 15)
plt.ylabel('Accuracy',size = 15)
```

**Detailed Explanation**:

Line 1: `sns.set_style("whitegrid")`

Line 2: `plt.figure(figsize = (18,6))`
  - Variable assignment or computation

Line 3: `color = []`
  - Variable assignment or computation

Line 4: `for key in pip.keys:`
  - Loop iteration begins

Line 5: `plot(np.array(pip.acc_day[key])[0],'-o',label = key,lw = 1,m...`
  - Variable assignment or computation

Line 6: `plt.legend(loc=0)`
  - Variable assignment or computation

Line 7: `plt.ylim(-0.5,1.5)`

Line 8: `plt.legend(loc=0)`
  - Variable assignment or computation

Line 9: `plt.xlabel('Rolling Window Numbers',size = 15)`
  - Variable assignment or computation

Line 10: `plt.ylabel('Accuracy',size = 15)`
  - Variable assignment or computation

**Cell Outputs**:
- Output type: execute_result
- Output type: display_data

---

### Cell 25

**Type**: Markdown Cell

**Content**:

### Cross Validation 

---

### Cell 26

**Type**: Code Cell

**Purpose**: 
This cell executes code logic.

**Source Code**:
```python
sns.set_style("whitegrid")
plt.figure(figsize = (18,6))
color_ = ['r','orange','y','g','b']
for index,key in enumerate(pip.keys):
    plot(np.array(pip.cv_acc_day[key])[0],'-o',label = key,color = color_[index],lw = 1,markersize = 3)
#plot(best_cv_score,'-v',label = 'Best cv 5 folds score',color = 'violet',lw = 1,markersize = 6)
plt.legend(loc=0)
plt.xlabel('Rolling Window Numbers',size = 15)
plt.ylabel('CV Mean Accuracy',size = 15)
```

**Detailed Explanation**:

Line 1: `sns.set_style("whitegrid")`

Line 2: `plt.figure(figsize = (18,6))`
  - Variable assignment or computation

Line 3: `color_ = ['r','orange','y','g','b']`
  - Variable assignment or computation

Line 4: `for index,key in enumerate(pip.keys):`
  - Loop iteration begins

Line 5: `plot(np.array(pip.cv_acc_day[key])[0],'-o',label = key,color...`
  - Variable assignment or computation

Line 7: `plt.legend(loc=0)`
  - Variable assignment or computation

Line 8: `plt.xlabel('Rolling Window Numbers',size = 15)`
  - Variable assignment or computation

Line 9: `plt.ylabel('CV Mean Accuracy',size = 15)`
  - Variable assignment or computation

**Cell Outputs**:
- Output type: execute_result
- Output type: display_data

---

### Cell 27

**Type**: Markdown Cell

**Content**:

### Best Model

---

### Cell 28

**Type**: Code Cell

**Purpose**: 
This cell executes code logic.

**Source Code**:
```python
sns.set_style("whitegrid")
plt.figure(figsize = (18,6))
plot(best_cv_score,'-o',label = 'Best cv 5 folds score',color = 'violet',lw = 1,markersize = 5)
plt.legend(loc=0)
plt.xlabel('Rolling Window Numbers',size = 15)
plt.ylabel('CV Mean Accuracy',size = 15)
```

**Detailed Explanation**:

Line 1: `sns.set_style("whitegrid")`

Line 2: `plt.figure(figsize = (18,6))`
  - Variable assignment or computation

Line 3: `plot(best_cv_score,'-o',label = 'Best cv 5 folds score',colo...`
  - Variable assignment or computation

Line 4: `plt.legend(loc=0)`
  - Variable assignment or computation

Line 5: `plt.xlabel('Rolling Window Numbers',size = 15)`
  - Variable assignment or computation

Line 6: `plt.ylabel('CV Mean Accuracy',size = 15)`
  - Variable assignment or computation

**Cell Outputs**:
- Output type: execute_result
- Output type: display_data

---

### Cell 29

**Type**: Code Cell

**Purpose**: 
This cell executes code logic.

**Source Code**:
```python
sns.set_style("whitegrid")
plt.figure(figsize = (18,6))
color_ = ['r','orange','y','g','b']
for index,key in enumerate(pip.keys):
    plot(np.array(pip.cv_acc_day[key])[0][0:250],'-o',label = key,color = color_[index],lw = 1,markersize = 5)
#plot(best_cv_score,'-v',label = 'Best cv 5 folds score',color = 'violet',lw = 1,markersize = 6)
plt.legend(loc=0)
plt.xlabel('Rolling Window Numbers',size = 15)
plt.ylabel('CV Mean Accuracy',size = 15)
plt.ylim(0.55,1)
```

**Detailed Explanation**:

Line 1: `sns.set_style("whitegrid")`

Line 2: `plt.figure(figsize = (18,6))`
  - Variable assignment or computation

Line 3: `color_ = ['r','orange','y','g','b']`
  - Variable assignment or computation

Line 4: `for index,key in enumerate(pip.keys):`
  - Loop iteration begins

Line 5: `plot(np.array(pip.cv_acc_day[key])[0][0:250],'-o',label = ke...`
  - Variable assignment or computation

Line 7: `plt.legend(loc=0)`
  - Variable assignment or computation

Line 8: `plt.xlabel('Rolling Window Numbers',size = 15)`
  - Variable assignment or computation

Line 9: `plt.ylabel('CV Mean Accuracy',size = 15)`
  - Variable assignment or computation

Line 10: `plt.ylim(0.55,1)`

**Cell Outputs**:
- Output type: execute_result
- Output type: display_data

---

### Cell 30

**Type**: Code Cell

**Purpose**: 
This cell executes code logic.

**Source Code**:
```python
sns.set_style("whitegrid")
plt.figure(figsize = (18,6))
plot(best_cv_score[0:250],'-o',label = 'Best cv 5 folds score',color = 'violet',lw = 1,markersize = 5)
plt.legend(loc=0)
plt.xlabel('Rolling Window Numbers',size = 15)
plt.ylabel('CV Mean Accuracy',size = 15)
plt.ylim(0.55,1)
```

**Detailed Explanation**:

Line 1: `sns.set_style("whitegrid")`

Line 2: `plt.figure(figsize = (18,6))`
  - Variable assignment or computation

Line 3: `plot(best_cv_score[0:250],'-o',label = 'Best cv 5 folds scor...`
  - Variable assignment or computation

Line 4: `plt.legend(loc=0)`
  - Variable assignment or computation

Line 5: `plt.xlabel('Rolling Window Numbers',size = 15)`
  - Variable assignment or computation

Line 6: `plt.ylabel('CV Mean Accuracy',size = 15)`
  - Variable assignment or computation

Line 7: `plt.ylim(0.55,1)`

**Cell Outputs**:
- Output type: execute_result
- Output type: display_data

---

### Cell 31

**Type**: Markdown Cell

**Content**:

### Profit & Loss

---

### Cell 32

**Type**: Code Cell

**Purpose**: 
This cell executes code logic.

**Source Code**:
```python
# compute cum_profit and Best_cv_score
dict_ = {}
dict_['cum_profit'] = []
dict_['Best_cv_score'] = []

for day in range(0,1,1):
    cum_profit_label = []
    cum_profit = []
    best_cv_score = []
    spread = 0.2 * data_2014[day]['65'][1800:][9::10].values
    loss = 0.2*(data_2014[0]['67'][1800:9000-600][9::10].values - data_2014[day]['67'][1800+600:9000][9::10].values)
    for j in range(0,len(pip.cv_acc_day.values()[0][day]),1):
        max_al = {}
        for i in range(0,len(pip.keys),1):
            max_al[pip.keys[i]] = np.array(pip.cv_acc_day[pip.keys[i]])[day][j]
        # select best algorithm in cv = 5    
        top_cv_acc = sorted(max_al.items(),key = lambda x : x[1], reverse = True)[0:1][0]
        best_cv_score.append(top_cv_acc[1])
        submission = pip.predict_values_day[top_cv_acc[0]][day][j][-1]
        true_value = pip.true_values_day[top_cv_acc[0]][day][j][-1]

        if submission == true_value:
            if submission == 1:
                cum_profit_label.append(1)
                cum_profit.append(spread[j])
            elif submission == 0:
                cum_profit_label.append(0)
                cum_profit.append(0)
        elif submission != true_value:
            if submission == 1:
                cum_profit_label.append(-1)
                cum_profit.append(loss[j])
            elif submission == 0:
                cum_profit_label.append(0)
                cum_profit.append(0)
                
    dict_['cum_profit'].append(cum_profit)
    dict_['Best_cv_score'].append(best_cv_score)
```

**Detailed Explanation**:

Line 2: `dict_ = {}`
  - Variable assignment or computation

Line 3: `dict_['cum_profit'] = []`
  - Variable assignment or computation

Line 4: `dict_['Best_cv_score'] = []`
  - Variable assignment or computation

Line 6: `for day in range(0,1,1):`
  - Loop iteration begins

Line 7: `cum_profit_label = []`
  - Variable assignment or computation

Line 8: `cum_profit = []`
  - Variable assignment or computation

Line 9: `best_cv_score = []`
  - Variable assignment or computation

Line 10: `spread = 0.2 * data_2014[day]['65'][1800:][9::10].values`
  - Variable assignment or computation

Line 11: `loss = 0.2*(data_2014[0]['67'][1800:9000-600][9::10].values ...`
  - Variable assignment or computation

Line 12: `for j in range(0,len(pip.cv_acc_day.values()[0][day]),1):`
  - Loop iteration begins

Line 13: `max_al = {}`
  - Variable assignment or computation

Line 14: `for i in range(0,len(pip.keys),1):`
  - Loop iteration begins

Line 15: `max_al[pip.keys[i]] = np.array(pip.cv_acc_day[pip.keys[i]])[...`
  - Variable assignment or computation

Line 17: `top_cv_acc = sorted(max_al.items(),key = lambda x : x[1], re...`
  - Variable assignment or computation

Line 18: `best_cv_score.append(top_cv_acc[1])`

Line 19: `submission = pip.predict_values_day[top_cv_acc[0]][day][j][-...`
  - Variable assignment or computation

Line 20: `true_value = pip.true_values_day[top_cv_acc[0]][day][j][-1]`
  - Variable assignment or computation

... and 18 more lines

---

### Cell 33

**Type**: Code Cell

**Purpose**: 
This cell executes code logic.

**Source Code**:
```python
sns.set_style("whitegrid")
plt.figure(figsize = (20,8))
plt.subplot(211)
plot(cum_profit,'-o',label = 'Profit & Loss',lw = 1,markersize = 3)
plt.ylabel('Tick',size = 15)
plt.legend(loc=0)
plt.ylim(-7.5,2.5)
plt.subplot(212)
plot(cumsum(cum_profit),'-o',label = 'Cum Profit',lw = 1,markersize = 2)
plt.legend(loc=0)
plt.xlabel('Rolling Window Numbers',size = 15)
plt.ylabel('Profit',size = 15)
```

**Detailed Explanation**:

Line 1: `sns.set_style("whitegrid")`

Line 2: `plt.figure(figsize = (20,8))`
  - Variable assignment or computation

Line 3: `plt.subplot(211)`

Line 4: `plot(cum_profit,'-o',label = 'Profit & Loss',lw = 1,markersi...`
  - Variable assignment or computation

Line 5: `plt.ylabel('Tick',size = 15)`
  - Variable assignment or computation

Line 6: `plt.legend(loc=0)`
  - Variable assignment or computation

Line 7: `plt.ylim(-7.5,2.5)`

Line 8: `plt.subplot(212)`

Line 9: `plot(cumsum(cum_profit),'-o',label = 'Cum Profit',lw = 1,mar...`
  - Variable assignment or computation

Line 10: `plt.legend(loc=0)`
  - Variable assignment or computation

Line 11: `plt.xlabel('Rolling Window Numbers',size = 15)`
  - Variable assignment or computation

Line 12: `plt.ylabel('Profit',size = 15)`
  - Variable assignment or computation

**Cell Outputs**:
- Output type: execute_result
- Output type: display_data

---

## Code Architecture and Design Patterns

### Overall Structure

This notebook follows a functional programming approach with modular functions that can be composed together.

#### Key Design Patterns

1. **Data Loading Pattern**: Functions that load and parse CSV data
2. **Transformation Pattern**: Functions that transform raw data into features
3. **Feature Engineering Pattern**: Functions that create derived features
4. **Export Pattern**: Functions that save processed data

### Data Flow

```
Raw CSV Data → Data Loading → Time Transformation → Feature Extraction → Train/Test Split → Output CSV
```

### Function Dependencies

Functions in this notebook are designed to be called in sequence, with outputs from one function serving as inputs to another.

## Performance Considerations

### Computational Complexity

- **Data Loading**: O(n) where n is number of rows
- **Feature Extraction**: O(n*m) where m is number of features
- **Time Transformation**: O(n) for timestamp conversion

### Memory Usage

Large CSV files are loaded into memory. For very large datasets, consider:
- Chunked reading with `pd.read_csv(chunksize=...)`
- Dask for out-of-core computation
- Data streaming approaches

### Optimization Opportunities

1. **Vectorization**: Replace loops with NumPy/Pandas vectorized operations
2. **Caching**: Store intermediate results to avoid recomputation
3. **Parallel Processing**: Use multiprocessing for independent computations

## Security and Data Privacy

### Data Handling

- **File Paths**: Uses absolute paths which may need adjustment for different environments
- **Data Validation**: Consider adding input validation for CSV data
- **Error Handling**: Add try-catch blocks for robust error handling

### Best Practices

1. Validate input data types and ranges
2. Handle missing or malformed data gracefully
3. Sanitize file paths to prevent path traversal attacks
4. Log errors and warnings appropriately

## Testing and Validation

### Unit Testing

Recommended tests for this notebook:

```python
def test_order_book():
    # Test that order_book function returns expected structure
    result = order_book(1, 2)
    assert isinstance(result, pd.DataFrame)
    assert len(result) > 0

def test_time_transform():
    # Test timestamp conversion
    sample_times = ["2014-01-02 09:30:00"]
    result = time_transform(sample_times)
    assert len(result) == len(sample_times)
```

### Integration Testing

Test the full pipeline:
1. Load sample data
2. Transform timestamps
3. Extract features
4. Verify output format

### Data Quality Checks

- Check for missing values
- Validate price ranges (no negative prices)
- Verify quantity consistency
- Check timestamp ordering

## Usage Examples

### Basic Usage

```python
# Import the notebook (if converted to module)
from Train_Test_Builder import *

# Load order book data
df = order_book(month=1, day=2)

# Transform timestamps
time_seconds = time_transform(df['timestamp'])

# Extract features
features_up = Feature_DataFrame_UP(...)

# Generate train/test datasets
train_test_to_csv(month=1, day=2, traded_time=10)
```

### Advanced Usage

```python
# Process multiple days
for day in range(1, 31):
    try:
        train_test_to_csv(month=1, day=day, traded_time=10)
        print(f"Processed day {day}")
    except Exception as e:
        print(f"Error on day {day}: {e}")
```

## Related Files and Dependencies

### Direct Dependencies

- `order_book_3_2014_1_2.csv`: Input data file
- `order_book_3_2014_1_2_UP.csv`: Output file for upward price movements
- `order_book_3_2014_1_2_DOWN.csv`: Output file for downward price movements

### Related Notebooks

- `Feature_Selection/Train_Test_Data_Builder_Feature_Rise_Extractor.ipynb`: Feature extraction
- `Model_Selection/Model_Selection.ipynb`: Model training using this data

### External Dependencies

Required Python packages:
- numpy >= 1.19.0
- pandas >= 1.0.0
- matplotlib >= 3.0.0

## Troubleshooting

### Common Issues

1. **File Not Found Error**
   - Ensure CSV files are in correct directory
   - Update file paths in code

2. **Memory Error**
   - Reduce chunk size
   - Process data in batches
   - Use data types that require less memory (e.g., float32 instead of float64)

3. **Performance Issues**
   - Profile code to find bottlenecks
   - Vectorize operations
   - Use more efficient algorithms

## Future Enhancements

Potential improvements:

1. **Parameterization**: Make file paths configurable
2. **Error Handling**: Add comprehensive error handling
3. **Logging**: Implement logging for debugging
4. **Documentation**: Add docstrings to all functions
5. **Testing**: Create comprehensive test suite
6. **Optimization**: Profile and optimize slow operations
7. **Modularity**: Extract reusable components into separate modules

## References and Further Reading

- Pandas documentation: https://pandas.pydata.org/docs/
- NumPy documentation: https://numpy.org/doc/
- Order book data structures in finance
- High-frequency trading data analysis
- Feature engineering for time series

## Appendix: Full Function Signatures

### `read_csv(day_trade)`

Function defined in this notebook.

### `__init__(self,models,model_grid_params,data_2014,latest_sec,pred_sec,day)`

Function defined in this notebook.

### `Grid_fit(self,X_train,y_train,cv = 5,scoring = 'accuracy')`

Function defined in this notebook.

### `model_fit(self,X_train, y_train, X_test, y_test)`

Function defined in this notebook.

### `pipline(self)`

Function defined in this notebook.

### `set_list(self)`

Function defined in this notebook.

### `set_list_day(self)`

Function defined in this notebook.

### `score_summary(self,sort_by)`

Function defined in this notebook.

### `print_(self)`

Function defined in this notebook.

