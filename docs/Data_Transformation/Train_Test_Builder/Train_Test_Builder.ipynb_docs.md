# Documentation: Train_Test_Builder.ipynb

## File Metadata
- **File Path**: `Data_Transformation/Train_Test_Builder/Train_Test_Builder.ipynb`
- **File Size**: 47,123 bytes
- **File Type**: .ipynb
- **Last Modified**: 2025-11-15T09:46:06.187621

## Overview

This file is part of the SGX Full OrderBook Tick Data Trading Strategy repository.

### Notebook Type: Jupyter Notebook

#### Purpose
Train_Test_Builder.ipynb is a Jupyter notebook containing executable Python code and markdown documentation.

#### Structure
- **Total Cells**: 12
- **Code Cells**: 12
- **Markdown Cells**: 0

#### Content Summary

**Cell 1 (Code)**:
```python
%pylab inline
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
```

**Cell 2 (Code)**:
```python
pwd
```

**Cell 3 (Code)**:
```python
def order_book(month,day):
    data = []
    datapath = '/home/rory/Demo/Data_Transformation/Train_Test_Builder/order_book_3_2014'\
                + '_' + str(month) + '_' + str(day) + '.csv'
    ord
```

**Cell 4 (Code)**:
```python
def time_transform(timestamp_time):
    time_second_basic = []
    time_second = []
    for i in range(0,len(timestamp_time),1):
        second = float(timestamp_time[i][11])*36000 + float(timestamp_t
```

**Cell 5 (Code)**:
```python
def weight_pecentage(w1,w2,w3,ask_quantity_1,ask_quantity_2,ask_quantity_3,\
                     bid_quantity_1,bid_quantity_2,bid_quantity_3):
    
    Weight_Ask = (w1 * ask_quantity_1 + w2 * ask_q
```

**Cell 6 (Code)**:
```python
def Feature_DataFrame_UP(traded_time,time_second_basic,bid_price_1,ask_price_1,rise_ratio_ask_1,\
                         rise_ratio_ask_2,rise_ratio_ask_3,rise_ratio_ask_4,rise_ratio_ask_5,\
       
```

**Cell 7 (Code)**:
```python
def rise_ask(Ask1,timestamp_time_second,before_time):
    Ask1[Ask1 == 0] = mean(Ask1)
    rise_ratio = []
    index = np.where(timestamp_time_second >= before_time)[0][0]
    #open first before_time 
```

**Cell 8 (Code)**:
```python
def traded_label_one_second(time1,time2,time_second_basic,bid_price_1,ask_price_1,traded_time,\
                            rise_ratio_ask_1,rise_ratio_ask_2,rise_ratio_ask_3,rise_ratio_ask_4,\
      
```

**Cell 9 (Code)**:
```python
def data(month,day,traded_time):
    
    timestamp,order_book_ ,bid_price_1, bid_price_2, bid_price_3,\
    bid_quantity_1, bid_quantity_2, bid_quantity_3,\
    ask_price_1, ask_price_2, ask_price_3,
```

**Cell 10 (Code)**:
```python
def train_test_to_csv(month,day,traded_time):
    data_UP,data_DOWN,len_ = data(month,day,traded_time)
    path_up = '/home/rory/Demo/Data_Transformation/Train_Test_Builder/order_book_3_2014'\
       
```


... and 2 more cells.


#### Key Functions and Classes

**Functions**:
- `order_book()`
- `time_transform()`
- `weight_pecentage()`
- `Feature_DataFrame_UP()`
- `Feature_DataFrame_DOWN()`
- `rise_ask()`
- `traded_label_one_second()`
- `data()`
- `train_test_to_csv()`


#### Usage

This notebook can be executed in Jupyter Lab or Jupyter Notebook:

```bash
jupyter notebook Train_Test_Builder.ipynb
```

#### Dependencies

Common dependencies used in this notebook (detected from imports):

- `matplotlib`
- `numpy`
- `pandas`



---

## Detailed Cell-by-Cell Analysis

This section provides an in-depth analysis of each cell in the notebook,
including code explanation, purpose, inputs, outputs, and usage patterns.

### Cell 1

**Type**: Code Cell

**Purpose**: 
This cell imports necessary libraries and dependencies for the notebook.

**Imported Modules**:
- `matplotlib`: Plotting and visualization library
- `numpy`: Numerical computing library for array operations
- `pandas`: Data manipulation and analysis library

**Source Code**:
```python
%pylab inline
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
```

**Detailed Explanation**:

Line 1: `%pylab inline`

Line 2: `import numpy as np`

Line 3: `import pandas as pd`

Line 4: `import matplotlib.pyplot as plt`

**Cell Outputs**:
- Output type: stream

---

### Cell 2

**Type**: Code Cell

**Purpose**: 
This cell executes code logic.

**Source Code**:
```python
pwd
```

**Detailed Explanation**:

Line 1: `pwd`

**Cell Outputs**:
- Output type: execute_result

---

### Cell 3

**Type**: Code Cell

**Purpose**: 
This cell defines the function `order_book`.

**Function Signature**: `order_book(month,day)`

**Parameters**:
- `month`: Input parameter
- `day`: Input parameter

**Functionality**: Returns computed result. Works with pandas DataFrames. Uses numerical operations. 

**Source Code**:
```python
def order_book(month,day):
    data = []
    datapath = '/home/rory/Demo/Data_Transformation/Train_Test_Builder/order_book_3_2014'\
                + '_' + str(month) + '_' + str(day) + '.csv'
    order_book = pd.read_csv(datapath,sep=',')
    bid_price_1 = np.array(map(float,order_book['Bid'][1::4]))/100.0
    bid_price_2 = np.array(map(float,order_book['Bid'][2::4]))/100.0
    bid_price_3 = np.array(map(float,order_book['Bid'][3::4]))/100.0
    timestamp = np.array(order_book['Bid_Quantity'][0::4])
    bid_quantity_1 = np.array(map(float,order_book['Bid_Quantity'][1::4]))
    bid_quantity_2 = np.array(map(float,order_book['Bid_Quantity'][2::4]))
    bid_quantity_3 = np.array(map(float,order_book['Bid_Quantity'][3::4]))
    ask_price_1 = np.array(map(float,order_book['Ask'][1::4]))/100.0
    ask_price_2 = np.array(map(float,order_book['Ask'][2::4]))/100.0
    ask_price_3 = np.array(map(float,order_book['Ask'][3::4]))/100.0
    ask_quantity_1 = np.array(map(float,order_book['Ask_Quantity'][1::4]))
    ask_quantity_2 = np.array(map(float,order_book['Ask_Quantity'][2::4]))
    ask_quantity_3 = np.array(map(float,order_book['Ask_Quantity'][3::4]))
    
    bid_quantity_1[isnan(bid_quantity_1)] = 0
    bid_quantity_2[isnan(bid_quantity_2)] = 0
    bid_quantity_3[isnan(bid_quantity_3)] = 0
    ask_quantity_1[isnan(ask_quantity_1)] = 0
    ask_quantity_2[isnan(ask_quantity_2)] = 0
    ask_quantity_3[isnan(ask_quantity_3)] = 0
    
    return timestamp,order_book,bid_price_1,bid_price_2,bid_price_3,bid_quantity_1,\
            bid_quantity_2,bid_quantity_3,ask_price_1,ask_price_2,ask_price_3,ask_quantity_1,\
            ask_quantity_2,ask_quantity_3
```

**Detailed Explanation**:

Line 1: `def order_book(month,day):`

Line 2: `data = []`
  - Variable assignment or computation

Line 3: `datapath = '/home/rory/Demo/Data_Transformation/Train_Test_B...`
  - Variable assignment or computation

Line 4: `+ '_' + str(month) + '_' + str(day) + '.csv'`

Line 5: `order_book = pd.read_csv(datapath,sep=',')`
  - Variable assignment or computation

Line 6: `bid_price_1 = np.array(map(float,order_book['Bid'][1::4]))/1...`
  - Variable assignment or computation

Line 7: `bid_price_2 = np.array(map(float,order_book['Bid'][2::4]))/1...`
  - Variable assignment or computation

Line 8: `bid_price_3 = np.array(map(float,order_book['Bid'][3::4]))/1...`
  - Variable assignment or computation

Line 9: `timestamp = np.array(order_book['Bid_Quantity'][0::4])`
  - Variable assignment or computation

Line 10: `bid_quantity_1 = np.array(map(float,order_book['Bid_Quantity...`
  - Variable assignment or computation

Line 11: `bid_quantity_2 = np.array(map(float,order_book['Bid_Quantity...`
  - Variable assignment or computation

Line 12: `bid_quantity_3 = np.array(map(float,order_book['Bid_Quantity...`
  - Variable assignment or computation

Line 13: `ask_price_1 = np.array(map(float,order_book['Ask'][1::4]))/1...`
  - Variable assignment or computation

Line 14: `ask_price_2 = np.array(map(float,order_book['Ask'][2::4]))/1...`
  - Variable assignment or computation

Line 15: `ask_price_3 = np.array(map(float,order_book['Ask'][3::4]))/1...`
  - Variable assignment or computation

Line 16: `ask_quantity_1 = np.array(map(float,order_book['Ask_Quantity...`
  - Variable assignment or computation

Line 17: `ask_quantity_2 = np.array(map(float,order_book['Ask_Quantity...`
  - Variable assignment or computation

Line 18: `ask_quantity_3 = np.array(map(float,order_book['Ask_Quantity...`
  - Variable assignment or computation

Line 20: `bid_quantity_1[isnan(bid_quantity_1)] = 0`
  - Variable assignment or computation

... and 9 more lines

---

### Cell 4

**Type**: Code Cell

**Purpose**: 
This cell defines the function `time_transform`.

**Function Signature**: `time_transform(timestamp_time)`

**Parameters**:
- `timestamp_time`: Input parameter

**Functionality**: Returns computed result. Iterates over data. Uses numerical operations. 

**Source Code**:
```python
def time_transform(timestamp_time):
    time_second_basic = []
    time_second = []
    for i in range(0,len(timestamp_time),1):
        second = float(timestamp_time[i][11])*36000 + float(timestamp_time[i][12])*3600+\
                    float(timestamp_time[i][14])*600 + float(timestamp_time[i][15])*60+\
                    float(timestamp_time[i][17])*10 + float(timestamp_time[i][18])  
        time_second_basic.append(second - 32400.0)
        time_second.append(second)
    return np.array(time_second),np.array(time_second_basic)
```

**Detailed Explanation**:

Line 1: `def time_transform(timestamp_time):`

Line 2: `time_second_basic = []`
  - Variable assignment or computation

Line 3: `time_second = []`
  - Variable assignment or computation

Line 4: `for i in range(0,len(timestamp_time),1):`
  - Loop iteration begins

Line 5: `second = float(timestamp_time[i][11])*36000 + float(timestam...`
  - Variable assignment or computation

Line 6: `float(timestamp_time[i][14])*600 + float(timestamp_time[i][1...`

Line 7: `float(timestamp_time[i][17])*10 + float(timestamp_time[i][18...`

Line 8: `time_second_basic.append(second - 32400.0)`

Line 9: `time_second.append(second)`

