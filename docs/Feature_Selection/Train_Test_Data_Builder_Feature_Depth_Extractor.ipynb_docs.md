# Documentation: Train_Test_Data_Builder_Feature_Depth_Extractor.ipynb

## File Metadata
- **File Path**: `Feature_Selection/Train_Test_Data_Builder_Feature_Depth_Extractor.ipynb`
- **File Size**: 3,899,308 bytes
- **File Type**: .ipynb
- **Last Modified**: 2025-11-15T09:46:06.320622

## Overview

This file is part of the SGX Full OrderBook Tick Data Trading Strategy repository.

### Notebook Type: Jupyter Notebook

#### Purpose
Train_Test_Data_Builder_Feature_Depth_Extractor.ipynb is a Jupyter notebook containing executable Python code and markdown documentation.

#### Structure
- **Total Cells**: 34
- **Code Cells**: 31
- **Markdown Cells**: 3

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
def order_book(month,day):
    data = []
    datapath = '/home/bigdatas16/SGX-OrderBook-Tick-Data-Trading-Strategy-/High_Frequency_Trading_Strategy_using_machine_learning/Limit_Order_Book_Best_3/order
```

**Cell 3 (Code)**:
```python
def time_transform(timestamp_time):
    time_second_basic = []
    time_second = []
    for i in range(0,len(timestamp_time),1):
        second = float(timestamp_time[i][11])*36000 + float(timestamp_t
```

**Cell 4 (Code)**:
```python
month = 1
day = 2
timestamp,order_book,bid_price_1,bid_price_2,bid_price_3,\
bid_quantity_1,bid_quantity_2,bid_quantity_3,\
ask_price_1,ask_price_2,ask_price_3,ask_quantity_1,\
ask_quantity_2,ask_quan
```

**Cell 5 (Code)**:
```python
time_second,time_second_basic = time_transform(timestamp)
```

**Cell 6 (Code)**:
```python
def traded_label_one_second(time1,time2,time_second_basic,bid_price_1,ask_price_1):
    traded = []
    for i in range(time1,time2,1):
        index = np.where(time_second_basic <= i)[0][-1]
        i
```

**Cell 7 (Code)**:
```python
def traded_label_micsecond(time1,time2,time_second_basic,bid_price_1,ask_price_1):
    traded = []
    micsecond = time_second_basic[np.where((time_second_basic >= time1) & (time_second_basic <= time2
```

**Cell 8 (Code)**:
```python

```

**Cell 9 (Code)**:
```python
import matplotlib.pyplot as plt
plt.figure(figsize = (16,6))
plt.grid()
plot(ask_price_1[2:len(ask_price_1)],label = 'Ask1',color = 'b')
plot(bid_price_1[2:len(ask_price_1)],label = 'Bid1',color = 'r'
```

**Cell 10 (Markdown)**: #### Bid 1 & Ask 1...


... and 24 more cells.


#### Key Functions and Classes

**Functions**:
- `order_book()`
- `time_transform()`
- `traded_label_one_second()`
- `traded_label_micsecond()`


#### Usage

This notebook can be executed in Jupyter Lab or Jupyter Notebook:

```bash
jupyter notebook Train_Test_Data_Builder_Feature_Depth_Extractor.ipynb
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
    datapath = '/home/bigdatas16/SGX-OrderBook-Tick-Data-Trading-Strategy-/High_Frequency_Trading_Strategy_using_machine_learning/Limit_Order_Book_Best_3/order_book_3_2014'\
                + '_' + str(month) + '_' + str(day) + '.csv'
    order_book = pd.read_csv(datapath,sep=',')#,encoding = 'utf-8')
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

Line 3: `datapath = '/home/bigdatas16/SGX-OrderBook-Tick-Data-Trading...`
  - Variable assignment or computation

Line 4: `+ '_' + str(month) + '_' + str(day) + '.csv'`

Line 5: `order_book = pd.read_csv(datapath,sep=',')#,encoding = 'utf-...`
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

### Cell 3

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

### Cell 4

**Type**: Code Cell

**Purpose**: 
This cell executes code logic.

**Source Code**:
```python
month = 1
day = 2
timestamp,order_book,bid_price_1,bid_price_2,bid_price_3,\
bid_quantity_1,bid_quantity_2,bid_quantity_3,\
ask_price_1,ask_price_2,ask_price_3,ask_quantity_1,\
ask_quantity_2,ask_quantity_3 = order_book(month,day)
```

**Detailed Explanation**:

Line 1: `month = 1`
  - Variable assignment or computation

Line 2: `day = 2`
  - Variable assignment or computation

Line 3: `timestamp,order_book,bid_price_1,bid_price_2,bid_price_3,\`

Line 4: `bid_quantity_1,bid_quantity_2,bid_quantity_3,\`

Line 5: `ask_price_1,ask_price_2,ask_price_3,ask_quantity_1,\`

Line 6: `ask_quantity_2,ask_quantity_3 = order_book(month,day)`
  - Variable assignment or computation

---

### Cell 5

**Type**: Code Cell

**Purpose**: 
This cell executes code logic.

**Source Code**:
```python
time_second,time_second_basic = time_transform(timestamp)
```

**Detailed Explanation**:

Line 1: `time_second,time_second_basic = time_transform(timestamp)`
  - Variable assignment or computation

---

### Cell 6

**Type**: Code Cell

**Purpose**: 
This cell defines the function `traded_label_one_second`.

**Function Signature**: `traded_label_one_second(time1,time2,time_second_basic,bid_price_1,ask_price_1)`

**Parameters**:
- `time1`: Input parameter
- `time2`: Input parameter
- `time_second_basic`: Input parameter
- `bid_price_1`: Input parameter
- `ask_price_1`: Input parameter

**Functionality**: Returns computed result. Iterates over data. Contains conditional logic. Uses numerical operations. 

**Source Code**:
```python
def traded_label_one_second(time1,time2,time_second_basic,bid_price_1,ask_price_1):
    traded = []
    for i in range(time1,time2,1):
        index = np.where(time_second_basic <= i)[0][-1]
        if i < 25200 - 900:
            index_15_min = np.where(time_second_basic <= i + 900)[0][-1]
            if bid_price_1[index] > min(ask_price_1[index:index_15_min]):
                traded.append(1)
            else:
                traded.append(0)
        #print index,index_15_min
    return traded
# 09:00 ~ 09:15
time1 = 0
time2 = 900
traded_1 = traded_label_one_second(time1,time2,time_second_basic,bid_price_1,ask_price_1)
len(np.where(np.array(traded_1) == 0)[0]),len(np.where(np.array(traded_1) == 1)[0])

# 09:15 ~ 11:30
time1 = 900+1
time2 = 9000
traded_2 = traded_label_one_second(time1,time2,time_second_basic,bid_price_1,ask_price_1)
len(np.where(np.array(traded_2) == 0)[0]),len(np.where(np.array(traded_2) == 1)[0])

# 11:30 ~ 1:00
time1 = 9000+1
time2 = 14400
traded_3 = traded_label_one_second(time1,time2,time_second_basic,bid_price_1,ask_price_1)
len(np.where(np.array(traded_3) == 0)[0]),len(np.where(np.array(traded_3) == 1)[0])

# 01:00 ~ 16:00
time1 = 14400+1
time2 = 25200
traded_4 = traded_label_one_second(time1,time2,time_second_basic,bid_price_1,ask_price_1)
len(np.where(np.array(traded_4) == 0)[0]),len(np.where(np.array(traded_4) == 1)[0])

```

**Detailed Explanation**:

Line 1: `def traded_label_one_second(time1,time2,time_second_basic,bi...`

Line 2: `traded = []`
  - Variable assignment or computation

Line 3: `for i in range(time1,time2,1):`
  - Loop iteration begins

Line 4: `index = np.where(time_second_basic <= i)[0][-1]`
  - Variable assignment or computation

Line 5: `if i < 25200 - 900:`
  - Conditional check

Line 6: `index_15_min = np.where(time_second_basic <= i + 900)[0][-1]`
  - Variable assignment or computation

Line 7: `if bid_price_1[index] > min(ask_price_1[index:index_15_min])...`
  - Conditional check

Line 8: `traded.append(1)`

Line 9: `else:`

Line 10: `traded.append(0)`

Line 12: `return traded`
  - Returns value from function

Line 14: `time1 = 0`
  - Variable assignment or computation

Line 15: `time2 = 900`
  - Variable assignment or computation

Line 16: `traded_1 = traded_label_one_second(time1,time2,time_second_b...`
  - Variable assignment or computation

Line 17: `len(np.where(np.array(traded_1) == 0)[0]),len(np.where(np.ar...`
  - Variable assignment or computation

Line 20: `time1 = 900+1`
  - Variable assignment or computation

... and 16 more lines

**Cell Outputs**:
- Output type: execute_result

---

### Cell 7

**Type**: Code Cell

**Purpose**: 
This cell defines the function `traded_label_micsecond`.

**Function Signature**: `traded_label_micsecond(time1,time2,time_second_basic,bid_price_1,ask_price_1)`

**Parameters**:
- `time1`: Input parameter
- `time2`: Input parameter
- `time_second_basic`: Input parameter
- `bid_price_1`: Input parameter
- `ask_price_1`: Input parameter

**Functionality**: Returns computed result. Iterates over data. Contains conditional logic. Uses numerical operations. 

**Source Code**:
```python
def traded_label_micsecond(time1,time2,time_second_basic,bid_price_1,ask_price_1):
    traded = []
    micsecond = time_second_basic[np.where((time_second_basic >= time1) & (time_second_basic <= time2))]
    for i in range(0,len(micsecond),1):
        index = np.where(time_second_basic <= micsecond[i])[0][-1]
        index_15_min = np.where(time_second_basic <= micsecond[i] + 900)[0][-1]
        if bid_price_1[index] > min(ask_price_1[index:index_15_min]):
            traded.append(1)
        else:
            traded.append(0)
    print index,index_15_min
    return traded

# 09:00 ~ 09:15
#time1 = 0
#time2 = 900
#traded_micsecond_1 = traded_label_micsecond(time1,time2,time_second_basic,bid_price_1,ask_price_1)
#len(np.where(np.array(traded_micsecond_1) == 0)[0]),len(np.where(np.array(traded_micsecond_1) == 1)[0])

# 09:15 ~ 11:30
#time1 = 900+1
#time2 = 9000
#traded_micsecond_2 = traded_label_micsecond(time1,time2,time_second_basic,bid_price_1,ask_price_1)
#len(np.where(np.array(traded_micsecond_2) == 0)[0]),len(np.where(np.array(traded_micsecond_2) == 1)[0])

# 11:30 ~ 1:00
#time1 = 9000+1
#time2 = 14400
#traded_micsecond_3 = traded_label_micsecond(time1,time2,time_second_basic,bid_price_1,ask_price_1)
#len(np.where(np.array(traded_micsecond_3) == 0)[0]),len(np.where(np.array(traded_micsecond_3) == 1)[0])

# 01:00 ~ 16:00
time1 = 14400+1
time2 = 25200 - 900
traded_micsecond_4 = traded_label_micsecond(time1,time2,time_second_basic,bid_price_1,ask_price_1)
len(np.where(np.array(traded_micsecond_4) == 0)[0]),len(np.where(np.array(traded_micsecond_4) == 1)[0])

```

**Detailed Explanation**:

Line 1: `def traded_label_micsecond(time1,time2,time_second_basic,bid...`

Line 2: `traded = []`
  - Variable assignment or computation

Line 3: `micsecond = time_second_basic[np.where((time_second_basic >=...`
  - Variable assignment or computation

Line 4: `for i in range(0,len(micsecond),1):`
  - Loop iteration begins

Line 5: `index = np.where(time_second_basic <= micsecond[i])[0][-1]`
  - Variable assignment or computation

Line 6: `index_15_min = np.where(time_second_basic <= micsecond[i] + ...`
  - Variable assignment or computation

Line 7: `if bid_price_1[index] > min(ask_price_1[index:index_15_min])...`
  - Conditional check

Line 8: `traded.append(1)`

Line 9: `else:`

Line 10: `traded.append(0)`

Line 11: `print index,index_15_min`

Line 12: `return traded`
  - Returns value from function

... and 17 more lines

**Cell Outputs**:
- Output type: stream
- Output type: execute_result

---

### Cell 8

**Type**: Code Cell

**Purpose**: 
This cell executes code logic.

**Source Code**:
```python

```

**Detailed Explanation**:

---

### Cell 9

**Type**: Code Cell

**Purpose**: 
This cell imports necessary libraries and dependencies for the notebook.

**Imported Modules**:
- `matplotlib`: Plotting and visualization library

**Source Code**:
```python
import matplotlib.pyplot as plt
plt.figure(figsize = (16,6))
plt.grid()
plot(ask_price_1[2:len(ask_price_1)],label = 'Ask1',color = 'b')
plot(bid_price_1[2:len(ask_price_1)],label = 'Bid1',color = 'r')
plt.ylim(6980,7140)
plt.xlabel("Microsecond")
plt.ylabel("A50 Price")
plt.legend(loc = 1)
```

**Detailed Explanation**:

Line 1: `import matplotlib.pyplot as plt`

Line 2: `plt.figure(figsize = (16,6))`
  - Variable assignment or computation

Line 3: `plt.grid()`

Line 4: `plot(ask_price_1[2:len(ask_price_1)],label = 'Ask1',color = ...`
  - Variable assignment or computation

Line 5: `plot(bid_price_1[2:len(ask_price_1)],label = 'Bid1',color = ...`
  - Variable assignment or computation

Line 6: `plt.ylim(6980,7140)`

Line 7: `plt.xlabel("Microsecond")`

Line 8: `plt.ylabel("A50 Price")`

Line 9: `plt.legend(loc = 1)`
  - Variable assignment or computation

**Cell Outputs**:
- Output type: execute_result
- Output type: display_data

---

### Cell 10

**Type**: Markdown Cell

**Content**:

#### Bid 1 & Ask 1

---

### Cell 11

**Type**: Code Cell

**Purpose**: 
This cell executes code logic.

**Source Code**:
```python
#Open 0 ~ 09:15
time1 = 294
time2 = 1021
plt.figure(figsize = (20,24))
plt.subplot(711)
plt.grid()
plot(ask_price_1[time1:time2],label = 'Ask1',color = 'b')
plot(bid_price_1[time1:time2],label = 'Bid1',color = 'r')
plt.ylim(7060,7140)
plt.xlabel("Microsecond")
plt.ylabel("A50 Price")
plt.legend(loc = 1)

plt.subplot(712)
plt.grid()
plot(traded_micsecond_1,label = 'Traded_Label',color = 'b')
plt.ylim(-0.5,1.5)
plt.xlabel("Second")
plt.ylabel("A50 Price")
plt.legend(loc = 1)

plt.subplot(713)
plt.grid()
plot(ask_quantity_1[time1:time2],label = 'Ask1',color = 'b')
plot(bid_quantity_1[time1:time2],label = 'Bid1',color = 'r')
plt.ylim(0,400)
plt.xlabel("Microsecond")
plt.ylabel("A50 Quantity 1")
plt.legend(loc = 1)
plt.subplot(714)
plt.grid()
plot(ask_quantity_1[time1:time2],label = 'Ask1',color = 'b')
plt.ylim(0,400)
plt.xlabel("Microsecond")
plt.ylabel("Ask Quantity 1")
plt.legend(loc = 1)
plt.subplot(715)
plt.grid()
plot(bid_quantity_1[time1:time2],label = 'Bid1',color = 'r')
plt.ylim(0,400)
plt.xlabel("Microsecond")
plt.ylabel("Bid Quantity 1")
plt.subplot(716)
plt.grid()
plot(ask_quantity_1[time1:time2]/bid_quantity_1[time1:time2],label = 'Ask/Bid',color = 'r')
#plt.ylim(0,400)
plt.xlabel("Microsecond")
plt.ylabel("Ask/Bid")
plt.subplot(717)
plt.grid()
plot((ask_quantity_1[time1:time2]-bid_quantity_1[time1:time2])/\
     (ask_quantity_1[time1:time2]+bid_quantity_1[time1:time2]),label = '(Ask-Bid)/(Ask+Bid)',color = 'r')
#plt.ylim(0,400)
plt.xlabel("Microsecond")
plt.ylabel("(Ask-Bid)/(Ask+Bid)")
```

**Detailed Explanation**:

Line 2: `time1 = 294`
  - Variable assignment or computation

Line 3: `time2 = 1021`
  - Variable assignment or computation

Line 4: `plt.figure(figsize = (20,24))`
  - Variable assignment or computation

Line 5: `plt.subplot(711)`

Line 6: `plt.grid()`

Line 7: `plot(ask_price_1[time1:time2],label = 'Ask1',color = 'b')`
  - Variable assignment or computation

Line 8: `plot(bid_price_1[time1:time2],label = 'Bid1',color = 'r')`
  - Variable assignment or computation

Line 9: `plt.ylim(7060,7140)`

Line 10: `plt.xlabel("Microsecond")`

Line 11: `plt.ylabel("A50 Price")`

Line 12: `plt.legend(loc = 1)`
  - Variable assignment or computation

Line 14: `plt.subplot(712)`

Line 15: `plt.grid()`

Line 16: `plot(traded_micsecond_1,label = 'Traded_Label',color = 'b')`
  - Variable assignment or computation

Line 17: `plt.ylim(-0.5,1.5)`

Line 18: `plt.xlabel("Second")`

Line 19: `plt.ylabel("A50 Price")`

Line 20: `plt.legend(loc = 1)`
  - Variable assignment or computation

... and 35 more lines

**Cell Outputs**:
- Output type: execute_result
- Output type: display_data

---

### Cell 12

**Type**: Code Cell

**Purpose**: 
This cell executes code logic.

**Source Code**:
```python
#Open 09:15 ~ 11:30
time1 = 1023
time2 = 29798
plt.figure(figsize = (20,16))
plt.subplot(711)
plt.grid()
plot(ask_price_1[time1:time2],label = 'Ask1',color = 'b')
plot(bid_price_1[time1:time2],label = 'Bid1',color = 'r')
plt.ylim(6980,7110)
plt.xlabel("Microsecond")
plt.ylabel("A50 Price")
plt.legend(loc = 1)

plt.subplot(712)
plt.grid()
plot(traded_micsecond_2,label = 'Traded_Label',color = 'b')
plt.ylim(-0.5,1.5)
plt.xlabel("Microsecond")
plt.ylabel("A50 Price")
plt.legend(loc = 1)

plt.subplot(713)
plt.grid()
plot(ask_quantity_1[time1:time2],label = 'Ask1',color = 'b')
plot(bid_quantity_1[time1:time2],label = 'Bid1',color = 'r')
plt.ylim(0,500)
plt.xlabel("Microsecond")
plt.ylabel("A50 Quantity 1")
plt.legend(loc = 1)

plt.subplot(714)
plt.grid()
plot(ask_quantity_1[time1:time2],label = 'Ask1',color = 'b')
plt.ylim(0,500)
plt.xlabel("Microsecond")
plt.ylabel("Ask Quantity 1")
plt.legend(loc = 1)

plt.subplot(715)
plt.grid()
plot(bid_quantity_1[time1:time2],label = 'Bid1',color = 'r')
plt.ylim(0,500)
plt.xlabel("Microsecond")
plt.ylabel("Bid Quantity 1")

plt.subplot(716)
plt.grid()
plot(ask_quantity_1[time1:time2]/bid_quantity_1[time1:time2],label = 'Ask/Bid',color = 'r')
#plt.ylim(0,400)
plt.xlabel("Microsecond")
plt.ylabel("Ask/Bid")

plt.subplot(717)
plt.grid()
plot((ask_quantity_1[time1:time2]-bid_quantity_1[time1:time2])/\
     (ask_quantity_1[time1:time2]+bid_quantity_1[time1:time2]),label = '(Ask-Bid)/(Ask+Bid)',color = 'r')
#plt.ylim(0,400)
plt.xlabel("Microsecond")
plt.ylabel("(Ask-Bid)/(Ask+Bid)")
```

**Detailed Explanation**:

Line 2: `time1 = 1023`
  - Variable assignment or computation

Line 3: `time2 = 29798`
  - Variable assignment or computation

Line 4: `plt.figure(figsize = (20,16))`
  - Variable assignment or computation

Line 5: `plt.subplot(711)`

Line 6: `plt.grid()`

Line 7: `plot(ask_price_1[time1:time2],label = 'Ask1',color = 'b')`
  - Variable assignment or computation

Line 8: `plot(bid_price_1[time1:time2],label = 'Bid1',color = 'r')`
  - Variable assignment or computation

Line 9: `plt.ylim(6980,7110)`

Line 10: `plt.xlabel("Microsecond")`

Line 11: `plt.ylabel("A50 Price")`

Line 12: `plt.legend(loc = 1)`
  - Variable assignment or computation

Line 14: `plt.subplot(712)`

Line 15: `plt.grid()`

Line 16: `plot(traded_micsecond_2,label = 'Traded_Label',color = 'b')`
  - Variable assignment or computation

Line 17: `plt.ylim(-0.5,1.5)`

Line 18: `plt.xlabel("Microsecond")`

Line 19: `plt.ylabel("A50 Price")`

Line 20: `plt.legend(loc = 1)`
  - Variable assignment or computation

... and 39 more lines

**Cell Outputs**:
- Output type: execute_result
- Output type: display_data

---

### Cell 13

**Type**: Code Cell

**Purpose**: 
This cell executes code logic.

**Source Code**:
```python
#Open 11:30 ~ 13:00 => china close
time1 = 29799
time2 = 31276
plt.figure(figsize = (20,16))

plt.subplot(711)
plt.grid()
plot(ask_price_1[time1:time2],label = 'Ask1',color = 'b')
plot(bid_price_1[time1:time2],label = 'Bid1',color = 'r')
plt.ylim(7005,7035)
plt.xlabel("Micsecond")
plt.ylabel("A50 Price")
plt.legend(loc = 1)

plt.subplot(712)
plt.grid()
plot(traded_micsecond_3,label = 'Traded_Label',color = 'b')
plt.ylim(-0.5,1.5)
plt.xlabel("Microsecond")
plt.ylabel("A50 Price")
plt.legend(loc = 1)

plt.subplot(713)
plt.grid()
plot(ask_quantity_1[time1:time2],label = 'Ask1',color = 'b')
plot(bid_quantity_1[time1:time2],label = 'Bid1',color = 'r')
plt.ylim(0,500)
plt.xlabel("Second")
plt.ylabel("A50 Quantity 1")
plt.legend(loc = 1)

plt.subplot(714)
plt.grid()
plot(ask_quantity_1[time1:time2],label = 'Ask1',color = 'b')
plt.ylim(0,500)
plt.xlabel("Second")
plt.ylabel("Ask Quantity 1")
plt.legend(loc = 1)

plt.subplot(715)
plt.grid()
plot(bid_quantity_1[time1:time2],label = 'Bid1',color = 'r')
plt.ylim(0,500)
plt.xlabel("Second")
plt.ylabel("Bid Quantity 1")

plt.subplot(716)
plt.grid()
plot(ask_quantity_1[time1:time2]/bid_quantity_1[time1:time2],label = 'Ask/Bid',color = 'r')
#plt.ylim(0,400)
plt.xlabel("Second")
plt.ylabel("Ask/Bid")
plt.subplot(717)
plt.grid()
plot((ask_quantity_1[time1:time2]-bid_quantity_1[time1:time2])/\
     (ask_quantity_1[time1:time2]+bid_quantity_1[time1:time2]),label = '(Ask-Bid)/(Ask+Bid)',color = 'r')
#plt.ylim(0,400)
plt.xlabel("Second")
plt.ylabel("(Ask-Bid)/(Ask+Bid)")
```

**Detailed Explanation**:

Line 2: `time1 = 29799`
  - Variable assignment or computation

Line 3: `time2 = 31276`
  - Variable assignment or computation

Line 4: `plt.figure(figsize = (20,16))`
  - Variable assignment or computation

Line 6: `plt.subplot(711)`

Line 7: `plt.grid()`

Line 8: `plot(ask_price_1[time1:time2],label = 'Ask1',color = 'b')`
  - Variable assignment or computation

Line 9: `plot(bid_price_1[time1:time2],label = 'Bid1',color = 'r')`
  - Variable assignment or computation

Line 10: `plt.ylim(7005,7035)`

Line 11: `plt.xlabel("Micsecond")`

Line 12: `plt.ylabel("A50 Price")`

Line 13: `plt.legend(loc = 1)`
  - Variable assignment or computation

Line 15: `plt.subplot(712)`

Line 16: `plt.grid()`

Line 17: `plot(traded_micsecond_3,label = 'Traded_Label',color = 'b')`
  - Variable assignment or computation

Line 18: `plt.ylim(-0.5,1.5)`

Line 19: `plt.xlabel("Microsecond")`

Line 20: `plt.ylabel("A50 Price")`

... and 39 more lines

**Cell Outputs**:
- Output type: execute_result
- Output type: display_data

---

### Cell 14

**Type**: Code Cell

**Purpose**: 
This cell executes code logic.

**Source Code**:
```python
#Open 13:00 ~ 16:00
time1 = 31279
time2 = 46412
plt.figure(figsize = (20,16))
plt.subplot(711)
plt.grid()
plot(ask_price_1[time1:time2],label = 'Ask1',color = 'b')
plot(bid_price_1[time1:time2],label = 'Bid1',color = 'r')
plt.ylim(7000,7050)
plt.xlabel("Second")
plt.ylabel("A50 Price")
plt.legend(loc = 1)

plt.subplot(712)
plt.grid()
plot(traded_micsecond_4,label = 'Traded_Label',color = 'b')
plt.ylim(-0.5,1.5)
plt.xlabel("Microsecond")
plt.ylabel("A50 Price")
plt.legend(loc = 1)

plt.subplot(713)
plt.grid()
plot(ask_quantity_1[time1:time2],label = 'Ask1',color = 'b')
plot(bid_quantity_1[time1:time2],label = 'Bid1',color = 'r')
plt.ylim(0,500)
plt.xlabel("Microsecond")
plt.ylabel("A50 Quantity 1")
plt.legend(loc = 1)

plt.subplot(714)
plt.grid()
plot(ask_quantity_1[time1:time2],label = 'Ask1',color = 'b')
plt.ylim(0,500)
plt.xlabel("Microsecond")
plt.ylabel("Ask Quantity 1")
plt.legend(loc = 1)

plt.subplot(715)
plt.grid()
plot(bid_quantity_1[time1:time2],label = 'Bid1',color = 'r')
plt.ylim(0,500)
plt.xlabel("Microsecond")
plt.ylabel("Bid Quantity 1")

plt.subplot(716)
plt.grid()
plot(ask_quantity_1[time1:time2]/bid_quantity_1[time1:time2],label = 'Ask/Bid',color = 'r')
#plt.ylim(0,400)
plt.xlabel("Microsecond")
plt.ylabel("Ask/Bid")

plt.subplot(717)
plt.grid()
plot((ask_quantity_1[time1:time2]-bid_quantity_1[time1:time2])/\
     (ask_quantity_1[time1:time2]+bid_quantity_1[time1:time2]),label = '(Ask-Bid)/(Ask+Bid)',color = 'r')
plt.ylim(-1.5,1.5)
plt.xlabel("Microsecond")
plt.ylabel("(Ask-Bid)/(Ask+Bid)")
```

**Detailed Explanation**:

Line 2: `time1 = 31279`
  - Variable assignment or computation

Line 3: `time2 = 46412`
  - Variable assignment or computation

Line 4: `plt.figure(figsize = (20,16))`
  - Variable assignment or computation

Line 5: `plt.subplot(711)`

Line 6: `plt.grid()`

Line 7: `plot(ask_price_1[time1:time2],label = 'Ask1',color = 'b')`
  - Variable assignment or computation

Line 8: `plot(bid_price_1[time1:time2],label = 'Bid1',color = 'r')`
  - Variable assignment or computation

Line 9: `plt.ylim(7000,7050)`

Line 10: `plt.xlabel("Second")`

Line 11: `plt.ylabel("A50 Price")`

Line 12: `plt.legend(loc = 1)`
  - Variable assignment or computation

Line 14: `plt.subplot(712)`

Line 15: `plt.grid()`

Line 16: `plot(traded_micsecond_4,label = 'Traded_Label',color = 'b')`
  - Variable assignment or computation

Line 17: `plt.ylim(-0.5,1.5)`

Line 18: `plt.xlabel("Microsecond")`

Line 19: `plt.ylabel("A50 Price")`

Line 20: `plt.legend(loc = 1)`
  - Variable assignment or computation

... and 39 more lines

**Cell Outputs**:
- Output type: execute_result
- Output type: display_data

---

### Cell 15

**Type**: Markdown Cell

**Content**:

#### Bid2 & Ask2

---

### Cell 16

**Type**: Code Cell

**Purpose**: 
This cell executes code logic.

**Source Code**:
```python
#Open 0 ~ 09:15
time1 = 294
time2 = 4504
plt.figure(figsize = (20,24))
plt.subplot(611)
plt.grid()
plot(ask_price_1[time1:time2],label = 'Ask2',color = 'b')
plot(bid_price_1[time1:time2],label = 'Bid2',color = 'r')
plt.ylim(7060,7140)
plt.xlabel("Second")
plt.ylabel("A50 Price")
plt.legend(loc = 1)
plt.subplot(612)
plt.grid()
plot(ask_quantity_2[time1:time2],label = 'Ask2',color = 'b')
plot(bid_quantity_2[time1:time2],label = 'Bid2',color = 'r')
plt.ylim(0,400)
plt.xlabel("Second")
plt.ylabel("A50 Quantity 2")
plt.legend(loc = 1)
plt.subplot(613)
plt.grid()
plot(ask_quantity_2[time1:time2],label = 'Ask2',color = 'b')
plt.ylim(0,400)
plt.xlabel("Second")
plt.ylabel("Ask Quantity 2")
plt.legend(loc = 1)
plt.subplot(614)
plt.grid()
plot(bid_quantity_2[time1:time2],label = 'Bid2',color = 'r')
plt.ylim(0,400)
plt.xlabel("Second")
plt.ylabel("Bid Quantity 2")
plt.subplot(615)
plt.grid()
plot(ask_quantity_2[time1:time2]/bid_quantity_2[time1:time2],label = 'Ask/Bid',color = 'r')
#plt.ylim(0,400)
plt.xlabel("Second")
plt.ylabel("Ask/Bid")
plt.subplot(616)
plt.grid()
plot((ask_quantity_2[time1:time2]-bid_quantity_2[time1:time2])/\
     (ask_quantity_2[time1:time2]+bid_quantity_2[time1:time2]),label = '(Ask-Bid)/(Ask+Bid)',color = 'r')
#plt.ylim(0,400)
plt.xlabel("Second")
plt.ylabel("(Ask-Bid)/(Ask+Bid)")
```

**Detailed Explanation**:

Line 2: `time1 = 294`
  - Variable assignment or computation

Line 3: `time2 = 4504`
  - Variable assignment or computation

Line 4: `plt.figure(figsize = (20,24))`
  - Variable assignment or computation

Line 5: `plt.subplot(611)`

Line 6: `plt.grid()`

Line 7: `plot(ask_price_1[time1:time2],label = 'Ask2',color = 'b')`
  - Variable assignment or computation

Line 8: `plot(bid_price_1[time1:time2],label = 'Bid2',color = 'r')`
  - Variable assignment or computation

Line 9: `plt.ylim(7060,7140)`

Line 10: `plt.xlabel("Second")`

Line 11: `plt.ylabel("A50 Price")`

Line 12: `plt.legend(loc = 1)`
  - Variable assignment or computation

Line 13: `plt.subplot(612)`

Line 14: `plt.grid()`

Line 15: `plot(ask_quantity_2[time1:time2],label = 'Ask2',color = 'b')`
  - Variable assignment or computation

Line 16: `plot(bid_quantity_2[time1:time2],label = 'Bid2',color = 'r')`
  - Variable assignment or computation

Line 17: `plt.ylim(0,400)`

Line 18: `plt.xlabel("Second")`

Line 19: `plt.ylabel("A50 Quantity 2")`

Line 20: `plt.legend(loc = 1)`
  - Variable assignment or computation

... and 26 more lines

**Cell Outputs**:
- Output type: execute_result
- Output type: display_data

---

### Cell 17

**Type**: Code Cell

**Purpose**: 
This cell executes code logic.

**Source Code**:
```python
#Open 09:15 ~ 11:30
time1 = 1023
time2 = 30167
plt.figure(figsize = (20,16))
plt.subplot(611)
plt.grid()
plot(ask_price_1[time1:time2],label = 'Ask1',color = 'b')
plot(bid_price_1[time1:time2],label = 'Bid1',color = 'r')
plt.ylim(6980,7110)
plt.xlabel("Second")
plt.ylabel("A50 Price")
plt.legend(loc = 1)
plt.subplot(612)
plt.grid()
plot(ask_quantity_2[time1:time2],label = 'Ask2',color = 'b')
plot(bid_quantity_2[time1:time2],label = 'Bid2',color = 'r')
plt.ylim(0,500)
plt.xlabel("Second")
plt.ylabel("A50 Quantity 2")
plt.legend(loc = 1)
plt.subplot(613)
plt.grid()
plot(ask_quantity_2[time1:time2],label = 'Ask2',color = 'b')
plt.ylim(0,500)
plt.xlabel("Second")
plt.ylabel("Ask Quantity 2")
plt.legend(loc = 1)
plt.subplot(614)
plt.grid()
plot(bid_quantity_2[time1:time2],label = 'Bid2',color = 'r')
plt.ylim(0,500)
plt.xlabel("Second")
plt.ylabel("Bid Quantity 2")

plt.subplot(615)
plt.grid()
plot(ask_quantity_2[time1:time2]/bid_quantity_2[time1:time2],label = 'Ask/Bid',color = 'r')
#plt.ylim(0,400)
plt.xlabel("Second")
plt.ylabel("Ask/Bid")
plt.subplot(616)
plt.grid()
plot((ask_quantity_2[time1:time2]-bid_quantity_2[time1:time2])/\
     (ask_quantity_2[time1:time2]+bid_quantity_2[time1:time2]),label = '(Ask-Bid)/(Ask+Bid)',color = 'r')
#plt.ylim(0,400)
plt.xlabel("Second")
plt.ylabel("(Ask-Bid)/(Ask+Bid)")
```

**Detailed Explanation**:

Line 2: `time1 = 1023`
  - Variable assignment or computation

Line 3: `time2 = 30167`
  - Variable assignment or computation

Line 4: `plt.figure(figsize = (20,16))`
  - Variable assignment or computation

Line 5: `plt.subplot(611)`

Line 6: `plt.grid()`

Line 7: `plot(ask_price_1[time1:time2],label = 'Ask1',color = 'b')`
  - Variable assignment or computation

Line 8: `plot(bid_price_1[time1:time2],label = 'Bid1',color = 'r')`
  - Variable assignment or computation

Line 9: `plt.ylim(6980,7110)`

Line 10: `plt.xlabel("Second")`

Line 11: `plt.ylabel("A50 Price")`

Line 12: `plt.legend(loc = 1)`
  - Variable assignment or computation

Line 13: `plt.subplot(612)`

Line 14: `plt.grid()`

Line 15: `plot(ask_quantity_2[time1:time2],label = 'Ask2',color = 'b')`
  - Variable assignment or computation

Line 16: `plot(bid_quantity_2[time1:time2],label = 'Bid2',color = 'r')`
  - Variable assignment or computation

Line 17: `plt.ylim(0,500)`

Line 18: `plt.xlabel("Second")`

Line 19: `plt.ylabel("A50 Quantity 2")`

Line 20: `plt.legend(loc = 1)`
  - Variable assignment or computation

... and 27 more lines

**Cell Outputs**:
- Output type: execute_result
- Output type: display_data

---

### Cell 18

**Type**: Code Cell

**Purpose**: 
This cell executes code logic.

**Source Code**:
```python
#Open 11:30 ~ 13:00 => china close
time1 = 29799
time2 = 33020
plt.figure(figsize = (20,16))
plt.subplot(611)
plt.grid()
plot(ask_price_1[time1:time2],label = 'Ask1',color = 'b')
plot(bid_price_1[time1:time2],label = 'Bid1',color = 'r')
plt.ylim(7005,7035)
plt.xlabel("Second")
plt.ylabel("A50 Price")
plt.legend(loc = 1)
plt.subplot(612)
plt.grid()
plot(ask_quantity_2[time1:time2],label = 'Ask2',color = 'b')
plot(bid_quantity_2[time1:time2],label = 'Bid2',color = 'r')
plt.ylim(0,500)
plt.xlabel("Second")
plt.ylabel("A50 Quantity 2")
plt.legend(loc = 1)
plt.subplot(613)
plt.grid()
plot(ask_quantity_2[time1:time2],label = 'Ask2',color = 'b')
plt.ylim(0,500)
plt.xlabel("Second")
plt.ylabel("Ask Quantity 2")
plt.legend(loc = 1)
plt.subplot(614)
plt.grid()
plot(bid_quantity_2[time1:time2],label = 'Bid2',color = 'r')
plt.ylim(0,500)
plt.xlabel("Second")
plt.ylabel("Bid Quantity 2")

plt.subplot(615)
plt.grid()
plot(ask_quantity_2[time1:time2]/bid_quantity_2[time1:time2],label = 'Ask/Bid',color = 'r')
#plt.ylim(0,400)
plt.xlabel("Second")
plt.ylabel("Ask/Bid")
plt.subplot(616)
plt.grid()
plot((ask_quantity_2[time1:time2]-bid_quantity_2[time1:time2])/\
     (ask_quantity_2[time1:time2]+bid_quantity_2[time1:time2]),label = '(Ask-Bid)/(Ask+Bid)',color = 'r')
#plt.ylim(0,400)
plt.xlabel("Second")
plt.ylabel("(Ask-Bid)/(Ask+Bid)")
```

**Detailed Explanation**:

Line 2: `time1 = 29799`
  - Variable assignment or computation

Line 3: `time2 = 33020`
  - Variable assignment or computation

Line 4: `plt.figure(figsize = (20,16))`
  - Variable assignment or computation

Line 5: `plt.subplot(611)`

Line 6: `plt.grid()`

Line 7: `plot(ask_price_1[time1:time2],label = 'Ask1',color = 'b')`
  - Variable assignment or computation

Line 8: `plot(bid_price_1[time1:time2],label = 'Bid1',color = 'r')`
  - Variable assignment or computation

Line 9: `plt.ylim(7005,7035)`

Line 10: `plt.xlabel("Second")`

Line 11: `plt.ylabel("A50 Price")`

Line 12: `plt.legend(loc = 1)`
  - Variable assignment or computation

Line 13: `plt.subplot(612)`

Line 14: `plt.grid()`

Line 15: `plot(ask_quantity_2[time1:time2],label = 'Ask2',color = 'b')`
  - Variable assignment or computation

Line 16: `plot(bid_quantity_2[time1:time2],label = 'Bid2',color = 'r')`
  - Variable assignment or computation

Line 17: `plt.ylim(0,500)`

Line 18: `plt.xlabel("Second")`

Line 19: `plt.ylabel("A50 Quantity 2")`

Line 20: `plt.legend(loc = 1)`
  - Variable assignment or computation

... and 27 more lines

**Cell Outputs**:
- Output type: execute_result
- Output type: display_data

---

### Cell 19

**Type**: Code Cell

**Purpose**: 
This cell executes code logic.

**Source Code**:
```python
#Open 13:00 ~ 16:00
time1 = 31279
time2 = 46681
plt.figure(figsize = (20,16))
plt.subplot(611)
plt.grid()
plot(ask_price_1[time1:time2],label = 'Ask1',color = 'b')
plot(bid_price_1[time1:time2],label = 'Bid1',color = 'r')
plt.ylim(7000,7050)
plt.xlabel("Second")
plt.ylabel("A50 Price")
plt.legend(loc = 1)
plt.subplot(612)
plt.grid()
plot(ask_quantity_2[time1:time2],label = 'Ask2',color = 'b')
plot(bid_quantity_2[time1:time2],label = 'Bid2',color = 'r')
plt.ylim(0,500)
plt.xlabel("Second")
plt.ylabel("A50 Quantity 2")
plt.legend(loc = 1)
plt.subplot(613)
plt.grid()
plot(ask_quantity_2[time1:time2],label = 'Ask2',color = 'b')
plt.ylim(0,500)
plt.xlabel("Second")
plt.ylabel("Ask Quantity 2")
plt.legend(loc = 1)
plt.subplot(614)
plt.grid()
plot(bid_quantity_2[time1:time2],label = 'Bid2',color = 'r')
plt.ylim(0,500)
plt.xlabel("Second")
plt.ylabel("Bid Quantity 2")

plt.subplot(615)
plt.grid()
plot(ask_quantity_2[time1:time2]/bid_quantity_2[time1:time2],label = 'Ask/Bid',color = 'r')
#plt.ylim(0,400)
plt.xlabel("Second")
plt.ylabel("Ask/Bid")
plt.subplot(616)
plt.grid()
plot((ask_quantity_2[time1:time2]-bid_quantity_2[time1:time2])/\
     (ask_quantity_2[time1:time2]+bid_quantity_2[time1:time2]),label = '(Ask-Bid)/(Ask+Bid)',color = 'r')
#plt.ylim(0,400)
plt.xlabel("Second")
plt.ylabel("(Ask-Bid)/(Ask+Bid)")
```

**Detailed Explanation**:

Line 2: `time1 = 31279`
  - Variable assignment or computation

Line 3: `time2 = 46681`
  - Variable assignment or computation

Line 4: `plt.figure(figsize = (20,16))`
  - Variable assignment or computation

Line 5: `plt.subplot(611)`

Line 6: `plt.grid()`

Line 7: `plot(ask_price_1[time1:time2],label = 'Ask1',color = 'b')`
  - Variable assignment or computation

Line 8: `plot(bid_price_1[time1:time2],label = 'Bid1',color = 'r')`
  - Variable assignment or computation

Line 9: `plt.ylim(7000,7050)`

Line 10: `plt.xlabel("Second")`

Line 11: `plt.ylabel("A50 Price")`

Line 12: `plt.legend(loc = 1)`
  - Variable assignment or computation

Line 13: `plt.subplot(612)`

Line 14: `plt.grid()`

Line 15: `plot(ask_quantity_2[time1:time2],label = 'Ask2',color = 'b')`
  - Variable assignment or computation

Line 16: `plot(bid_quantity_2[time1:time2],label = 'Bid2',color = 'r')`
  - Variable assignment or computation

Line 17: `plt.ylim(0,500)`

Line 18: `plt.xlabel("Second")`

Line 19: `plt.ylabel("A50 Quantity 2")`

Line 20: `plt.legend(loc = 1)`
  - Variable assignment or computation

... and 27 more lines

**Cell Outputs**:
- Output type: execute_result
- Output type: display_data

---

### Cell 20

**Type**: Code Cell

**Purpose**: 
This cell executes code logic.

**Source Code**:
```python
#Open 0 ~ 09:15
time1 = 294
time2 = 4504
plt.figure(figsize = (20,24))
plt.subplot(611)
plt.grid()
plot(ask_price_1[time1:time2],label = 'Ask2',color = 'b')
plot(bid_price_1[time1:time2],label = 'Bid2',color = 'r')
plt.ylim(7060,7140)
plt.xlabel("Second")
plt.ylabel("A50 Price")
plt.legend(loc = 1)
plt.subplot(612)
plt.grid()
plot(ask_quantity_3[time1:time2],label = 'Ask3',color = 'b')
plot(bid_quantity_3[time1:time2],label = 'Bid3',color = 'r')
plt.ylim(0,400)
plt.xlabel("Second")
plt.ylabel("A50 Quantity 3")
plt.legend(loc = 1)
plt.subplot(613)
plt.grid()
plot(ask_quantity_3[time1:time2],label = 'Ask3',color = 'b')
plt.ylim(0,400)
plt.xlabel("Second")
plt.ylabel("Ask Quantity 2")
plt.legend(loc = 1)
plt.subplot(614)
plt.grid()
plot(bid_quantity_3[time1:time2],label = 'Bid3',color = 'r')
plt.ylim(0,400)
plt.xlabel("Second")
plt.ylabel("Bid Quantity 3")
plt.subplot(615)
plt.grid()
plot(ask_quantity_3[time1:time2]/bid_quantity_3[time1:time2],label = 'Ask/Bid',color = 'r')
#plt.ylim(0,400)
plt.xlabel("Second")
plt.ylabel("Ask/Bid")
plt.subplot(616)
plt.grid()
plot((ask_quantity_3[time1:time2]-bid_quantity_3[time1:time2])/\
     (ask_quantity_3[time1:time2]+bid_quantity_3[time1:time2]),label = '(Ask-Bid)/(Ask+Bid)',color = 'r')
#plt.ylim(0,400)
plt.xlabel("Second")
plt.ylabel("(Ask-Bid)/(Ask+Bid)")
```

**Detailed Explanation**:

Line 2: `time1 = 294`
  - Variable assignment or computation

Line 3: `time2 = 4504`
  - Variable assignment or computation

Line 4: `plt.figure(figsize = (20,24))`
  - Variable assignment or computation

Line 5: `plt.subplot(611)`

Line 6: `plt.grid()`

Line 7: `plot(ask_price_1[time1:time2],label = 'Ask2',color = 'b')`
  - Variable assignment or computation

Line 8: `plot(bid_price_1[time1:time2],label = 'Bid2',color = 'r')`
  - Variable assignment or computation

Line 9: `plt.ylim(7060,7140)`

Line 10: `plt.xlabel("Second")`

Line 11: `plt.ylabel("A50 Price")`

Line 12: `plt.legend(loc = 1)`
  - Variable assignment or computation

Line 13: `plt.subplot(612)`

Line 14: `plt.grid()`

Line 15: `plot(ask_quantity_3[time1:time2],label = 'Ask3',color = 'b')`
  - Variable assignment or computation

Line 16: `plot(bid_quantity_3[time1:time2],label = 'Bid3',color = 'r')`
  - Variable assignment or computation

Line 17: `plt.ylim(0,400)`

Line 18: `plt.xlabel("Second")`

Line 19: `plt.ylabel("A50 Quantity 3")`

Line 20: `plt.legend(loc = 1)`
  - Variable assignment or computation

... and 26 more lines

**Cell Outputs**:
- Output type: execute_result
- Output type: display_data

---

### Cell 21

**Type**: Code Cell

**Purpose**: 
This cell executes code logic.

**Source Code**:
```python
#Open 09:15 ~ 11:30
time1 = 1023
time2 = 30167
plt.figure(figsize = (20,16))
plt.subplot(611)
plt.grid()
plot(ask_price_1[time1:time2],label = 'Ask1',color = 'b')
plot(bid_price_1[time1:time2],label = 'Bid1',color = 'r')
plt.ylim(6980,7110)
plt.xlabel("Second")
plt.ylabel("A50 Price")
plt.legend(loc = 1)
plt.subplot(612)
plt.grid()
plot(ask_quantity_3[time1:time2],label = 'Ask3',color = 'b')
plot(bid_quantity_3[time1:time2],label = 'Bid3',color = 'r')
plt.ylim(0,500)
plt.xlabel("Second")
plt.ylabel("A50 Quantity 3")
plt.legend(loc = 1)
plt.subplot(613)
plt.grid()
plot(ask_quantity_3[time1:time2],label = 'Ask3',color = 'b')
plt.ylim(0,500)
plt.xlabel("Second")
plt.ylabel("Ask Quantity 3")
plt.legend(loc = 1)
plt.subplot(614)
plt.grid()
plot(bid_quantity_3[time1:time2],label = 'Bid3',color = 'r')
plt.ylim(0,500)
plt.xlabel("Second")
plt.ylabel("Bid Quantity 3")

plt.subplot(615)
plt.grid()
plot(ask_quantity_3[time1:time2]/bid_quantity_3[time1:time2],label = 'Ask/Bid',color = 'r')
#plt.ylim(0,400)
plt.xlabel("Second")
plt.ylabel("Ask/Bid")
plt.subplot(616)
plt.grid()
plot((ask_quantity_3[time1:time2]-bid_quantity_3[time1:time2])/\
     (ask_quantity_3[time1:time2]+bid_quantity_3[time1:time2]),label = '(Ask-Bid)/(Ask+Bid)',color = 'r')
#plt.ylim(0,400)
plt.xlabel("Second")
plt.ylabel("(Ask-Bid)/(Ask+Bid)")
```

**Detailed Explanation**:

Line 2: `time1 = 1023`
  - Variable assignment or computation

Line 3: `time2 = 30167`
  - Variable assignment or computation

Line 4: `plt.figure(figsize = (20,16))`
  - Variable assignment or computation

Line 5: `plt.subplot(611)`

Line 6: `plt.grid()`

Line 7: `plot(ask_price_1[time1:time2],label = 'Ask1',color = 'b')`
  - Variable assignment or computation

Line 8: `plot(bid_price_1[time1:time2],label = 'Bid1',color = 'r')`
  - Variable assignment or computation

Line 9: `plt.ylim(6980,7110)`

Line 10: `plt.xlabel("Second")`

Line 11: `plt.ylabel("A50 Price")`

Line 12: `plt.legend(loc = 1)`
  - Variable assignment or computation

Line 13: `plt.subplot(612)`

Line 14: `plt.grid()`

Line 15: `plot(ask_quantity_3[time1:time2],label = 'Ask3',color = 'b')`
  - Variable assignment or computation

Line 16: `plot(bid_quantity_3[time1:time2],label = 'Bid3',color = 'r')`
  - Variable assignment or computation

Line 17: `plt.ylim(0,500)`

Line 18: `plt.xlabel("Second")`

Line 19: `plt.ylabel("A50 Quantity 3")`

Line 20: `plt.legend(loc = 1)`
  - Variable assignment or computation

... and 27 more lines

**Cell Outputs**:
- Output type: execute_result
- Output type: display_data

---

### Cell 22

**Type**: Code Cell

**Purpose**: 
This cell executes code logic.

**Source Code**:
```python
#Open 11:30 ~ 13:00 => china close
time1 = 29799
time2 = 33020
plt.figure(figsize = (20,16))
plt.subplot(611)
plt.grid()
plot(ask_price_1[time1:time2],label = 'Ask1',color = 'b')
plot(bid_price_1[time1:time2],label = 'Bid1',color = 'r')
plt.ylim(7005,7035)
plt.xlabel("Second")
plt.ylabel("A50 Price")
plt.legend(loc = 1)
plt.subplot(612)
plt.grid()
plot(ask_quantity_3[time1:time2],label = 'Ask3',color = 'b')
plot(bid_quantity_3[time1:time2],label = 'Bid3',color = 'r')
plt.ylim(0,500)
plt.xlabel("Second")
plt.ylabel("A50 Quantity 3")
plt.legend(loc = 1)
plt.subplot(613)
plt.grid()
plot(ask_quantity_3[time1:time2],label = 'Ask3',color = 'b')
plt.ylim(0,500)
plt.xlabel("Second")
plt.ylabel("Ask Quantity 3")
plt.legend(loc = 1)
plt.subplot(614)
plt.grid()
plot(bid_quantity_3[time1:time2],label = 'Bid3',color = 'r')
plt.ylim(0,500)
plt.xlabel("Second")
plt.ylabel("Bid Quantity 3")

plt.subplot(615)
plt.grid()
plot(ask_quantity_3[time1:time2]/bid_quantity_3[time1:time2],label = 'Ask/Bid',color = 'r')
#plt.ylim(0,400)
plt.xlabel("Second")
plt.ylabel("Ask/Bid")
plt.subplot(616)
plt.grid()
plot((ask_quantity_3[time1:time2]-bid_quantity_3[time1:time2])/\
     (ask_quantity_3[time1:time2]+bid_quantity_3[time1:time2]),label = '(Ask-Bid)/(Ask+Bid)',color = 'r')
#plt.ylim(0,400)
plt.xlabel("Second")
plt.ylabel("(Ask-Bid)/(Ask+Bid)")
```

**Detailed Explanation**:

Line 2: `time1 = 29799`
  - Variable assignment or computation

Line 3: `time2 = 33020`
  - Variable assignment or computation

Line 4: `plt.figure(figsize = (20,16))`
  - Variable assignment or computation

Line 5: `plt.subplot(611)`

Line 6: `plt.grid()`

Line 7: `plot(ask_price_1[time1:time2],label = 'Ask1',color = 'b')`
  - Variable assignment or computation

Line 8: `plot(bid_price_1[time1:time2],label = 'Bid1',color = 'r')`
  - Variable assignment or computation

Line 9: `plt.ylim(7005,7035)`

Line 10: `plt.xlabel("Second")`

Line 11: `plt.ylabel("A50 Price")`

Line 12: `plt.legend(loc = 1)`
  - Variable assignment or computation

Line 13: `plt.subplot(612)`

Line 14: `plt.grid()`

Line 15: `plot(ask_quantity_3[time1:time2],label = 'Ask3',color = 'b')`
  - Variable assignment or computation

Line 16: `plot(bid_quantity_3[time1:time2],label = 'Bid3',color = 'r')`
  - Variable assignment or computation

Line 17: `plt.ylim(0,500)`

Line 18: `plt.xlabel("Second")`

Line 19: `plt.ylabel("A50 Quantity 3")`

Line 20: `plt.legend(loc = 1)`
  - Variable assignment or computation

... and 27 more lines

**Cell Outputs**:
- Output type: execute_result
- Output type: display_data

---

### Cell 23

**Type**: Code Cell

**Purpose**: 
This cell executes code logic.

**Source Code**:
```python
#Open 13:00 ~ 16:00
time1 = 31279
time2 = 46681
plt.figure(figsize = (20,16))
plt.subplot(611)
plt.grid()
plot(ask_price_1[time1:time2],label = 'Ask1',color = 'b')
plot(bid_price_1[time1:time2],label = 'Bid1',color = 'r')
plt.ylim(7000,7050)
plt.xlabel("Second")
plt.ylabel("A50 Price")
plt.legend(loc = 1)
plt.subplot(612)
plt.grid()
plot(ask_quantity_3[time1:time2],label = 'Ask3',color = 'b')
plot(bid_quantity_3[time1:time2],label = 'Bid3',color = 'r')
plt.ylim(0,500)
plt.xlabel("Second")
plt.ylabel("A50 Quantity 3")
plt.legend(loc = 1)
plt.subplot(613)
plt.grid()
plot(ask_quantity_3[time1:time2],label = 'Ask3',color = 'b')
plt.ylim(0,500)
plt.xlabel("Second")
plt.ylabel("Ask Quantity 3")
plt.legend(loc = 1)
plt.subplot(614)
plt.grid()
plot(bid_quantity_3[time1:time2],label = 'Bid3',color = 'r')
plt.ylim(0,500)
plt.xlabel("Second")
plt.ylabel("Bid Quantity 3")

plt.subplot(615)
plt.grid()
plot(ask_quantity_3[time1:time2]/bid_quantity_3[time1:time2],label = 'Ask/Bid',color = 'r')
#plt.ylim(0,400)
plt.xlabel("Second")
plt.ylabel("Ask/Bid")
plt.subplot(616)
plt.grid()
plot((ask_quantity_3[time1:time2]-bid_quantity_3[time1:time2])/\
     (ask_quantity_3[time1:time2]+bid_quantity_3[time1:time2]),label = '(Ask-Bid)/(Ask+Bid)',color = 'r')
#plt.ylim(0,400)
plt.xlabel("Second")
plt.ylabel("(Ask-Bid)/(Ask+Bid)")
```

**Detailed Explanation**:

Line 2: `time1 = 31279`
  - Variable assignment or computation

Line 3: `time2 = 46681`
  - Variable assignment or computation

Line 4: `plt.figure(figsize = (20,16))`
  - Variable assignment or computation

Line 5: `plt.subplot(611)`

Line 6: `plt.grid()`

Line 7: `plot(ask_price_1[time1:time2],label = 'Ask1',color = 'b')`
  - Variable assignment or computation

Line 8: `plot(bid_price_1[time1:time2],label = 'Bid1',color = 'r')`
  - Variable assignment or computation

Line 9: `plt.ylim(7000,7050)`

Line 10: `plt.xlabel("Second")`

Line 11: `plt.ylabel("A50 Price")`

Line 12: `plt.legend(loc = 1)`
  - Variable assignment or computation

Line 13: `plt.subplot(612)`

Line 14: `plt.grid()`

Line 15: `plot(ask_quantity_3[time1:time2],label = 'Ask3',color = 'b')`
  - Variable assignment or computation

Line 16: `plot(bid_quantity_3[time1:time2],label = 'Bid3',color = 'r')`
  - Variable assignment or computation

Line 17: `plt.ylim(0,500)`

Line 18: `plt.xlabel("Second")`

Line 19: `plt.ylabel("A50 Quantity 3")`

Line 20: `plt.legend(loc = 1)`
  - Variable assignment or computation

... and 27 more lines

**Cell Outputs**:
- Output type: execute_result
- Output type: display_data

---

### Cell 24

**Type**: Code Cell

**Purpose**: 
This cell executes code logic.

**Source Code**:
```python

```

**Detailed Explanation**:

---

### Cell 25

**Type**: Code Cell

**Purpose**: 
This cell executes code logic.

**Source Code**:
```python

```

**Detailed Explanation**:

---

### Cell 26

**Type**: Code Cell

**Purpose**: 
This cell executes code logic.

**Source Code**:
```python

```

**Detailed Explanation**:

---

### Cell 27

**Type**: Code Cell

**Purpose**: 
This cell executes code logic.

**Source Code**:
```python
Weight_Ask = (50.0 * ask_quantity_1 + 30.0 * ask_quantity_2 + 20.0 * ask_quantity_3)
Weight_Bid = (50.0 * bid_quantity_1 + 30.0 * bid_quantity_2 + 20.0 * bid_quantity_3)
```

**Detailed Explanation**:

Line 1: `Weight_Ask = (50.0 * ask_quantity_1 + 30.0 * ask_quantity_2 ...`
  - Variable assignment or computation

Line 2: `Weight_Bid = (50.0 * bid_quantity_1 + 30.0 * bid_quantity_2 ...`
  - Variable assignment or computation

---

### Cell 28

**Type**: Code Cell

**Purpose**: 
This cell executes code logic.

**Source Code**:
```python
W_AB = Weight_Ask/Weight_Bid
```

**Detailed Explanation**:

Line 1: `W_AB = Weight_Ask/Weight_Bid`
  - Variable assignment or computation

---

### Cell 29

**Type**: Code Cell

**Purpose**: 
This cell executes code logic.

**Source Code**:
```python
W_A_B = (Weight_Ask - Weight_Bid)/(Weight_Ask + Weight_Bid)
```

**Detailed Explanation**:

Line 1: `W_A_B = (Weight_Ask - Weight_Bid)/(Weight_Ask + Weight_Bid)`
  - Variable assignment or computation

---

### Cell 30

**Type**: Markdown Cell

**Content**:

#### Weighting Depth 

---

### Cell 31

**Type**: Code Cell

**Purpose**: 
This cell executes code logic.

**Source Code**:
```python
#Open 0 ~ 09:15
time1 = 294
time2 = 1021
plt.figure(figsize = (20,16))
plt.subplot(411)
plt.grid()
plot(ask_price_1[time1:time2],label = 'Ask1',color = 'b')
plot(bid_price_1[time1:time2],label = 'Bid1',color = 'r')
plt.ylim(7060,7140)
plt.xlabel("Microsecond")
plt.ylabel("A50 Price")
plt.legend(loc = 1)

plt.subplot(412)
plt.grid()
plot(traded_micsecond_1,label = 'Traded_Label',color = 'b')
plt.ylim(-0.5,1.5)
plt.xlabel("Second")
plt.ylabel("A50 Price")
plt.legend(loc = 1)

plt.subplot(413)
plt.grid()
plot(W_AB[time1:time2],label = 'Ask/Bid',color = 'r')
#plt.ylim(0,400)
plt.xlabel("Microsecond")
plt.ylabel("Ask/Bid")
plt.subplot(414)
plt.grid()
plot(W_A_B[time1:time2],label = '(Ask-Bid)/(Ask+Bid)',color = 'r')
#plt.ylim(0,400)
plt.xlabel("Microsecond")
plt.ylabel("(Ask-Bid)/(Ask+Bid)")
```

**Detailed Explanation**:

Line 2: `time1 = 294`
  - Variable assignment or computation

Line 3: `time2 = 1021`
  - Variable assignment or computation

Line 4: `plt.figure(figsize = (20,16))`
  - Variable assignment or computation

Line 5: `plt.subplot(411)`

Line 6: `plt.grid()`

Line 7: `plot(ask_price_1[time1:time2],label = 'Ask1',color = 'b')`
  - Variable assignment or computation

Line 8: `plot(bid_price_1[time1:time2],label = 'Bid1',color = 'r')`
  - Variable assignment or computation

Line 9: `plt.ylim(7060,7140)`

Line 10: `plt.xlabel("Microsecond")`

Line 11: `plt.ylabel("A50 Price")`

Line 12: `plt.legend(loc = 1)`
  - Variable assignment or computation

Line 14: `plt.subplot(412)`

Line 15: `plt.grid()`

Line 16: `plot(traded_micsecond_1,label = 'Traded_Label',color = 'b')`
  - Variable assignment or computation

Line 17: `plt.ylim(-0.5,1.5)`

Line 18: `plt.xlabel("Second")`

Line 19: `plt.ylabel("A50 Price")`

Line 20: `plt.legend(loc = 1)`
  - Variable assignment or computation

... and 13 more lines

**Cell Outputs**:
- Output type: execute_result
- Output type: display_data

---

### Cell 32

**Type**: Code Cell

**Purpose**: 
This cell executes code logic.

**Source Code**:
```python
#Open 09:15 ~ 11:30
time1 = 1023
time2 = 29798
plt.figure(figsize = (20,16))
plt.subplot(411)
plt.grid()
plot(ask_price_1[time1:time2],label = 'Ask1',color = 'b')
plot(bid_price_1[time1:time2],label = 'Bid1',color = 'r')
plt.ylim(6980,7110)
plt.xlabel("Microsecond")
plt.ylabel("A50 Price")
plt.legend(loc = 1)

plt.subplot(412)
plt.grid()
plot(traded_micsecond_2,label = 'Traded_Label',color = 'b')
plt.ylim(-0.5,1.5)
plt.xlabel("Microsecond")
plt.ylabel("A50 Price")
plt.legend(loc = 1)

plt.subplot(413)
plt.grid()
plot(W_AB[time1:time2],label = 'Ask/Bid',color = 'r')
#plt.ylim(0,400)
plt.xlabel("Microsecond")
plt.ylabel("Ask/Bid")

plt.subplot(414)
plt.grid()
plot(W_A_B[time1:time2],label = '(Ask-Bid)/(Ask+Bid)',color = 'r')
#plt.ylim(0,400)
plt.xlabel("Microsecond")
plt.ylabel("(Ask-Bid)/(Ask+Bid)")
```

**Detailed Explanation**:

Line 2: `time1 = 1023`
  - Variable assignment or computation

Line 3: `time2 = 29798`
  - Variable assignment or computation

Line 4: `plt.figure(figsize = (20,16))`
  - Variable assignment or computation

Line 5: `plt.subplot(411)`

Line 6: `plt.grid()`

Line 7: `plot(ask_price_1[time1:time2],label = 'Ask1',color = 'b')`
  - Variable assignment or computation

Line 8: `plot(bid_price_1[time1:time2],label = 'Bid1',color = 'r')`
  - Variable assignment or computation

Line 9: `plt.ylim(6980,7110)`

Line 10: `plt.xlabel("Microsecond")`

Line 11: `plt.ylabel("A50 Price")`

Line 12: `plt.legend(loc = 1)`
  - Variable assignment or computation

Line 14: `plt.subplot(412)`

Line 15: `plt.grid()`

Line 16: `plot(traded_micsecond_2,label = 'Traded_Label',color = 'b')`
  - Variable assignment or computation

Line 17: `plt.ylim(-0.5,1.5)`

Line 18: `plt.xlabel("Microsecond")`

Line 19: `plt.ylabel("A50 Price")`

Line 20: `plt.legend(loc = 1)`
  - Variable assignment or computation

... and 14 more lines

**Cell Outputs**:
- Output type: execute_result
- Output type: display_data

---

### Cell 33

**Type**: Code Cell

**Purpose**: 
This cell executes code logic.

**Source Code**:
```python
#Open 11:30 ~ 13:00 => china close
time1 = 29799
time2 = 33020
plt.figure(figsize = (20,16))
plt.subplot(411)
plt.grid()
plot(ask_price_1[time1:time2],label = 'Ask1',color = 'b')
plot(bid_price_1[time1:time2],label = 'Bid1',color = 'r')
plt.ylim(7005,7035)
plt.xlabel("Micsecond")
plt.ylabel("A50 Price")
plt.legend(loc = 1)

plt.subplot(412)
plt.grid()
plot(traded_micsecond_3,label = 'Traded_Label',color = 'b')
plt.ylim(-0.5,1.5)
plt.xlabel("Microsecond")
plt.ylabel("A50 Price")
plt.legend(loc = 1)

plt.subplot(413)
plt.grid()
plot(W_AB[time1:time2],label = 'Ask/Bid',color = 'r')
plt.xlabel("Micsecond")
plt.ylabel("Ask/Bid")

plt.subplot(414)
plt.grid()
plot(W_A_B[time1:time2],label = '(Ask-Bid)/(Ask+Bid)',color = 'r')
plt.xlabel("Second")
plt.ylabel("(Ask-Bid)/(Ask+Bid)")
```

**Detailed Explanation**:

Line 2: `time1 = 29799`
  - Variable assignment or computation

Line 3: `time2 = 33020`
  - Variable assignment or computation

Line 4: `plt.figure(figsize = (20,16))`
  - Variable assignment or computation

Line 5: `plt.subplot(411)`

Line 6: `plt.grid()`

Line 7: `plot(ask_price_1[time1:time2],label = 'Ask1',color = 'b')`
  - Variable assignment or computation

Line 8: `plot(bid_price_1[time1:time2],label = 'Bid1',color = 'r')`
  - Variable assignment or computation

Line 9: `plt.ylim(7005,7035)`

Line 10: `plt.xlabel("Micsecond")`

Line 11: `plt.ylabel("A50 Price")`

Line 12: `plt.legend(loc = 1)`
  - Variable assignment or computation

Line 14: `plt.subplot(412)`

Line 15: `plt.grid()`

Line 16: `plot(traded_micsecond_3,label = 'Traded_Label',color = 'b')`
  - Variable assignment or computation

Line 17: `plt.ylim(-0.5,1.5)`

Line 18: `plt.xlabel("Microsecond")`

Line 19: `plt.ylabel("A50 Price")`

Line 20: `plt.legend(loc = 1)`
  - Variable assignment or computation

... and 12 more lines

**Cell Outputs**:
- Output type: execute_result
- Output type: display_data

---

### Cell 34

**Type**: Code Cell

**Purpose**: 
This cell executes code logic.

**Source Code**:
```python
#Open 13:00 ~ 16:00
time1 = 31279
time2 = 46412
plt.figure(figsize = (20,16))
plt.subplot(411)
plt.grid()
plot(ask_price_1[time1:time2],label = 'Ask1',color = 'b')
plot(bid_price_1[time1:time2],label = 'Bid1',color = 'r')
plt.ylim(7000,7050)
plt.xlabel("Micsecond")
plt.ylabel("A50 Price")
plt.legend(loc = 1)

plt.subplot(412)
plt.grid()
plot(traded_micsecond_4,label = 'Traded_Label',color = 'b')
plt.ylim(-0.5,1.5)
plt.xlabel("Microsecond")
plt.ylabel("A50 Price")
plt.legend(loc = 1)

plt.subplot(413)
plt.grid()
plot(W_AB[time1:time2],label = 'Ask/Bid',color = 'r')
plt.xlabel("Microsecond")
plt.ylabel("Ask/Bid")

plt.subplot(414)
plt.grid()
plot(W_A_B[time1:time2],label = '(Ask-Bid)/(Ask+Bid)',color = 'r')
plt.ylim(-1.5,1.5)
plt.xlabel("Microsecond")
plt.ylabel("(Ask-Bid)/(Ask+Bid)")
```

**Detailed Explanation**:

Line 2: `time1 = 31279`
  - Variable assignment or computation

Line 3: `time2 = 46412`
  - Variable assignment or computation

Line 4: `plt.figure(figsize = (20,16))`
  - Variable assignment or computation

Line 5: `plt.subplot(411)`

Line 6: `plt.grid()`

Line 7: `plot(ask_price_1[time1:time2],label = 'Ask1',color = 'b')`
  - Variable assignment or computation

Line 8: `plot(bid_price_1[time1:time2],label = 'Bid1',color = 'r')`
  - Variable assignment or computation

Line 9: `plt.ylim(7000,7050)`

Line 10: `plt.xlabel("Micsecond")`

Line 11: `plt.ylabel("A50 Price")`

Line 12: `plt.legend(loc = 1)`
  - Variable assignment or computation

Line 14: `plt.subplot(412)`

Line 15: `plt.grid()`

Line 16: `plot(traded_micsecond_4,label = 'Traded_Label',color = 'b')`
  - Variable assignment or computation

Line 17: `plt.ylim(-0.5,1.5)`

Line 18: `plt.xlabel("Microsecond")`

Line 19: `plt.ylabel("A50 Price")`

Line 20: `plt.legend(loc = 1)`
  - Variable assignment or computation

... and 13 more lines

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

### `order_book(month,day)`

Function defined in this notebook.

### `time_transform(timestamp_time)`

Function defined in this notebook.

### `traded_label_one_second(time1,time2,time_second_basic,bid_price_1,ask_price_1)`

Function defined in this notebook.

### `traded_label_micsecond(time1,time2,time_second_basic,bid_price_1,ask_price_1)`

Function defined in this notebook.