Line 10: `return np.array(time_second),np.array(time_second_basic)`
  - Returns value from function

---

### Cell 5

**Type**: Code Cell

**Purpose**: 
This cell defines the function `weight_pecentage`.

**Function Signature**: `weight_pecentage(w1,w2,w3,ask_quantity_1,ask_quantity_2,ask_quantity_3,\
                     bid_quantity_1,bid_quantity_2,bid_quantity_3)`

**Parameters**:
- `w1`: Input parameter
- `w2`: Input parameter
- `w3`: Input parameter
- `ask_quantity_1`: Input parameter
- `ask_quantity_2`: Input parameter
- `ask_quantity_3`: Input parameter
- `\
                     bid_quantity_1`: Input parameter
- `bid_quantity_2`: Input parameter
- `bid_quantity_3`: Input parameter

**Functionality**: Returns computed result. 

**Source Code**:
```python
def weight_pecentage(w1,w2,w3,ask_quantity_1,ask_quantity_2,ask_quantity_3,\
                     bid_quantity_1,bid_quantity_2,bid_quantity_3):
    
    Weight_Ask = (w1 * ask_quantity_1 + w2 * ask_quantity_2 + w3 * ask_quantity_3)
    Weight_Bid = (w1 * bid_quantity_1 + w2 * bid_quantity_2 + w3 * bid_quantity_3)
    W_AB = Weight_Ask/Weight_Bid
    W_A_B = (Weight_Ask - Weight_Bid)/(Weight_Ask + Weight_Bid)
    
    return W_AB, W_A_B
```

**Detailed Explanation**:

Line 1: `def weight_pecentage(w1,w2,w3,ask_quantity_1,ask_quantity_2,...`

Line 2: `bid_quantity_1,bid_quantity_2,bid_quantity_3):`

Line 4: `Weight_Ask = (w1 * ask_quantity_1 + w2 * ask_quantity_2 + w3...`
  - Variable assignment or computation

Line 5: `Weight_Bid = (w1 * bid_quantity_1 + w2 * bid_quantity_2 + w3...`
  - Variable assignment or computation

Line 6: `W_AB = Weight_Ask/Weight_Bid`
  - Variable assignment or computation

Line 7: `W_A_B = (Weight_Ask - Weight_Bid)/(Weight_Ask + Weight_Bid)`
  - Variable assignment or computation

Line 9: `return W_AB, W_A_B`
  - Returns value from function

---

### Cell 6

**Type**: Code Cell

**Purpose**: 
This cell defines the function `Feature_DataFrame_UP`.

**Function Signature**: `Feature_DataFrame_UP(traded_time,time_second_basic,bid_price_1,ask_price_1,rise_ratio_ask_1,\
                         rise_ratio_ask_2,rise_ratio_ask_3,rise_ratio_ask_4,rise_ratio_ask_5,\
                         rise_ratio_ask_6,rise_ratio_ask_7,rise_ratio_ask_8,rise_ratio_ask_9,\
                         rise_ratio_ask_10,rise_ratio_ask_11,rise_ratio_ask_12,rise_ratio_ask_13,\
                         rise_ratio_ask_14,rise_ratio_ask_15,rise_ratio_ask_16,rise_ratio_ask_17,\
                         rise_ratio_ask_18,rise_ratio_ask_19,rise_ratio_ask_20,rise_ratio_ask_21,\
                         rise_ratio_ask_22,rise_ratio_ask_23,rise_ratio_ask_24,rise_ratio_ask_25,\
                         rise_ratio_ask_26,rise_ratio_ask_27,rise_ratio_ask_28,rise_ratio_ask_29,\
                         rise_ratio_ask_30,W_AB_100, W_A_B_100, W_AB_010, W_A_B_010, W_AB_001,\
                         W_A_B_001, W_AB_910, W_A_B_910, W_AB_820, W_A_B_820, W_AB_730 , W_A_B_730,\
                         W_AB_640, W_A_B_640, W_AB_550, W_A_B_550,W_AB_721, W_A_B_721, W_AB_532,\
                         W_A_B_532, W_AB_111, W_A_B_111, W_AB_190, W_A_B_190, W_AB_280 , W_A_B_280,\
                         W_AB_370, W_A_B_370, W_AB_460, W_A_B_460, W_AB_127, W_A_B_127, W_AB_235, W_A_B_235)`

**Parameters**:
- `traded_time`: Input parameter
- `time_second_basic`: Input parameter
- `bid_price_1`: Input parameter
- `ask_price_1`: Input parameter
- `rise_ratio_ask_1`: Input parameter
- `\
                         rise_ratio_ask_2`: Input parameter
- `rise_ratio_ask_3`: Input parameter
- `rise_ratio_ask_4`: Input parameter
- `rise_ratio_ask_5`: Input parameter
- `\
                         rise_ratio_ask_6`: Input parameter
- `rise_ratio_ask_7`: Input parameter
- `rise_ratio_ask_8`: Input parameter
- `rise_ratio_ask_9`: Input parameter
- `\
                         rise_ratio_ask_10`: Input parameter
- `rise_ratio_ask_11`: Input parameter
- `rise_ratio_ask_12`: Input parameter
- `rise_ratio_ask_13`: Input parameter
- `\
                         rise_ratio_ask_14`: Input parameter
- `rise_ratio_ask_15`: Input parameter
- `rise_ratio_ask_16`: Input parameter
- `rise_ratio_ask_17`: Input parameter
- `\
                         rise_ratio_ask_18`: Input parameter
- `rise_ratio_ask_19`: Input parameter
- `rise_ratio_ask_20`: Input parameter
- `rise_ratio_ask_21`: Input parameter
- `\
                         rise_ratio_ask_22`: Input parameter
- `rise_ratio_ask_23`: Input parameter
- `rise_ratio_ask_24`: Input parameter
- `rise_ratio_ask_25`: Input parameter
- `\
                         rise_ratio_ask_26`: Input parameter
- `rise_ratio_ask_27`: Input parameter
- `rise_ratio_ask_28`: Input parameter
- `rise_ratio_ask_29`: Input parameter
- `\
                         rise_ratio_ask_30`: Input parameter
- `W_AB_100`: Input parameter
- `W_A_B_100`: Input parameter
- `W_AB_010`: Input parameter
- `W_A_B_010`: Input parameter
- `W_AB_001`: Input parameter
- `\
                         W_A_B_001`: Input parameter
- `W_AB_910`: Input parameter
- `W_A_B_910`: Input parameter
- `W_AB_820`: Input parameter
- `W_A_B_820`: Input parameter
- `W_AB_730`: Input parameter
- `W_A_B_730`: Input parameter
- `\
                         W_AB_640`: Input parameter
- `W_A_B_640`: Input parameter
- `W_AB_550`: Input parameter
- `W_A_B_550`: Input parameter
- `W_AB_721`: Input parameter
- `W_A_B_721`: Input parameter
- `W_AB_532`: Input parameter
- `\
                         W_A_B_532`: Input parameter
- `W_AB_111`: Input parameter
- `W_A_B_111`: Input parameter
- `W_AB_190`: Input parameter
- `W_A_B_190`: Input parameter
- `W_AB_280`: Input parameter
- `W_A_B_280`: Input parameter
- `\
                         W_AB_370`: Input parameter
- `W_A_B_370`: Input parameter
- `W_AB_460`: Input parameter
- `W_A_B_460`: Input parameter
- `W_AB_127`: Input parameter
- `W_A_B_127`: Input parameter
- `W_AB_235`: Input parameter
- `W_A_B_235`: Input parameter

**Functionality**: Returns computed result. Works with pandas DataFrames. Uses numerical operations. 

This cell defines the function `Feature_DataFrame_DOWN`.

**Function Signature**: `Feature_DataFrame_DOWN(traded_time,time_second_basic,bid_price_1,ask_price_1,rise_ratio_ask_1,\
                         rise_ratio_ask_2,rise_ratio_ask_3,rise_ratio_ask_4,rise_ratio_ask_5,\
                         rise_ratio_ask_6,rise_ratio_ask_7,rise_ratio_ask_8,rise_ratio_ask_9,\
                         rise_ratio_ask_10,rise_ratio_ask_11,rise_ratio_ask_12,rise_ratio_ask_13,\
                         rise_ratio_ask_14,rise_ratio_ask_15,rise_ratio_ask_16,rise_ratio_ask_17,\
                         rise_ratio_ask_18,rise_ratio_ask_19,rise_ratio_ask_20,rise_ratio_ask_21,\
                         rise_ratio_ask_22,rise_ratio_ask_23,rise_ratio_ask_24,rise_ratio_ask_25,\
                         rise_ratio_ask_26,rise_ratio_ask_27,rise_ratio_ask_28,rise_ratio_ask_29,\
                         rise_ratio_ask_30,W_AB_100, W_A_B_100, W_AB_010, W_A_B_010, W_AB_001,\
                         W_A_B_001, W_AB_910, W_A_B_910, W_AB_820, W_A_B_820, W_AB_730 , W_A_B_730,\
                         W_AB_640, W_A_B_640, W_AB_550, W_A_B_550,W_AB_721, W_A_B_721, W_AB_532,\
                         W_A_B_532, W_AB_111, W_A_B_111, W_AB_190, W_A_B_190, W_AB_280 , W_A_B_280,\
                         W_AB_370, W_A_B_370, W_AB_460, W_A_B_460, W_AB_127, W_A_B_127, W_AB_235, W_A_B_235)`

**Parameters**:
- `traded_time`: Input parameter
- `time_second_basic`: Input parameter
- `bid_price_1`: Input parameter
- `ask_price_1`: Input parameter
- `rise_ratio_ask_1`: Input parameter
- `\
                         rise_ratio_ask_2`: Input parameter
- `rise_ratio_ask_3`: Input parameter
- `rise_ratio_ask_4`: Input parameter
- `rise_ratio_ask_5`: Input parameter
- `\
                         rise_ratio_ask_6`: Input parameter
- `rise_ratio_ask_7`: Input parameter
- `rise_ratio_ask_8`: Input parameter
- `rise_ratio_ask_9`: Input parameter
- `\
                         rise_ratio_ask_10`: Input parameter
- `rise_ratio_ask_11`: Input parameter
- `rise_ratio_ask_12`: Input parameter
- `rise_ratio_ask_13`: Input parameter
- `\
                         rise_ratio_ask_14`: Input parameter
- `rise_ratio_ask_15`: Input parameter
- `rise_ratio_ask_16`: Input parameter
- `rise_ratio_ask_17`: Input parameter
- `\
                         rise_ratio_ask_18`: Input parameter
- `rise_ratio_ask_19`: Input parameter
- `rise_ratio_ask_20`: Input parameter
- `rise_ratio_ask_21`: Input parameter
- `\
                         rise_ratio_ask_22`: Input parameter
- `rise_ratio_ask_23`: Input parameter
- `rise_ratio_ask_24`: Input parameter
- `rise_ratio_ask_25`: Input parameter
- `\
                         rise_ratio_ask_26`: Input parameter
- `rise_ratio_ask_27`: Input parameter
- `rise_ratio_ask_28`: Input parameter
- `rise_ratio_ask_29`: Input parameter
- `\
                         rise_ratio_ask_30`: Input parameter
- `W_AB_100`: Input parameter
- `W_A_B_100`: Input parameter
- `W_AB_010`: Input parameter
- `W_A_B_010`: Input parameter
- `W_AB_001`: Input parameter
- `\
                         W_A_B_001`: Input parameter
- `W_AB_910`: Input parameter
- `W_A_B_910`: Input parameter
- `W_AB_820`: Input parameter
- `W_A_B_820`: Input parameter
- `W_AB_730`: Input parameter
- `W_A_B_730`: Input parameter
- `\
                         W_AB_640`: Input parameter
- `W_A_B_640`: Input parameter
- `W_AB_550`: Input parameter
- `W_A_B_550`: Input parameter
- `W_AB_721`: Input parameter
- `W_A_B_721`: Input parameter
- `W_AB_532`: Input parameter
- `\
                         W_A_B_532`: Input parameter
- `W_AB_111`: Input parameter
- `W_A_B_111`: Input parameter
- `W_AB_190`: Input parameter
- `W_A_B_190`: Input parameter
- `W_AB_280`: Input parameter
- `W_A_B_280`: Input parameter
- `\
                         W_AB_370`: Input parameter
- `W_A_B_370`: Input parameter
- `W_AB_460`: Input parameter
- `W_A_B_460`: Input parameter
- `W_AB_127`: Input parameter
- `W_A_B_127`: Input parameter
- `W_AB_235`: Input parameter
- `W_A_B_235`: Input parameter

**Functionality**: Returns computed result. Works with pandas DataFrames. Uses numerical operations. 

**Source Code**:
```python
def Feature_DataFrame_UP(traded_time,time_second_basic,bid_price_1,ask_price_1,rise_ratio_ask_1,\
                         rise_ratio_ask_2,rise_ratio_ask_3,rise_ratio_ask_4,rise_ratio_ask_5,\
                         rise_ratio_ask_6,rise_ratio_ask_7,rise_ratio_ask_8,rise_ratio_ask_9,\
                         rise_ratio_ask_10,rise_ratio_ask_11,rise_ratio_ask_12,rise_ratio_ask_13,\
                         rise_ratio_ask_14,rise_ratio_ask_15,rise_ratio_ask_16,rise_ratio_ask_17,\
                         rise_ratio_ask_18,rise_ratio_ask_19,rise_ratio_ask_20,rise_ratio_ask_21,\
                         rise_ratio_ask_22,rise_ratio_ask_23,rise_ratio_ask_24,rise_ratio_ask_25,\
                         rise_ratio_ask_26,rise_ratio_ask_27,rise_ratio_ask_28,rise_ratio_ask_29,\
                         rise_ratio_ask_30,W_AB_100, W_A_B_100, W_AB_010, W_A_B_010, W_AB_001,\
                         W_A_B_001, W_AB_910, W_A_B_910, W_AB_820, W_A_B_820, W_AB_730 , W_A_B_730,\
                         W_AB_640, W_A_B_640, W_AB_550, W_A_B_550,W_AB_721, W_A_B_721, W_AB_532,\
                         W_A_B_532, W_AB_111, W_A_B_111, W_AB_190, W_A_B_190, W_AB_280 , W_A_B_280,\
                         W_AB_370, W_A_B_370, W_AB_460, W_A_B_460, W_AB_127, W_A_B_127, W_AB_235, W_A_B_235):
    # 09:00 ~ 11:30
    time1 = 0
    time2 = 9000
    print len(W_AB_910)
    traded,index_,rise_ratio_second_1,rise_ratio_second_2,rise_ratio_second_3,\
    rise_ratio_second_4,rise_ratio_second_5,rise_ratio_second_6,rise_ratio_second_7,\
    rise_ratio_second_8,rise_ratio_second_9,rise_ratio_second_10,rise_ratio_second_11,\
    rise_ratio_second_12,rise_ratio_second_13,rise_ratio_second_14,rise_ratio_second_15,\
    rise_ratio_second_16,rise_ratio_second_17,rise_ratio_second_18,rise_ratio_second_19,\
    rise_ratio_second_20,rise_ratio_second_21,rise_ratio_second_22,rise_ratio_second_23,\
    rise_ratio_second_24,rise_ratio_second_25,rise_ratio_second_26,rise_ratio_second_27,\
    rise_ratio_second_28,rise_ratio_second_29,rise_ratio_second_30,w_divid_100,w_diff_100,\
    w_divid_010,w_diff_010,w_divid_001,w_diff_001,w_divid_910,w_diff_910,w_divid_820,w_diff_820,\
    w_divid_730,w_diff_730,w_divid_640,w_diff_640,w_divid_550,w_diff_550,w_divid_721,w_diff_721,\
    w_divid_532,w_diff_532,w_divid_111,w_diff_111,w_divid_190,w_diff_190,w_divid_280,w_diff_280,\
    w_divid_370,w_diff_370,w_divid_460,w_diff_460,w_divid_127,w_diff_127,w_divid_235,w_diff_235=\
        traded_label_one_second(time1,time2,time_second_basic,bid_price_1,ask_price_1,traded_time,\
                                rise_ratio_ask_1,rise_ratio_ask_2,rise_ratio_ask_3,rise_ratio_ask_4,\
                                rise_ratio_ask_5,rise_ratio_ask_6,rise_ratio_ask_7,rise_ratio_ask_8,\
                                rise_ratio_ask_9,rise_ratio_ask_10,rise_ratio_ask_11,rise_ratio_ask_12,\
                                rise_ratio_ask_13,rise_ratio_ask_14,rise_ratio_ask_15,rise_ratio_ask_16,\
                                rise_ratio_ask_17,rise_ratio_ask_18,rise_ratio_ask_19,rise_ratio_ask_20,\
                                rise_ratio_ask_21,rise_ratio_ask_22,rise_ratio_ask_23,rise_ratio_ask_24,\
                                rise_ratio_ask_25,rise_ratio_ask_26,rise_ratio_ask_27,rise_ratio_ask_28,\
                                rise_ratio_ask_29,rise_ratio_ask_30,W_AB_100, W_A_B_100, W_AB_010, W_A_B_010,\
                                W_AB_001,W_A_B_001, W_AB_910, W_A_B_910, W_AB_820, W_A_B_820, W_AB_730,\
                                W_A_B_730,W_AB_640, W_A_B_640, W_AB_550, W_A_B_550,W_AB_721, W_A_B_721,\
                                W_AB_532,W_A_B_532, W_AB_111, W_A_B_111, W_AB_190, W_A_B_190, W_AB_280,\
                                W_A_B_280,W_AB_370, W_A_B_370, W_AB_460, W_A_B_460, W_AB_127, W_A_B_127,\
                                W_AB_235, W_A_B_235)
    
    data = np.array([traded,rise_ratio_second_1,rise_ratio_second_2,rise_ratio_second_3,\
                    rise_ratio_second_4,rise_ratio_second_5,rise_ratio_second_6,rise_ratio_second_7,\
                    rise_ratio_second_8,rise_ratio_second_9,rise_ratio_second_10,rise_ratio_second_11,\
                    rise_ratio_second_12,rise_ratio_second_13,rise_ratio_second_14,rise_ratio_second_15,\
                    rise_ratio_second_16,rise_ratio_second_17,rise_ratio_second_18,rise_ratio_second_19,\
                    rise_ratio_second_20,rise_ratio_second_21,rise_ratio_second_22,rise_ratio_second_23,\
                    rise_ratio_second_24,rise_ratio_second_25,rise_ratio_second_26,rise_ratio_second_27,\
                    rise_ratio_second_28,rise_ratio_second_29,rise_ratio_second_30,w_divid_100,w_diff_100,\
                    w_divid_010,w_diff_010,w_divid_001,w_diff_001,w_divid_910,w_diff_910,w_divid_820,w_diff_820,\
                    w_divid_730,w_diff_730,w_divid_640,w_diff_640,w_divid_550,w_diff_550,w_divid_721,w_diff_721,\
                    w_divid_532,w_diff_532,w_divid_111,w_diff_111,w_divid_190,w_diff_190,w_divid_280,w_diff_280,\
                    w_divid_370,w_diff_370,w_divid_460,w_diff_460,w_divid_127,w_diff_127,w_divid_235,w_diff_235]).T

    return pd.DataFrame(data)#,traded_1 #, columns = ['label', 'rise', 'depth_divid', 'depth_diff'])


def Feature_DataFrame_DOWN(traded_time,time_second_basic,bid_price_1,ask_price_1,rise_ratio_ask_1,\
                         rise_ratio_ask_2,rise_ratio_ask_3,rise_ratio_ask_4,rise_ratio_ask_5,\
                         rise_ratio_ask_6,rise_ratio_ask_7,rise_ratio_ask_8,rise_ratio_ask_9,\
                         rise_ratio_ask_10,rise_ratio_ask_11,rise_ratio_ask_12,rise_ratio_ask_13,\
                         rise_ratio_ask_14,rise_ratio_ask_15,rise_ratio_ask_16,rise_ratio_ask_17,\
                         rise_ratio_ask_18,rise_ratio_ask_19,rise_ratio_ask_20,rise_ratio_ask_21,\
                         rise_ratio_ask_22,rise_ratio_ask_23,rise_ratio_ask_24,rise_ratio_ask_25,\
                         rise_ratio_ask_26,rise_ratio_ask_27,rise_ratio_ask_28,rise_ratio_ask_29,\
                         rise_ratio_ask_30,W_AB_100, W_A_B_100, W_AB_010, W_A_B_010, W_AB_001,\
                         W_A_B_001, W_AB_910, W_A_B_910, W_AB_820, W_A_B_820, W_AB_730 , W_A_B_730,\
                         W_AB_640, W_A_B_640, W_AB_550, W_A_B_550,W_AB_721, W_A_B_721, W_AB_532,\
                         W_A_B_532, W_AB_111, W_A_B_111, W_AB_190, W_A_B_190, W_AB_280 , W_A_B_280,\
                         W_AB_370, W_A_B_370, W_AB_460, W_A_B_460, W_AB_127, W_A_B_127, W_AB_235, W_A_B_235):
    # 13:00 ~ 16:00
    time1 = 14400
    time2 = 25200
    traded,index_,rise_ratio_second_1,rise_ratio_second_2,rise_ratio_second_3,\
    rise_ratio_second_4,rise_ratio_second_5,rise_ratio_second_6,rise_ratio_second_7,\
    rise_ratio_second_8,rise_ratio_second_9,rise_ratio_second_10,rise_ratio_second_11,\
    rise_ratio_second_12,rise_ratio_second_13,rise_ratio_second_14,rise_ratio_second_15,\
    rise_ratio_second_16,rise_ratio_second_17,rise_ratio_second_18,rise_ratio_second_19,\
    rise_ratio_second_20,rise_ratio_second_21,rise_ratio_second_22,rise_ratio_second_23,\
    rise_ratio_second_24,rise_ratio_second_25,rise_ratio_second_26,rise_ratio_second_27,\
    rise_ratio_second_28,rise_ratio_second_29,rise_ratio_second_30,w_divid_100,w_diff_100,\
    w_divid_010,w_diff_010,w_divid_001,w_diff_001,w_divid_910,w_diff_910,w_divid_820,w_diff_820,\
    w_divid_730,w_diff_730,w_divid_640,w_diff_640,w_divid_550,w_diff_550,w_divid_721,w_diff_721,\
    w_divid_532,w_diff_532,w_divid_111,w_diff_111,w_divid_190,w_diff_190,w_divid_280,w_diff_280,\
    w_divid_370,w_diff_370,w_divid_460,w_diff_460,w_divid_127,w_diff_127,w_divid_235,w_diff_235 =\
        traded_label_one_second(time1,time2,time_second_basic,bid_price_1,ask_price_1,traded_time,\
                                rise_ratio_ask_1,rise_ratio_ask_2,rise_ratio_ask_3,rise_ratio_ask_4,\
                                rise_ratio_ask_5,rise_ratio_ask_6,rise_ratio_ask_7,rise_ratio_ask_8,\
                                rise_ratio_ask_9,rise_ratio_ask_10,rise_ratio_ask_11,rise_ratio_ask_12,\
                                rise_ratio_ask_13,rise_ratio_ask_14,rise_ratio_ask_15,rise_ratio_ask_16,\
                                rise_ratio_ask_17,rise_ratio_ask_18,rise_ratio_ask_19,rise_ratio_ask_20,\
                                rise_ratio_ask_21,rise_ratio_ask_22,rise_ratio_ask_23,rise_ratio_ask_24,\
                                rise_ratio_ask_25,rise_ratio_ask_26,rise_ratio_ask_27,rise_ratio_ask_28,\
                                rise_ratio_ask_29,rise_ratio_ask_30,W_AB_100, W_A_B_100, W_AB_010, W_A_B_010,\
                                W_AB_001,W_A_B_001, W_AB_910, W_A_B_910, W_AB_820, W_A_B_820, W_AB_730,\
                                W_A_B_730,W_AB_640, W_A_B_640, W_AB_550, W_A_B_550,W_AB_721, W_A_B_721,\
                                W_AB_532,W_A_B_532, W_AB_111, W_A_B_111, W_AB_190, W_A_B_190, W_AB_280,\
                                W_A_B_280,W_AB_370, W_A_B_370, W_AB_460, W_A_B_460, W_AB_127, W_A_B_127,\
                                W_AB_235, W_A_B_235)

    data = np.array([traded,rise_ratio_second_1,rise_ratio_second_2,rise_ratio_second_3,\
            rise_ratio_second_4,rise_ratio_second_5,rise_ratio_second_6,rise_ratio_second_7,\
            rise_ratio_second_8,rise_ratio_second_9,rise_ratio_second_10,rise_ratio_second_11,\
            rise_ratio_second_12,rise_ratio_second_13,rise_ratio_second_14,rise_ratio_second_15,\
            rise_ratio_second_16,rise_ratio_second_17,rise_ratio_second_18,rise_ratio_second_19,\
            rise_ratio_second_20,rise_ratio_second_21,rise_ratio_second_22,rise_ratio_second_23,\
            rise_ratio_second_24,rise_ratio_second_25,rise_ratio_second_26,rise_ratio_second_27,\
            rise_ratio_second_28,rise_ratio_second_29,rise_ratio_second_30,w_divid_100,w_diff_100,\
            w_divid_010,w_diff_010,w_divid_001,w_diff_001,w_divid_910,w_diff_910,w_divid_820,w_diff_820,\
            w_divid_730,w_diff_730,w_divid_640,w_diff_640,w_divid_550,w_diff_550,w_divid_721,w_diff_721,\
            w_divid_532,w_diff_532,w_divid_111,w_diff_111,w_divid_190,w_diff_190,w_divid_280,w_diff_280,\
            w_divid_370,w_diff_370,w_divid_460,w_diff_460,w_divid_127,w_diff_127,w_divid_235,w_diff_235]).T
        
    return pd.DataFrame(data)#,traded_2 #, columns = ['label', 'rise', 'depth_divid', 'depth_diff'])


```

**Detailed Explanation**:

Line 1: `def Feature_DataFrame_UP(traded_time,time_second_basic,bid_p...`

Line 2: `rise_ratio_ask_2,rise_ratio_ask_3,rise_ratio_ask_4,rise_rati...`

Line 3: `rise_ratio_ask_6,rise_ratio_ask_7,rise_ratio_ask_8,rise_rati...`

Line 4: `rise_ratio_ask_10,rise_ratio_ask_11,rise_ratio_ask_12,rise_r...`

Line 5: `rise_ratio_ask_14,rise_ratio_ask_15,rise_ratio_ask_16,rise_r...`

Line 6: `rise_ratio_ask_18,rise_ratio_ask_19,rise_ratio_ask_20,rise_r...`

Line 7: `rise_ratio_ask_22,rise_ratio_ask_23,rise_ratio_ask_24,rise_r...`

Line 8: `rise_ratio_ask_26,rise_ratio_ask_27,rise_ratio_ask_28,rise_r...`

Line 9: `rise_ratio_ask_30,W_AB_100, W_A_B_100, W_AB_010, W_A_B_010, ...`

Line 10: `W_A_B_001, W_AB_910, W_A_B_910, W_AB_820, W_A_B_820, W_AB_73...`

Line 11: `W_AB_640, W_A_B_640, W_AB_550, W_A_B_550,W_AB_721, W_A_B_721...`

Line 12: `W_A_B_532, W_AB_111, W_A_B_111, W_AB_190, W_A_B_190, W_AB_28...`

Line 13: `W_AB_370, W_A_B_370, W_AB_460, W_A_B_460, W_AB_127, W_A_B_12...`

Line 15: `time1 = 0`
  - Variable assignment or computation

Line 16: `time2 = 9000`
  - Variable assignment or computation

Line 17: `print len(W_AB_910)`

Line 18: `traded,index_,rise_ratio_second_1,rise_ratio_second_2,rise_r...`

Line 19: `rise_ratio_second_4,rise_ratio_second_5,rise_ratio_second_6,...`

Line 20: `rise_ratio_second_8,rise_ratio_second_9,rise_ratio_second_10...`

... and 99 more lines

---

### Cell 7

**Type**: Code Cell

**Purpose**: 
This cell defines the function `rise_ask`.

**Function Signature**: `rise_ask(Ask1,timestamp_time_second,before_time)`

**Parameters**:
- `Ask1`: Input parameter
- `timestamp_time_second`: Input parameter
- `before_time`: Input parameter

**Functionality**: Returns computed result. Iterates over data. Uses numerical operations. 

**Source Code**:
```python
def rise_ask(Ask1,timestamp_time_second,before_time):
    Ask1[Ask1 == 0] = mean(Ask1)
    rise_ratio = []
    index = np.where(timestamp_time_second >= before_time)[0][0]
    #open first before_time mins
    for i in range(0,index,1):
        rise_ratio_ = round((Ask1[i] - Ask1[0])*(1.0)/Ask1[0]*100,5)
        rise_ratio.append(rise_ratio_)
    for i in range(index,len(Ask1),1):
        #print np.where(timestamp_time_second[:i] >= timestamp_time_second[i] - before_time)
        #print timestamp_time_second[i],timestamp_time_second[i] - before_time
        index_start = np.where(timestamp_time_second[:i] >= timestamp_time_second[i] - before_time)[0][0]
        rise_ratio_ = round((Ask1[i] - Ask1[index_start])*(1.0)/Ask1[index_start]*100,5)
        rise_ratio.append(rise_ratio_)
    return np.array(rise_ratio)
```

**Detailed Explanation**:

Line 1: `def rise_ask(Ask1,timestamp_time_second,before_time):`

Line 2: `Ask1[Ask1 == 0] = mean(Ask1)`
  - Variable assignment or computation

Line 3: `rise_ratio = []`
  - Variable assignment or computation

Line 4: `index = np.where(timestamp_time_second >= before_time)[0][0]`
  - Variable assignment or computation

Line 6: `for i in range(0,index,1):`
  - Loop iteration begins

Line 7: `rise_ratio_ = round((Ask1[i] - Ask1[0])*(1.0)/Ask1[0]*100,5)`
  - Variable assignment or computation

Line 8: `rise_ratio.append(rise_ratio_)`

Line 9: `for i in range(index,len(Ask1),1):`
  - Loop iteration begins

Line 12: `index_start = np.where(timestamp_time_second[:i] >= timestam...`
  - Variable assignment or computation

Line 13: `rise_ratio_ = round((Ask1[i] - Ask1[index_start])*(1.0)/Ask1...`
  - Variable assignment or computation

Line 14: `rise_ratio.append(rise_ratio_)`

Line 15: `return np.array(rise_ratio)`
  - Returns value from function

---

### Cell 8

**Type**: Code Cell

**Purpose**: 
This cell defines the function `traded_label_one_second`.

**Function Signature**: `traded_label_one_second(time1,time2,time_second_basic,bid_price_1,ask_price_1,traded_time,\
                            rise_ratio_ask_1,rise_ratio_ask_2,rise_ratio_ask_3,rise_ratio_ask_4,\
                            rise_ratio_ask_5,rise_ratio_ask_6,rise_ratio_ask_7,rise_ratio_ask_8,\
                            rise_ratio_ask_9,rise_ratio_ask_10,rise_ratio_ask_11,rise_ratio_ask_12,\
                            rise_ratio_ask_13,rise_ratio_ask_14,rise_ratio_ask_15,rise_ratio_ask_16,\
                            rise_ratio_ask_17,rise_ratio_ask_18,rise_ratio_ask_19,rise_ratio_ask_20,\
                            rise_ratio_ask_21,rise_ratio_ask_22,rise_ratio_ask_23,rise_ratio_ask_24,\
                            rise_ratio_ask_25,rise_ratio_ask_26,rise_ratio_ask_27,rise_ratio_ask_28,\
                            rise_ratio_ask_29,rise_ratio_ask_30,W_AB_100, W_A_B_100, W_AB_010, W_A_B_010,\
                            W_AB_001,W_A_B_001, W_AB_910, W_A_B_910, W_AB_820, W_A_B_820, W_AB_730,\
                            W_A_B_730,W_AB_640, W_A_B_640, W_AB_550, W_A_B_550,W_AB_721, W_A_B_721,\
                            W_AB_532,W_A_B_532, W_AB_111, W_A_B_111, W_AB_190, W_A_B_190, W_AB_280,\
                            W_A_B_280,W_AB_370, W_A_B_370, W_AB_460, W_A_B_460, W_AB_127, W_A_B_127,\
                            W_AB_235, W_A_B_235)`

**Parameters**:
- `time1`: Input parameter
- `time2`: Input parameter
- `time_second_basic`: Input parameter
- `bid_price_1`: Input parameter
- `ask_price_1`: Input parameter
- `traded_time`: Input parameter
- `\
                            rise_ratio_ask_1`: Input parameter
- `rise_ratio_ask_2`: Input parameter
- `rise_ratio_ask_3`: Input parameter
- `rise_ratio_ask_4`: Input parameter
- `\
                            rise_ratio_ask_5`: Input parameter
- `rise_ratio_ask_6`: Input parameter
- `rise_ratio_ask_7`: Input parameter
- `rise_ratio_ask_8`: Input parameter
- `\
                            rise_ratio_ask_9`: Input parameter
- `rise_ratio_ask_10`: Input parameter
- `rise_ratio_ask_11`: Input parameter
- `rise_ratio_ask_12`: Input parameter
- `\
                            rise_ratio_ask_13`: Input parameter
- `rise_ratio_ask_14`: Input parameter
- `rise_ratio_ask_15`: Input parameter
- `rise_ratio_ask_16`: Input parameter
- `\
                            rise_ratio_ask_17`: Input parameter
- `rise_ratio_ask_18`: Input parameter
- `rise_ratio_ask_19`: Input parameter
- `rise_ratio_ask_20`: Input parameter
- `\
                            rise_ratio_ask_21`: Input parameter
- `rise_ratio_ask_22`: Input parameter
- `rise_ratio_ask_23`: Input parameter
- `rise_ratio_ask_24`: Input parameter
- `\
                            rise_ratio_ask_25`: Input parameter
- `rise_ratio_ask_26`: Input parameter
- `rise_ratio_ask_27`: Input parameter
- `rise_ratio_ask_28`: Input parameter
- `\
                            rise_ratio_ask_29`: Input parameter
- `rise_ratio_ask_30`: Input parameter
- `W_AB_100`: Input parameter
- `W_A_B_100`: Input parameter
- `W_AB_010`: Input parameter
- `W_A_B_010`: Input parameter
- `\
                            W_AB_001`: Input parameter
- `W_A_B_001`: Input parameter
- `W_AB_910`: Input parameter
- `W_A_B_910`: Input parameter
- `W_AB_820`: Input parameter
- `W_A_B_820`: Input parameter
- `W_AB_730`: Input parameter
- `\
                            W_A_B_730`: Input parameter
- `W_AB_640`: Input parameter
- `W_A_B_640`: Input parameter
- `W_AB_550`: Input parameter
- `W_A_B_550`: Input parameter
- `W_AB_721`: Input parameter
- `W_A_B_721`: Input parameter
- `\
                            W_AB_532`: Input parameter
- `W_A_B_532`: Input parameter
- `W_AB_111`: Input parameter
- `W_A_B_111`: Input parameter
- `W_AB_190`: Input parameter
- `W_A_B_190`: Input parameter
- `W_AB_280`: Input parameter
- `\
                            W_A_B_280`: Input parameter
- `W_AB_370`: Input parameter
- `W_A_B_370`: Input parameter
- `W_AB_460`: Input parameter
- `W_A_B_460`: Input parameter
- `W_AB_127`: Input parameter
- `W_A_B_127`: Input parameter
- `\
                            W_AB_235`: Input parameter
- `W_A_B_235`: Input parameter

**Functionality**: Returns computed result. Iterates over data. Contains conditional logic. Uses numerical operations. 

**Source Code**:
```python
def traded_label_one_second(time1,time2,time_second_basic,bid_price_1,ask_price_1,traded_time,\
                            rise_ratio_ask_1,rise_ratio_ask_2,rise_ratio_ask_3,rise_ratio_ask_4,\
                            rise_ratio_ask_5,rise_ratio_ask_6,rise_ratio_ask_7,rise_ratio_ask_8,\
                            rise_ratio_ask_9,rise_ratio_ask_10,rise_ratio_ask_11,rise_ratio_ask_12,\
                            rise_ratio_ask_13,rise_ratio_ask_14,rise_ratio_ask_15,rise_ratio_ask_16,\
                            rise_ratio_ask_17,rise_ratio_ask_18,rise_ratio_ask_19,rise_ratio_ask_20,\
                            rise_ratio_ask_21,rise_ratio_ask_22,rise_ratio_ask_23,rise_ratio_ask_24,\
                            rise_ratio_ask_25,rise_ratio_ask_26,rise_ratio_ask_27,rise_ratio_ask_28,\
                            rise_ratio_ask_29,rise_ratio_ask_30,W_AB_100, W_A_B_100, W_AB_010, W_A_B_010,\
                            W_AB_001,W_A_B_001, W_AB_910, W_A_B_910, W_AB_820, W_A_B_820, W_AB_730,\
                            W_A_B_730,W_AB_640, W_A_B_640, W_AB_550, W_A_B_550,W_AB_721, W_A_B_721,\
                            W_AB_532,W_A_B_532, W_AB_111, W_A_B_111, W_AB_190, W_A_B_190, W_AB_280,\
                            W_A_B_280,W_AB_370, W_A_B_370, W_AB_460, W_A_B_460, W_AB_127, W_A_B_127,\
                            W_AB_235, W_A_B_235):
    global index
    
    traded = []
    index_ = []
    
    rise_ratio_second_1 = []
    rise_ratio_second_2 = []   
    rise_ratio_second_3 = []
    rise_ratio_second_4 = []
    rise_ratio_second_5 = []
    rise_ratio_second_6 = []
    rise_ratio_second_7 = []
    rise_ratio_second_8 = []
    rise_ratio_second_9 = []
    rise_ratio_second_10 = []
    rise_ratio_second_11 = []
    rise_ratio_second_12 = []
    rise_ratio_second_13 = []
    rise_ratio_second_14 = []
    rise_ratio_second_15 = []
    rise_ratio_second_16 = []
    rise_ratio_second_17 = []
    rise_ratio_second_18 = []
    rise_ratio_second_19 = []
    rise_ratio_second_20 = []
    rise_ratio_second_21 = []
    rise_ratio_second_22 = []
    rise_ratio_second_23 = []
    rise_ratio_second_24 = []
    rise_ratio_second_25 = []
    rise_ratio_second_26 = []
    rise_ratio_second_27 = []
    rise_ratio_second_28 = []
    rise_ratio_second_29 = []
    rise_ratio_second_30 = []

    w_divid_100 = []
    w_diff_100 = []
    w_divid_010 = []
    w_diff_010 = []
    w_divid_001 = []
    w_diff_001 = []
    w_divid_910 = []
    w_diff_910 = []
    w_divid_820 = []
    w_diff_820 = []
    w_divid_730 = []
    w_diff_730 = []
    w_divid_640 = []
    w_diff_640 = []
    w_divid_550 = []
    w_diff_550 = []
    w_divid_721 = []
    w_diff_721 = []
    w_divid_532 = []
    w_diff_532 = []
    w_divid_111 = []
    w_diff_111 = []
    w_divid_190 = []
    w_diff_190 = []
    w_divid_280 = []
    w_diff_280 = []
    w_divid_370 = []
    w_diff_370 = []
    w_divid_460 = []
    w_diff_460 = []
    w_divid_127 = []
    w_diff_127 = []
    w_divid_235 = []
    w_diff_235 = []
    
    if time1 == 0:
        index_one = np.where(time_second_basic <= 0)[0][-1]
    elif time1 == 14400:
        index_one = np.where(time_second_basic <= 14400)[0][-1]
        
    for i in range(time1, time2, 1):
        if i == 0 or i == 14400:
            index_array = np.where(time_second_basic <= i)[-1]
        else:
            index_array = np.where((time_second_basic < i+1) & (time_second_basic >= i))[-1]
        
        if len(index_array) > 0:
            index = index_array[-1]
            if i == time1:
                index_.append(index)
            if i == time2 - 1:
                index_.append(index)
            if i < 25200 - traded_time:
                index_min = np.where(time_second_basic <= i + traded_time)[0][-1]
                traded_min = ask_price_1[index:index_min]
                if bid_price_1[index] > min(traded_min):
                    traded.append(1)
                else:
                    traded.append(0)
            elif i >= 25200 - traded_time:
                if bid_price_1[index] > ask_price_1[-1]:
                    traded.append(1)
                else:
                    traded.append(0)
                    
            rise_ratio_second_1.append(rise_ratio_ask_1[(index - index_one)])
            rise_ratio_second_2.append(rise_ratio_ask_2[(index - index_one)])
            rise_ratio_second_3.append(rise_ratio_ask_3[(index - index_one)])
            rise_ratio_second_4.append(rise_ratio_ask_4[(index - index_one)])
            rise_ratio_second_5.append(rise_ratio_ask_5[(index - index_one)])
            rise_ratio_second_6.append(rise_ratio_ask_6[(index - index_one)])
            rise_ratio_second_7.append(rise_ratio_ask_7[(index - index_one)])
            rise_ratio_second_8.append(rise_ratio_ask_8[(index - index_one)])
            rise_ratio_second_9.append(rise_ratio_ask_9[(index - index_one)])
            rise_ratio_second_10.append(rise_ratio_ask_10[(index - index_one)])
            rise_ratio_second_11.append(rise_ratio_ask_11[(index - index_one)])
            rise_ratio_second_12.append(rise_ratio_ask_12[(index - index_one)])
            rise_ratio_second_13.append(rise_ratio_ask_13[(index - index_one)])
            rise_ratio_second_14.append(rise_ratio_ask_14[(index - index_one)])
            rise_ratio_second_15.append(rise_ratio_ask_15[(index - index_one)])
            rise_ratio_second_16.append(rise_ratio_ask_16[(index - index_one)])
            rise_ratio_second_17.append(rise_ratio_ask_17[(index - index_one)])
            rise_ratio_second_18.append(rise_ratio_ask_18[(index - index_one)])
            rise_ratio_second_19.append(rise_ratio_ask_19[(index - index_one)])
            rise_ratio_second_20.append(rise_ratio_ask_20[(index - index_one)])
            rise_ratio_second_21.append(rise_ratio_ask_21[(index - index_one)])
            rise_ratio_second_22.append(rise_ratio_ask_22[(index - index_one)])
            rise_ratio_second_23.append(rise_ratio_ask_23[(index - index_one)])
            rise_ratio_second_24.append(rise_ratio_ask_24[(index - index_one)])
            rise_ratio_second_25.append(rise_ratio_ask_25[(index - index_one)])
            rise_ratio_second_26.append(rise_ratio_ask_26[(index - index_one)])
            rise_ratio_second_27.append(rise_ratio_ask_27[(index - index_one)])
            rise_ratio_second_28.append(rise_ratio_ask_28[(index - index_one)])
            rise_ratio_second_29.append(rise_ratio_ask_29[(index - index_one)])
            rise_ratio_second_30.append(rise_ratio_ask_30[(index - index_one)])
            
            w_divid_100.append(W_AB_100[index_one + (index - index_one)])
            w_diff_100.append(W_A_B_100[index_one + (index - index_one)])
            w_divid_010.append(W_AB_010[index_one + (index - index_one)])
            w_diff_010.append(W_A_B_010[index_one + (index - index_one)])
            w_divid_001.append(W_AB_001[index_one + (index - index_one)])
            w_diff_001.append(W_A_B_001[index_one + (index - index_one)])
            w_divid_910.append(W_AB_910[index_one + (index - index_one)])
            w_diff_910.append(W_A_B_910[index_one + (index - index_one)])
            w_divid_820.append(W_AB_820[index_one + (index - index_one)])
            w_diff_820.append(W_A_B_820[index_one + (index - index_one)])
            w_divid_730.append(W_AB_730[index_one + (index - index_one)])
            w_diff_730.append(W_A_B_730[index_one + (index - index_one)])
            w_divid_640.append(W_AB_640[index_one + (index - index_one)])
            w_diff_640.append(W_A_B_640[index_one + (index - index_one)])
            w_divid_550.append(W_AB_550[index_one + (index - index_one)])
            w_diff_550.append(W_A_B_550[index_one + (index - index_one)])
            w_divid_721.append(W_AB_721[index_one + (index - index_one)])
            w_diff_721.append(W_A_B_721[index_one + (index - index_one)])
            w_divid_532.append(W_AB_532[index_one + (index - index_one)])
            w_diff_532.append(W_A_B_532[index_one + (index - index_one)])
            w_divid_111.append(W_AB_111[index_one + (index - index_one)])
            w_diff_111.append(W_A_B_111[index_one + (index - index_one)])
            w_divid_190.append(W_AB_190[index_one + (index - index_one)])
            w_diff_190.append(W_A_B_190[index_one + (index - index_one)])
            w_divid_280.append(W_AB_280[index_one + (index - index_one)])
            w_diff_280.append(W_A_B_280[index_one + (index - index_one)])
            w_divid_370.append(W_AB_370[index_one + (index - index_one)])
            w_diff_370.append(W_A_B_370[index_one + (index - index_one)])
            w_divid_460.append(W_AB_460[index_one + (index - index_one)])
            w_diff_460.append(W_A_B_460[index_one + (index - index_one)])
            w_divid_127.append(W_AB_127[index_one + (index - index_one)])
            w_diff_127.append(W_A_B_127[index_one + (index - index_one)])
            w_divid_235.append(W_AB_235[index_one + (index - index_one)])
            w_diff_235.append(W_A_B_235[index_one + (index - index_one)])
        
        elif len(index_array) == 0:
            if i < 25200 - traded_time:
                index_min = np.where(time_second_basic <= i + traded_time)[0][-1]
                traded_min = ask_price_1[index:index_min]
                if bid_price_1[index] > min(traded_min):
                    traded.append(1)
                else:
                    traded.append(0)
            elif i >= 25200 - traded_time:
                if bid_price_1[index] > ask_price_1[-1]:
                    traded.append(1)
                else:
                    traded.append(0)
            rise_ratio_second_1.append(rise_ratio_second_1[-1])
            rise_ratio_second_2.append(rise_ratio_second_2[-1])
            rise_ratio_second_3.append(rise_ratio_second_3[-1])
            rise_ratio_second_4.append(rise_ratio_second_4[-1])
            rise_ratio_second_5.append(rise_ratio_second_5[-1])
            rise_ratio_second_6.append(rise_ratio_second_6[-1])
            rise_ratio_second_7.append(rise_ratio_second_7[-1])
            rise_ratio_second_8.append(rise_ratio_second_8[-1])
            rise_ratio_second_9.append(rise_ratio_second_9[-1])
            rise_ratio_second_10.append(rise_ratio_second_10[-1])
            rise_ratio_second_11.append(rise_ratio_second_11[-1])
            rise_ratio_second_12.append(rise_ratio_second_12[-1])
            rise_ratio_second_13.append(rise_ratio_second_13[-1])
            rise_ratio_second_14.append(rise_ratio_second_14[-1])
            rise_ratio_second_15.append(rise_ratio_second_15[-1])
            rise_ratio_second_16.append(rise_ratio_second_16[-1])
            rise_ratio_second_17.append(rise_ratio_second_17[-1])
            rise_ratio_second_18.append(rise_ratio_second_18[-1])
            rise_ratio_second_19.append(rise_ratio_second_19[-1])
            rise_ratio_second_20.append(rise_ratio_second_20[-1])
            rise_ratio_second_21.append(rise_ratio_second_21[-1])
            rise_ratio_second_22.append(rise_ratio_second_22[-1])
            rise_ratio_second_23.append(rise_ratio_second_23[-1])
            rise_ratio_second_24.append(rise_ratio_second_24[-1])
            rise_ratio_second_25.append(rise_ratio_second_25[-1])
            rise_ratio_second_26.append(rise_ratio_second_26[-1])
            rise_ratio_second_27.append(rise_ratio_second_27[-1])
            rise_ratio_second_28.append(rise_ratio_second_28[-1])
            rise_ratio_second_29.append(rise_ratio_second_29[-1])
            rise_ratio_second_30.append(rise_ratio_second_30[-1])
            
            w_divid_100.append(w_divid_100[-1])
            w_diff_100.append(w_diff_100[-1])
            w_divid_010.append(w_divid_010[-1])
            w_diff_010.append(w_diff_010[-1])
            w_divid_001.append(w_divid_001[-1])
            w_diff_001.append(w_diff_001[-1])
            w_divid_910.append(w_divid_910[-1])
            w_diff_910.append(w_diff_910[-1])
            w_divid_820.append(w_divid_820[-1])
            w_diff_820.append(w_diff_820[-1])
            w_divid_730.append(w_divid_730[-1])
            w_diff_730.append(w_diff_730[-1])
            w_divid_640.append(w_divid_640[-1])
            w_diff_640.append(w_diff_640[-1])
            w_divid_550.append(w_divid_550[-1])
            w_diff_550.append(w_diff_550[-1])
            w_divid_721.append(w_divid_721[-1])
            w_diff_721.append(w_diff_721[-1])
            w_divid_532.append(w_divid_532[-1])
            w_diff_532.append(w_diff_532[-1])
            w_divid_111.append(w_divid_111[-1])
            w_diff_111.append(w_diff_111[-1])
            w_divid_190.append(w_divid_190[-1])
            w_diff_190.append(w_diff_190[-1])
            w_divid_280.append(w_divid_280[-1])
            w_diff_280.append(w_diff_280[-1])
            w_divid_370.append(w_divid_370[-1])
            w_diff_370.append(w_diff_370[-1])
            w_divid_460.append(w_divid_460[-1])
            w_diff_460.append(w_diff_460[-1])
            w_divid_127.append(w_divid_127[-1])
            w_diff_127.append(w_diff_127[-1])
            w_divid_235.append(w_divid_235[-1])
            w_diff_235.append(w_diff_235[-1])
            
    return traded,index_,rise_ratio_second_1,rise_ratio_second_2,rise_ratio_second_3,\
            rise_ratio_second_4,rise_ratio_second_5,rise_ratio_second_6,rise_ratio_second_7,\
            rise_ratio_second_8,rise_ratio_second_9,rise_ratio_second_10,rise_ratio_second_11,\
            rise_ratio_second_12,rise_ratio_second_13,rise_ratio_second_14,rise_ratio_second_15,\
            rise_ratio_second_16,rise_ratio_second_17,rise_ratio_second_18,rise_ratio_second_19,\
            rise_ratio_second_20,rise_ratio_second_21,rise_ratio_second_22,rise_ratio_second_23,\
            rise_ratio_second_24,rise_ratio_second_25,rise_ratio_second_26,rise_ratio_second_27,\
            rise_ratio_second_28,rise_ratio_second_29,rise_ratio_second_30,w_divid_100,w_diff_100,\
            w_divid_010,w_diff_010,w_divid_001,w_diff_001,w_divid_910,w_diff_910,w_divid_820,w_diff_820,\
            w_divid_730,w_diff_730,w_divid_640,w_diff_640,w_divid_550,w_diff_550,w_divid_721,w_diff_721,\
            w_divid_532,w_diff_532,w_divid_111,w_diff_111,w_divid_190,w_diff_190,w_divid_280,w_diff_280,\
            w_divid_370,w_diff_370,w_divid_460,w_diff_460,w_divid_127,w_diff_127,w_divid_235,w_diff_235
```

**Detailed Explanation**:

Line 1: `def traded_label_one_second(time1,time2,time_second_basic,bi...`

Line 2: `rise_ratio_ask_1,rise_ratio_ask_2,rise_ratio_ask_3,rise_rati...`

Line 3: `rise_ratio_ask_5,rise_ratio_ask_6,rise_ratio_ask_7,rise_rati...`

Line 4: `rise_ratio_ask_9,rise_ratio_ask_10,rise_ratio_ask_11,rise_ra...`

Line 5: `rise_ratio_ask_13,rise_ratio_ask_14,rise_ratio_ask_15,rise_r...`

Line 6: `rise_ratio_ask_17,rise_ratio_ask_18,rise_ratio_ask_19,rise_r...`

Line 7: `rise_ratio_ask_21,rise_ratio_ask_22,rise_ratio_ask_23,rise_r...`

Line 8: `rise_ratio_ask_25,rise_ratio_ask_26,rise_ratio_ask_27,rise_r...`

Line 9: `rise_ratio_ask_29,rise_ratio_ask_30,W_AB_100, W_A_B_100, W_A...`

Line 10: `W_AB_001,W_A_B_001, W_AB_910, W_A_B_910, W_AB_820, W_A_B_820...`

Line 11: `W_A_B_730,W_AB_640, W_A_B_640, W_AB_550, W_A_B_550,W_AB_721,...`

Line 12: `W_AB_532,W_A_B_532, W_AB_111, W_A_B_111, W_AB_190, W_A_B_190...`

Line 13: `W_A_B_280,W_AB_370, W_A_B_370, W_AB_460, W_A_B_460, W_AB_127...`

Line 14: `W_AB_235, W_A_B_235):`

Line 15: `global index`

Line 17: `traded = []`
  - Variable assignment or computation

Line 18: `index_ = []`
  - Variable assignment or computation

Line 20: `rise_ratio_second_1 = []`
  - Variable assignment or computation

... and 252 more lines

---

### Cell 9

**Type**: Code Cell

**Purpose**: 
This cell defines the function `data`.

**Function Signature**: `data(month,day,traded_time)`

**Parameters**:
- `month`: Input parameter
- `day`: Input parameter
- `traded_time`: Input parameter

**Functionality**: Returns computed result. Works with pandas DataFrames. Uses numerical operations. 

**Source Code**:
```python
def data(month,day,traded_time):
    
    timestamp,order_book_ ,bid_price_1, bid_price_2, bid_price_3,\
    bid_quantity_1, bid_quantity_2, bid_quantity_3,\
    ask_price_1, ask_price_2, ask_price_3,ask_quantity_1,\
    ask_quantity_2, ask_quantity_3 = order_book(month,day)
    
    time_second,time_second_basic = time_transform(timestamp)
    Ask1 = ask_price_1[np.where(time_second_basic <= 0.0)[0][-1]:]

    before_time = 60.0 * 6
    rise_ratio_ask_1 = rise_ask(Ask1, time_second_basic, before_time)
    before_time = 60.0 * 6 + 30 
    rise_ratio_ask_2 = rise_ask(Ask1, time_second_basic, before_time)
    before_time = 60.0 * 7
    rise_ratio_ask_3 = rise_ask(Ask1, time_second_basic, before_time)
    before_time = 60.0 * 7 + 30 
    rise_ratio_ask_4 = rise_ask(Ask1, time_second_basic, before_time)
    before_time = 60.0 * 8
    rise_ratio_ask_5 = rise_ask(Ask1, time_second_basic, before_time)
    before_time = 60.0 * 8 + 30
    rise_ratio_ask_6 = rise_ask(Ask1, time_second_basic, before_time)
    before_time = 60.0 * 9
    rise_ratio_ask_7 = rise_ask(Ask1, time_second_basic, before_time)
    before_time = 60.0 * 9 + 30
    rise_ratio_ask_8 = rise_ask(Ask1, time_second_basic, before_time)
    before_time = 60.0 * 10
    rise_ratio_ask_9 = rise_ask(Ask1, time_second_basic, before_time)
    before_time = 60.0 * 10 + 30
    rise_ratio_ask_10 = rise_ask(Ask1, time_second_basic, before_time)
    before_time = 60.0 * 11
    rise_ratio_ask_11 = rise_ask(Ask1, time_second_basic, before_time)
    before_time = 60.0 * 11 + 30
    rise_ratio_ask_12 = rise_ask(Ask1, time_second_basic, before_time)
    before_time = 60.0 * 12
    rise_ratio_ask_13 = rise_ask(Ask1, time_second_basic, before_time)
    before_time = 60.0 * 12 + 30
    rise_ratio_ask_14 = rise_ask(Ask1, time_second_basic, before_time)
    before_time = 60.0 * 13
    rise_ratio_ask_15 = rise_ask(Ask1, time_second_basic, before_time)
    before_time = 60.0 * 13 + 30
    rise_ratio_ask_16 = rise_ask(Ask1, time_second_basic, before_time)
    before_time = 60.0 * 14
    rise_ratio_ask_17 = rise_ask(Ask1, time_second_basic, before_time)
    before_time = 60.0 * 14 + 30 
    rise_ratio_ask_18 = rise_ask(Ask1, time_second_basic, before_time)
    before_time = 60.0 * 15
    rise_ratio_ask_19 = rise_ask(Ask1, time_second_basic, before_time)
    before_time = 60.0 * 15 + 30
    rise_ratio_ask_20 = rise_ask(Ask1, time_second_basic, before_time)
    before_time = 60.0 * 16
    rise_ratio_ask_21 = rise_ask(Ask1, time_second_basic, before_time)
    before_time = 60.0 * 16 + 30
    rise_ratio_ask_22 = rise_ask(Ask1, time_second_basic, before_time)
    before_time = 60.0 * 17
    rise_ratio_ask_23 = rise_ask(Ask1, time_second_basic, before_time)
    before_time = 60.0 * 17 + 30
    rise_ratio_ask_24 = rise_ask(Ask1, time_second_basic, before_time)
    before_time = 60.0 * 18
    rise_ratio_ask_25 = rise_ask(Ask1, time_second_basic, before_time)
    before_time = 60.0 * 18 + 30
    rise_ratio_ask_26 = rise_ask(Ask1, time_second_basic, before_time)
    before_time = 60.0 * 19
    rise_ratio_ask_27 = rise_ask(Ask1, time_second_basic, before_time)
    before_time = 60.0 * 19 + 30
    rise_ratio_ask_28 = rise_ask(Ask1, time_second_basic, before_time)
    before_time = 60.0 * 20 
    rise_ratio_ask_29 = rise_ask(Ask1, time_second_basic, before_time)
    before_time = 60.0 * 20 + 30
    rise_ratio_ask_30 = rise_ask(Ask1, time_second_basic, before_time)
    
    #Weight Depth
    w1,w2,w3 = [100.0, 0.0, 0.0]
    W_AB_100 , W_A_B_100 = weight_pecentage(w1,w2,w3,ask_quantity_1,ask_quantity_2,ask_quantity_3,\
                     bid_quantity_1,bid_quantity_2,bid_quantity_3)
    w1,w2,w3 = [0.0, 100.0, 0.0]
    W_AB_010 , W_A_B_010 = weight_pecentage(w1,w2,w3,ask_quantity_1,ask_quantity_2,ask_quantity_3,\
                     bid_quantity_1,bid_quantity_2,bid_quantity_3)
    w1,w2,w3 = [0.0, 0.0, 100.0]
    W_AB_001 , W_A_B_001 = weight_pecentage(w1,w2,w3,ask_quantity_1,ask_quantity_2,ask_quantity_3,\
                     bid_quantity_1,bid_quantity_2,bid_quantity_3)
    w1,w2,w3 = [90.0, 10.0, 0.0]
    W_AB_910 , W_A_B_910 = weight_pecentage(w1,w2,w3,ask_quantity_1,ask_quantity_2,ask_quantity_3,\
                     bid_quantity_1,bid_quantity_2,bid_quantity_3)
    w1,w2,w3 = [80.0, 20.0, 0.0]
    W_AB_820 , W_A_B_820 = weight_pecentage(w1,w2,w3,ask_quantity_1,ask_quantity_2,ask_quantity_3,\
                     bid_quantity_1,bid_quantity_2,bid_quantity_3)
    w1,w2,w3 = [70.0, 30.0, 0.0]
    W_AB_730 , W_A_B_730 = weight_pecentage(w1,w2,w3,ask_quantity_1,ask_quantity_2,ask_quantity_3,\
                     bid_quantity_1,bid_quantity_2,bid_quantity_3)
    w1,w2,w3 = [60.0, 40.0, 0.0]
    W_AB_640 , W_A_B_640 = weight_pecentage(w1,w2,w3,ask_quantity_1,ask_quantity_2,ask_quantity_3,\
                     bid_quantity_1,bid_quantity_2,bid_quantity_3)
    w1,w2,w3 = [50.0, 50.0, 0.0]
    W_AB_550 , W_A_B_550 = weight_pecentage(w1,w2,w3,ask_quantity_1,ask_quantity_2,ask_quantity_3,\
                     bid_quantity_1,bid_quantity_2,bid_quantity_3)
    w1,w2,w3 = [70.0, 20.0, 10.0]
    W_AB_721 , W_A_B_721 = weight_pecentage(w1,w2,w3,ask_quantity_1,ask_quantity_2,ask_quantity_3,\
                     bid_quantity_1,bid_quantity_2,bid_quantity_3)
    w1,w2,w3 = [50.0, 30.0, 20.0]
    W_AB_532 , W_A_B_532 = weight_pecentage(w1,w2,w3,ask_quantity_1,ask_quantity_2,ask_quantity_3,\
                     bid_quantity_1,bid_quantity_2,bid_quantity_3)
    w1,w2,w3 = [1.0, 1.0, 1.0]
    W_AB_111 , W_A_B_111 = weight_pecentage(w1,w2,w3,ask_quantity_1,ask_quantity_2,ask_quantity_3,\
                     bid_quantity_1,bid_quantity_2,bid_quantity_3)
    w1,w2,w3 = [10.0, 90.0, 1.0]
    W_AB_190 , W_A_B_190 = weight_pecentage(w1,w2,w3,ask_quantity_1,ask_quantity_2,ask_quantity_3,\
                     bid_quantity_1,bid_quantity_2,bid_quantity_3)
    w1,w2,w3 = [20.0, 80.0, 0.0]
    W_AB_280 , W_A_B_280 = weight_pecentage(w1,w2,w3,ask_quantity_1,ask_quantity_2,ask_quantity_3,\
                     bid_quantity_1,bid_quantity_2,bid_quantity_3)
    w1,w2,w3 = [30.0, 70.0, 0.0]
    W_AB_370 , W_A_B_370 = weight_pecentage(w1,w2,w3,ask_quantity_1,ask_quantity_2,ask_quantity_3,\
                     bid_quantity_1,bid_quantity_2,bid_quantity_3)
    w1,w2,w3 = [40.0, 60.0, 0.0]
    W_AB_460 , W_A_B_460 = weight_pecentage(w1,w2,w3,ask_quantity_1,ask_quantity_2,ask_quantity_3,\
                     bid_quantity_1,bid_quantity_2,bid_quantity_3)
    w1,w2,w3 = [10.0, 20.0, 70.0]
    W_AB_127 , W_A_B_127 = weight_pecentage(w1,w2,w3,ask_quantity_1,ask_quantity_2,ask_quantity_3,\
                     bid_quantity_1,bid_quantity_2,bid_quantity_3)
    w1,w2,w3 = [20.0, 30.0, 50.0]
    W_AB_235 , W_A_B_235 = weight_pecentage(w1,w2,w3,ask_quantity_1,ask_quantity_2,ask_quantity_3,\
                     bid_quantity_1,bid_quantity_2,bid_quantity_3)
    
    data_2014_UP =\
    Feature_DataFrame_UP(traded_time,time_second_basic,bid_price_1,ask_price_1,rise_ratio_ask_1,\
                         rise_ratio_ask_2,rise_ratio_ask_3,rise_ratio_ask_4,rise_ratio_ask_5,\
                         rise_ratio_ask_6,rise_ratio_ask_7,rise_ratio_ask_8,rise_ratio_ask_9,\
                         rise_ratio_ask_10,rise_ratio_ask_11,rise_ratio_ask_12,rise_ratio_ask_13,\
                         rise_ratio_ask_14,rise_ratio_ask_15,rise_ratio_ask_16,rise_ratio_ask_17,\
                         rise_ratio_ask_18,rise_ratio_ask_19,rise_ratio_ask_20,rise_ratio_ask_21,\
                         rise_ratio_ask_22,rise_ratio_ask_23,rise_ratio_ask_24,rise_ratio_ask_25,\
                         rise_ratio_ask_26,rise_ratio_ask_27,rise_ratio_ask_28,rise_ratio_ask_29,\
                         rise_ratio_ask_30,W_AB_100, W_A_B_100, W_AB_010, W_A_B_010, W_AB_001,\
                         W_A_B_001, W_AB_910, W_A_B_910, W_AB_820, W_A_B_820, W_AB_730 , W_A_B_730,\
                         W_AB_640, W_A_B_640, W_AB_550, W_A_B_550,W_AB_721, W_A_B_721, W_AB_532,\
                         W_A_B_532, W_AB_111, W_A_B_111, W_AB_190, W_A_B_190, W_AB_280 , W_A_B_280,\
                         W_AB_370, W_A_B_370, W_AB_460, W_A_B_460, W_AB_127, W_A_B_127, W_AB_235, W_A_B_235)
    data_2014_DOWN =\
    Feature_DataFrame_DOWN(traded_time,time_second_basic,bid_price_1,ask_price_1,rise_ratio_ask_1,\
                           rise_ratio_ask_2,rise_ratio_ask_3,rise_ratio_ask_4,rise_ratio_ask_5,\
                           rise_ratio_ask_6,rise_ratio_ask_7,rise_ratio_ask_8,rise_ratio_ask_9,\
                           rise_ratio_ask_10,rise_ratio_ask_11,rise_ratio_ask_12,rise_ratio_ask_13,\
                           rise_ratio_ask_14,rise_ratio_ask_15,rise_ratio_ask_16,rise_ratio_ask_17,\
                           rise_ratio_ask_18,rise_ratio_ask_19,rise_ratio_ask_20,rise_ratio_ask_21,\
                           rise_ratio_ask_22,rise_ratio_ask_23,rise_ratio_ask_24,rise_ratio_ask_25,\
                           rise_ratio_ask_26,rise_ratio_ask_27,rise_ratio_ask_28,rise_ratio_ask_29,\
                           rise_ratio_ask_30,W_AB_100, W_A_B_100, W_AB_010, W_A_B_010, W_AB_001,\
                           W_A_B_001, W_AB_910, W_A_B_910, W_AB_820, W_A_B_820, W_AB_730 , W_A_B_730,\
                           W_AB_640, W_A_B_640, W_AB_550, W_A_B_550,W_AB_721, W_A_B_721, W_AB_532,\
                           W_A_B_532, W_AB_111, W_A_B_111, W_AB_190, W_A_B_190, W_AB_280 , W_A_B_280,\
                           W_AB_370, W_A_B_370, W_AB_460, W_A_B_460, W_AB_127, W_A_B_127, W_AB_235, W_A_B_235)

    
    return data_2014_UP,data_2014_DOWN,len(W_AB_111)#,trade_1,trade_2#,timestamp
```

**Detailed Explanation**:

Line 1: `def data(month,day,traded_time):`

Line 3: `timestamp,order_book_ ,bid_price_1, bid_price_2, bid_price_3...`

Line 4: `bid_quantity_1, bid_quantity_2, bid_quantity_3,\`

Line 5: `ask_price_1, ask_price_2, ask_price_3,ask_quantity_1,\`

Line 6: `ask_quantity_2, ask_quantity_3 = order_book(month,day)`
  - Variable assignment or computation

Line 8: `time_second,time_second_basic = time_transform(timestamp)`
  - Variable assignment or computation

Line 9: `Ask1 = ask_price_1[np.where(time_second_basic <= 0.0)[0][-1]...`
  - Variable assignment or computation

Line 11: `before_time = 60.0 * 6`
  - Variable assignment or computation

Line 12: `rise_ratio_ask_1 = rise_ask(Ask1, time_second_basic, before_...`
  - Variable assignment or computation

Line 13: `before_time = 60.0 * 6 + 30`
  - Variable assignment or computation

Line 14: `rise_ratio_ask_2 = rise_ask(Ask1, time_second_basic, before_...`
  - Variable assignment or computation

Line 15: `before_time = 60.0 * 7`
  - Variable assignment or computation

Line 16: `rise_ratio_ask_3 = rise_ask(Ask1, time_second_basic, before_...`
  - Variable assignment or computation

Line 17: `before_time = 60.0 * 7 + 30`
  - Variable assignment or computation

Line 18: `rise_ratio_ask_4 = rise_ask(Ask1, time_second_basic, before_...`
  - Variable assignment or computation

Line 19: `before_time = 60.0 * 8`
  - Variable assignment or computation

Line 20: `rise_ratio_ask_5 = rise_ask(Ask1, time_second_basic, before_...`
  - Variable assignment or computation

... and 135 more lines

---

### Cell 10

**Type**: Code Cell

**Purpose**: 
This cell defines the function `train_test_to_csv`.

**Function Signature**: `train_test_to_csv(month,day,traded_time)`

**Parameters**:
- `month`: Input parameter
- `day`: Input parameter
- `traded_time`: Input parameter

**Functionality**: 

**Source Code**:
```python
def train_test_to_csv(month,day,traded_time):
    data_UP,data_DOWN,len_ = data(month,day,traded_time)
    path_up = '/home/rory/Demo/Data_Transformation/Train_Test_Builder/order_book_3_2014'\
            +'_'+str(month)+'_'+str(day)+'_'+'UP'+'.csv'
    path_down = '/home/rory/Demo/Data_Transformation/Train_Test_Builder/order_book_3_2014'\
            +'_'+str(month)+'_'+str(day)+'_'+'DOWN'+'.csv'
    data_UP.to_csv(path_up, index = False)
    data_DOWN.to_csv(path_down, index = False)    
```

**Detailed Explanation**:

Line 1: `def train_test_to_csv(month,day,traded_time):`

Line 2: `data_UP,data_DOWN,len_ = data(month,day,traded_time)`
  - Variable assignment or computation

Line 3: `path_up = '/home/rory/Demo/Data_Transformation/Train_Test_Bu...`
  - Variable assignment or computation

Line 4: `+'_'+str(month)+'_'+str(day)+'_'+'UP'+'.csv'`

Line 5: `path_down = '/home/rory/Demo/Data_Transformation/Train_Test_...`
  - Variable assignment or computation

Line 6: `+'_'+str(month)+'_'+str(day)+'_'+'DOWN'+'.csv'`

Line 7: `data_UP.to_csv(path_up, index = False)`
  - Variable assignment or computation

Line 8: `data_DOWN.to_csv(path_down, index = False)`
  - Variable assignment or computation

---

### Cell 11

**Type**: Code Cell

**Purpose**: 
This cell executes code logic.

**Source Code**:
```python
month = 1
day_ = [2]
traded_time = 600
for i in day_:
    print i
    train_test_to_csv(month,i,600)
```

**Detailed Explanation**:

Line 1: `month = 1`
  - Variable assignment or computation

Line 2: `day_ = [2]`
  - Variable assignment or computation

Line 3: `traded_time = 600`
  - Variable assignment or computation

Line 4: `for i in day_:`
  - Loop iteration begins

Line 5: `print i`

Line 6: `train_test_to_csv(month,i,600)`

**Cell Outputs**:
- Output type: stream

---

### Cell 12

**Type**: Code Cell

**Purpose**: 
This cell executes code logic.

**Source Code**:
```python

```

**Detailed Explanation**:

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

### `order_book(month,day)`

Function defined in this notebook.

### `time_transform(timestamp_time)`

Function defined in this notebook.

### `weight_pecentage(w1,w2,w3,ask_quantity_1,ask_quantity_2,ask_quantity_3,\
                     bid_quantity_1,bid_quantity_2,bid_quantity_3)`

Function defined in this notebook.

### `Feature_DataFrame_UP(traded_time,time_second_basic,bid_price_1,ask_price_1,rise_ratio_ask_1,\
                         rise_ratio_ask_2,rise_ratio_ask_3,rise_ratio_ask_4,rise_ratio_ask_5,\
                         rise_ratio_ask_6,rise_ratio_ask_7,rise_ratio_ask_8,rise_ratio_ask_9,\
                         rise_ratio_ask_10,rise_ratio_ask_11,rise_ratio_ask_12,rise_ratio_ask_13,\
                         rise_ratio_ask_14,rise_ratio_ask_15,rise_ratio_ask_16,rise_ratio_ask_17,\
                         rise_ratio_ask_18,rise_ratio_ask_19,rise_ratio_ask_20,rise_ratio_ask_21,\
                         rise_ratio_ask_22,rise_ratio_ask_23,rise_ratio_ask_24,rise_ratio_ask_25,\
                         rise_ratio_ask_26,rise_ratio_ask_27,rise_ratio_ask_28,rise_ratio_ask_29,\
                         rise_ratio_ask_30,W_AB_100, W_A_B_100, W_AB_010, W_A_B_010, W_AB_001,\
                         W_A_B_001, W_AB_910, W_A_B_910, W_AB_820, W_A_B_820, W_AB_730 , W_A_B_730,\
                         W_AB_640, W_A_B_640, W_AB_550, W_A_B_550,W_AB_721, W_A_B_721, W_AB_532,\
                         W_A_B_532, W_AB_111, W_A_B_111, W_AB_190, W_A_B_190, W_AB_280 , W_A_B_280,\
                         W_AB_370, W_A_B_370, W_AB_460, W_A_B_460, W_AB_127, W_A_B_127, W_AB_235, W_A_B_235)`

Function defined in this notebook.

### `Feature_DataFrame_DOWN(traded_time,time_second_basic,bid_price_1,ask_price_1,rise_ratio_ask_1,\
                         rise_ratio_ask_2,rise_ratio_ask_3,rise_ratio_ask_4,rise_ratio_ask_5,\
                         rise_ratio_ask_6,rise_ratio_ask_7,rise_ratio_ask_8,rise_ratio_ask_9,\
                         rise_ratio_ask_10,rise_ratio_ask_11,rise_ratio_ask_12,rise_ratio_ask_13,\
                         rise_ratio_ask_14,rise_ratio_ask_15,rise_ratio_ask_16,rise_ratio_ask_17,\
                         rise_ratio_ask_18,rise_ratio_ask_19,rise_ratio_ask_20,rise_ratio_ask_21,\
                         rise_ratio_ask_22,rise_ratio_ask_23,rise_ratio_ask_24,rise_ratio_ask_25,\
                         rise_ratio_ask_26,rise_ratio_ask_27,rise_ratio_ask_28,rise_ratio_ask_29,\
                         rise_ratio_ask_30,W_AB_100, W_A_B_100, W_AB_010, W_A_B_010, W_AB_001,\
                         W_A_B_001, W_AB_910, W_A_B_910, W_AB_820, W_A_B_820, W_AB_730 , W_A_B_730,\
                         W_AB_640, W_A_B_640, W_AB_550, W_A_B_550,W_AB_721, W_A_B_721, W_AB_532,\
                         W_A_B_532, W_AB_111, W_A_B_111, W_AB_190, W_A_B_190, W_AB_280 , W_A_B_280,\
                         W_AB_370, W_A_B_370, W_AB_460, W_A_B_460, W_AB_127, W_A_B_127, W_AB_235, W_A_B_235)`

Function defined in this notebook.

### `rise_ask(Ask1,timestamp_time_second,before_time)`

Function defined in this notebook.

### `traded_label_one_second(time1,time2,time_second_basic,bid_price_1,ask_price_1,traded_time,\
                            rise_ratio_ask_1,rise_ratio_ask_2,rise_ratio_ask_3,rise_ratio_ask_4,\
                            rise_ratio_ask_5,rise_ratio_ask_6,rise_ratio_ask_7,rise_ratio_ask_8,\
                            rise_ratio_ask_9,rise_ratio_ask_10,rise_ratio_ask_11,rise_ratio_ask_12,\
                            rise_ratio_ask_13,rise_ratio_ask_14,rise_ratio_ask_15,rise_ratio_ask_16,\
                            rise_ratio_ask_17,rise_ratio_ask_18,rise_ratio_ask_19,rise_ratio_ask_20,\
                            rise_ratio_ask_21,rise_ratio_ask_22,rise_ratio_ask_23,rise_ratio_ask_24,\
                            rise_ratio_ask_25,rise_ratio_ask_26,rise_ratio_ask_27,rise_ratio_ask_28,\
                            rise_ratio_ask_29,rise_ratio_ask_30,W_AB_100, W_A_B_100, W_AB_010, W_A_B_010,\
                            W_AB_001,W_A_B_001, W_AB_910, W_A_B_910, W_AB_820, W_A_B_820, W_AB_730,\
                            W_A_B_730,W_AB_640, W_A_B_640, W_AB_550, W_A_B_550,W_AB_721, W_A_B_721,\
                            W_AB_532,W_A_B_532, W_AB_111, W_A_B_111, W_AB_190, W_A_B_190, W_AB_280,\
                            W_A_B_280,W_AB_370, W_A_B_370, W_AB_460, W_A_B_460, W_AB_127, W_A_B_127,\
                            W_AB_235, W_A_B_235)`

Function defined in this notebook.

### `data(month,day,traded_time)`

Function defined in this notebook.

### `train_test_to_csv(month,day,traded_time)`

Function defined in this notebook.

