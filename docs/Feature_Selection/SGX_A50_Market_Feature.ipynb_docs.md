# Documentation: SGX_A50_Market_Feature.ipynb

## File Metadata
- **File Path**: `Feature_Selection/SGX_A50_Market_Feature.ipynb`
- **File Size**: 1,393,874 bytes
- **File Type**: .ipynb
- **Last Modified**: 2025-11-15T09:46:06.300622

## Overview

This file is part of the SGX Full OrderBook Tick Data Trading Strategy repository.

### Notebook Type: Jupyter Notebook

#### Purpose
SGX_A50_Market_Feature.ipynb is a Jupyter notebook containing executable Python code and markdown documentation.

#### Structure
- **Total Cells**: 122
- **Code Cells**: 105
- **Markdown Cells**: 17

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
    data1 = []
    datapath = '/home/bigdatas16/SGX-OrderBook-Tick-Data-Trading-Strategy-/stat_order_book/CNF14_0'+str(month)+'_'+str(day)+'_order_book_final.csv'
    data1 
```

**Cell 3 (Code)**:
```python
def day_time(month,day):
    data = []
    datapath = '/home/bigdatas16/SGX-OrderBook-Tick-Data-Trading-Strategy-/CN_Futures_2014.0'+str(month)+'.'+str(day)+'.csv'
    data = pd.read_csv(datapath)
   
```

**Cell 4 (Code)**:
```python
def time_transform(timestamp_time):
    time_second = []
    for i in range(0,len(timestamp_time),1):
        second = float(timestamp_time[i][11])*36000 + float(timestamp_time[i][12])*3600 \
        
```

**Cell 5 (Code)**:
```python
def bid123_ask123_Q(data_book_28_open):
    Bid1 = []
    Bid2 = []
    Bid3 = []
    Bid1_Quantity = []
    Bid2_Quantity = []
    Bid3_Quantity = []
    Ask1 = []
    Ask2 = []
    Ask3 = []
    Ask
```

**Cell 6 (Code)**:
```python
def rise_ask(Ask1,timestamp_time_second):
    rise_ratio = []
    index = np.where(np.array(timestamp_time_second) >= 600)[0][0]
    for i in range(0,index):
        rise_ratio_ = round((Ask1[i] - Ask
```

**Cell 7 (Code)**:
```python
def rise_bid(Bid1,timestamp_time_second):
    rise_ratio = []
    index = np.where(np.array(timestamp_time_second) >= 600)[0][0]
    for i in range(0,index):
        rise_ratio_ = round((Bid1[i] - Bid
```

**Cell 8 (Markdown)**: ## Example : 2014/1/16 ...

**Cell 9 (Markdown)**: ### 1/16...

**Cell 10 (Code)**:
```python
data_book = order_book(1,16)
data_book_open = data_book[1380:285495+1] # 9:00 ~ 16:00
data_book_open = data_book_open.reset_index(drop = True)
timestamp_time = day_time(1,16)
timestamp_time_second = t
```


... and 112 more cells.


#### Key Functions and Classes

**Functions**:
- `order_book()`
- `day_time()`
- `time_transform()`
- `bid123_ask123_Q()`
- `rise_ask()`
- `rise_bid()`


#### Usage

This notebook can be executed in Jupyter Lab or Jupyter Notebook:

```bash
jupyter notebook SGX_A50_Market_Feature.ipynb
```

#### Dependencies

Common dependencies used in this notebook (detected from imports):

- `matplotlib`
- `numpy`
- `pandas`
- `time`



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

**Functionality**: Returns computed result. Works with pandas DataFrames. 

**Source Code**:
```python
def order_book(month,day):
    data1 = []
    datapath = '/home/bigdatas16/SGX-OrderBook-Tick-Data-Trading-Strategy-/stat_order_book/CNF14_0'+str(month)+'_'+str(day)+'_order_book_final.csv'
    data1 = pd.read_csv(datapath,sep='\t',encoding = 'utf-8')
    data_book = data1[['0','1','2','3']]
    return data_book
```

**Detailed Explanation**:

Line 1: `def order_book(month,day):`

Line 2: `data1 = []`
  - Variable assignment or computation

Line 3: `datapath = '/home/bigdatas16/SGX-OrderBook-Tick-Data-Trading...`
  - Variable assignment or computation

Line 4: `data1 = pd.read_csv(datapath,sep='\t',encoding = 'utf-8')`
  - Variable assignment or computation

Line 5: `data_book = data1[['0','1','2','3']]`
  - Variable assignment or computation

Line 6: `return data_book`
  - Returns value from function

---

### Cell 3

**Type**: Code Cell

**Purpose**: 
This cell defines the function `day_time`.

**Function Signature**: `day_time(month,day)`

**Parameters**:
- `month`: Input parameter
- `day`: Input parameter

**Functionality**: Returns computed result. Works with pandas DataFrames. 

**Source Code**:
```python
def day_time(month,day):
    data = []
    datapath = '/home/bigdatas16/SGX-OrderBook-Tick-Data-Trading-Strategy-/CN_Futures_2014.0'+str(month)+'.'+str(day)+'.csv'
    data = pd.read_csv(datapath)
    data_CNF14 = data[data.Series == 'CNF14']
    data = data_CNF14
    market_open_time = data[data['TimeStamp'].str.contains('2014-0'+str(month)+'-'+str(day)+'D09:00')].index.tolist()[0] 
    market_close_time = data[data['TimeStamp'].str.contains('2014-0'+str(month)+'-'+str(day)+'D16:00')].index.tolist()[0] 
    data_open = data[market_open_time:market_close_time + 1]
    timestamp_ = data_open.TimeStamp.unique()
    return timestamp_
```

**Detailed Explanation**:

Line 1: `def day_time(month,day):`

Line 2: `data = []`
  - Variable assignment or computation

Line 3: `datapath = '/home/bigdatas16/SGX-OrderBook-Tick-Data-Trading...`
  - Variable assignment or computation

Line 4: `data = pd.read_csv(datapath)`
  - Variable assignment or computation

Line 5: `data_CNF14 = data[data.Series == 'CNF14']`
  - Variable assignment or computation

Line 6: `data = data_CNF14`
  - Variable assignment or computation

Line 7: `market_open_time = data[data['TimeStamp'].str.contains('2014...`
  - Variable assignment or computation

Line 8: `market_close_time = data[data['TimeStamp'].str.contains('201...`
  - Variable assignment or computation

Line 9: `data_open = data[market_open_time:market_close_time + 1]`
  - Variable assignment or computation

Line 10: `timestamp_ = data_open.TimeStamp.unique()`
  - Variable assignment or computation

Line 11: `return timestamp_`
  - Returns value from function

---

### Cell 4

**Type**: Code Cell

**Purpose**: 
This cell defines the function `time_transform`.

**Function Signature**: `time_transform(timestamp_time)`

**Parameters**:
- `timestamp_time`: Input parameter

**Functionality**: Returns computed result. Iterates over data. 

**Source Code**:
```python
def time_transform(timestamp_time):
    time_second = []
    for i in range(0,len(timestamp_time),1):
        second = float(timestamp_time[i][11])*36000 + float(timestamp_time[i][12])*3600 \
                +float(timestamp_time[i][14])*600 + float(timestamp_time[i][15])*60\
                +float(timestamp_time[i][17])*10 + float(timestamp_time[i][18])  
        time_second.append(second - 32400.0)
    return  time_second
```

**Detailed Explanation**:

Line 1: `def time_transform(timestamp_time):`

Line 2: `time_second = []`
  - Variable assignment or computation

Line 3: `for i in range(0,len(timestamp_time),1):`
  - Loop iteration begins

Line 4: `second = float(timestamp_time[i][11])*36000 + float(timestam...`
  - Variable assignment or computation

Line 5: `+float(timestamp_time[i][14])*600 + float(timestamp_time[i][...`

Line 6: `+float(timestamp_time[i][17])*10 + float(timestamp_time[i][1...`

Line 7: `time_second.append(second - 32400.0)`

Line 8: `return  time_second`
  - Returns value from function

---

### Cell 5

**Type**: Code Cell

**Purpose**: 
This cell defines the function `bid123_ask123_Q`.

**Function Signature**: `bid123_ask123_Q(data_book_28_open)`

**Parameters**:
- `data_book_28_open`: Input parameter

**Functionality**: Returns computed result. Iterates over data. 

**Source Code**:
```python
def bid123_ask123_Q(data_book_28_open):
    Bid1 = []
    Bid2 = []
    Bid3 = []
    Bid1_Quantity = []
    Bid2_Quantity = []
    Bid3_Quantity = []
    Ask1 = []
    Ask2 = []
    Ask3 = []
    Ask1_Quantity = []
    Ask2_Quantity = []
    Ask3_Quantity = []

    TimeStamp = []
    for i in range(1,len(data_book_28_open),4):
        #print data_book_28_open.iloc[i]['0']
        #print data_book_28_open.iloc[i]['2']
        Bid1.append(float(data_book_28_open.iloc[i]['0'])/100.0)
        Bid1_Quantity.append(float(data_book_28_open.iloc[i]['1']))

        Bid2.append(float(data_book_28_open.iloc[i + 1]['0'])/100.0)
        Bid2_Quantity.append(float(data_book_28_open.iloc[i + 1]['1']))  

        Bid3.append(float(data_book_28_open.iloc[i + 2]['0'])/100.0)
        Bid3_Quantity.append(float(data_book_28_open.iloc[i + 2]['1']))  

        Ask1.append(float(data_book_28_open.iloc[i]['2'])/100.0) 
        Ask1_Quantity.append(float(data_book_28_open.iloc[i]['3']))

        Ask2.append(float(data_book_28_open.iloc[i + 1]['2'])/100.0) 
        Ask2_Quantity.append(float(data_book_28_open.iloc[i + 1]['3']))    

        Ask3.append(float(data_book_28_open.iloc[i + 2]['2'])/100.0) 
        Ask3_Quantity.append(float(data_book_28_open.iloc[i + 2]['3']))    
        TimeStamp.append(data_book_28_open.iloc[i-1][1])
    return Bid1,Bid1_Quantity,Bid2,Bid2_Quantity,Bid3,Bid3_Quantity,Ask1,Ask1_Quantity,Ask2,Ask2_Quantity,Ask3,Ask3_Quantity  
```

**Detailed Explanation**:

Line 1: `def bid123_ask123_Q(data_book_28_open):`

Line 2: `Bid1 = []`
  - Variable assignment or computation

Line 3: `Bid2 = []`
  - Variable assignment or computation

Line 4: `Bid3 = []`
  - Variable assignment or computation

Line 5: `Bid1_Quantity = []`
  - Variable assignment or computation

Line 6: `Bid2_Quantity = []`
  - Variable assignment or computation

Line 7: `Bid3_Quantity = []`
  - Variable assignment or computation

Line 8: `Ask1 = []`
  - Variable assignment or computation

Line 9: `Ask2 = []`
  - Variable assignment or computation

Line 10: `Ask3 = []`
  - Variable assignment or computation

Line 11: `Ask1_Quantity = []`
  - Variable assignment or computation

Line 12: `Ask2_Quantity = []`
  - Variable assignment or computation

Line 13: `Ask3_Quantity = []`
  - Variable assignment or computation

Line 15: `TimeStamp = []`
  - Variable assignment or computation

Line 16: `for i in range(1,len(data_book_28_open),4):`
  - Loop iteration begins

Line 19: `Bid1.append(float(data_book_28_open.iloc[i]['0'])/100.0)`

Line 20: `Bid1_Quantity.append(float(data_book_28_open.iloc[i]['1']))`

... and 17 more lines

---

### Cell 6

**Type**: Code Cell

**Purpose**: 
This cell defines the function `rise_ask`.

**Function Signature**: `rise_ask(Ask1,timestamp_time_second)`

**Parameters**:
- `Ask1`: Input parameter
- `timestamp_time_second`: Input parameter

**Functionality**: Returns computed result. Iterates over data. Uses numerical operations. 

**Source Code**:
```python
def rise_ask(Ask1,timestamp_time_second):
    rise_ratio = []
    index = np.where(np.array(timestamp_time_second) >= 600)[0][0]
    for i in range(0,index):
        rise_ratio_ = round((Ask1[i] - Ask1[0])*(1.0)/Ask1[0]*100,5)
        rise_ratio.append(rise_ratio_)
    for i in range(index,len(Ask1),1):
        #print timestamp_time_second[:i]
        #print timestamp_time_second[i] - 600
        #print np.where(np.array(timestamp_time_second[:i]) >= timestamp_time_second[i] - 600)[0][0]
        index_start = np.where(np.array(timestamp_time_second[:i]) >= timestamp_time_second[i] - 600)[0][0]
        rise_ratio_ = round((Ask1[i] - Ask1[index_start])*(1.0)/Ask1[index_start]*100,5)
        rise_ratio.append(rise_ratio_)
    return rise_ratio
```

**Detailed Explanation**:

Line 1: `def rise_ask(Ask1,timestamp_time_second):`

Line 2: `rise_ratio = []`
  - Variable assignment or computation

Line 3: `index = np.where(np.array(timestamp_time_second) >= 600)[0][...`
  - Variable assignment or computation

Line 4: `for i in range(0,index):`
  - Loop iteration begins

Line 5: `rise_ratio_ = round((Ask1[i] - Ask1[0])*(1.0)/Ask1[0]*100,5)`
  - Variable assignment or computation

Line 6: `rise_ratio.append(rise_ratio_)`

Line 7: `for i in range(index,len(Ask1),1):`
  - Loop iteration begins

Line 11: `index_start = np.where(np.array(timestamp_time_second[:i]) >...`
  - Variable assignment or computation

Line 12: `rise_ratio_ = round((Ask1[i] - Ask1[index_start])*(1.0)/Ask1...`
  - Variable assignment or computation

Line 13: `rise_ratio.append(rise_ratio_)`

Line 14: `return rise_ratio`
  - Returns value from function

---

### Cell 7

**Type**: Code Cell

**Purpose**: 
This cell defines the function `rise_bid`.

**Function Signature**: `rise_bid(Bid1,timestamp_time_second)`

**Parameters**:
- `Bid1`: Input parameter
- `timestamp_time_second`: Input parameter

**Functionality**: Returns computed result. Iterates over data. Uses numerical operations. 

**Source Code**:
```python
def rise_bid(Bid1,timestamp_time_second):
    rise_ratio = []
    index = np.where(np.array(timestamp_time_second) >= 600)[0][0]
    for i in range(0,index):
        rise_ratio_ = round((Bid1[i] - Bid1[0])*(1.0)/Bid1[0]*100,5)
        rise_ratio.append(rise_ratio_)
    for i in range(index,len(Bid1),1):
        index_start = np.where(np.array(timestamp_time_second[:i]) >= timestamp_time_second[i] - 600)[0][0]
        rise_ratio_ = round((Bid1[i] - Bid1[index_start])*(1.0)/Bid1[index_start]*100,5)
        rise_ratio.append(rise_ratio_)
    return rise_ratio
```

**Detailed Explanation**:

Line 1: `def rise_bid(Bid1,timestamp_time_second):`

Line 2: `rise_ratio = []`
  - Variable assignment or computation

Line 3: `index = np.where(np.array(timestamp_time_second) >= 600)[0][...`
  - Variable assignment or computation

Line 4: `for i in range(0,index):`
  - Loop iteration begins

Line 5: `rise_ratio_ = round((Bid1[i] - Bid1[0])*(1.0)/Bid1[0]*100,5)`
  - Variable assignment or computation

Line 6: `rise_ratio.append(rise_ratio_)`

Line 7: `for i in range(index,len(Bid1),1):`
  - Loop iteration begins

Line 8: `index_start = np.where(np.array(timestamp_time_second[:i]) >...`
  - Variable assignment or computation

Line 9: `rise_ratio_ = round((Bid1[i] - Bid1[index_start])*(1.0)/Bid1...`
  - Variable assignment or computation

Line 10: `rise_ratio.append(rise_ratio_)`

Line 11: `return rise_ratio`
  - Returns value from function

---

### Cell 8

**Type**: Markdown Cell

**Content**:

## Example : 2014/1/16 

---

### Cell 9

**Type**: Markdown Cell

**Content**:

### 1/16

---

### Cell 10

**Type**: Code Cell

**Purpose**: 
This cell executes code logic.

**Source Code**:
```python
data_book = order_book(1,16)
data_book_open = data_book[1380:285495+1] # 9:00 ~ 16:00
data_book_open = data_book_open.reset_index(drop = True)
timestamp_time = day_time(1,16)
timestamp_time_second = time_transform(timestamp_time)
```

**Detailed Explanation**:

Line 1: `data_book = order_book(1,16)`
  - Variable assignment or computation

Line 2: `data_book_open = data_book[1380:285495+1] # 9:00 ~ 16:00`
  - Variable assignment or computation

Line 3: `data_book_open = data_book_open.reset_index(drop = True)`
  - Variable assignment or computation

Line 4: `timestamp_time = day_time(1,16)`
  - Variable assignment or computation

Line 5: `timestamp_time_second = time_transform(timestamp_time)`
  - Variable assignment or computation

---

### Cell 11

**Type**: Code Cell

**Purpose**: 
This cell imports necessary libraries and dependencies for the notebook.

**Imported Modules**:
- `time`: Used for specialized functionality

**Source Code**:
```python
import time 
start = time.time()
Bid1_16,Bid1_Quantity_16,Bid2_16,Bid2_Quantity_16,Bid3_16,Bid3_Quantity_16,Ask1_16,Ask1_Quantity_16,Ask2_16,Ask2_Quantity_16,Ask3_16,Ask3_Quantity_16 = bid123_ask123_Q(data_book_open)
end = time.time()  
print "Total time = %f"%(end - start)
```

**Detailed Explanation**:

Line 1: `import time`

Line 2: `start = time.time()`
  - Variable assignment or computation

Line 3: `Bid1_16,Bid1_Quantity_16,Bid2_16,Bid2_Quantity_16,Bid3_16,Bi...`
  - Variable assignment or computation

Line 4: `end = time.time()`
  - Variable assignment or computation

Line 5: `print "Total time = %f"%(end - start)`
  - Variable assignment or computation

**Cell Outputs**:
- Output type: stream

---

### Cell 12

**Type**: Code Cell

**Purpose**: 
This cell imports necessary libraries and dependencies for the notebook.

**Imported Modules**:
- `time`: Used for specialized functionality

**Source Code**:
```python
import time 
start = time.time()
rise_ratio_ask_16 = rise_ask(Ask1_16,timestamp_time_second)
end = time.time()  
print "Total time = %f"%(end - start) 
```

**Detailed Explanation**:

Line 1: `import time`

Line 2: `start = time.time()`
  - Variable assignment or computation

Line 3: `rise_ratio_ask_16 = rise_ask(Ask1_16,timestamp_time_second)`
  - Variable assignment or computation

Line 4: `end = time.time()`
  - Variable assignment or computation

Line 5: `print "Total time = %f"%(end - start)`
  - Variable assignment or computation

**Cell Outputs**:
- Output type: stream

---

### Cell 13

**Type**: Code Cell

**Purpose**: 
This cell imports necessary libraries and dependencies for the notebook.

**Imported Modules**:
- `time`: Used for specialized functionality

**Source Code**:
```python
import time 
start = time.time()
rise_ratio_bid_16 = rise_bid(Bid1_16,timestamp_time_second)
end = time.time()  
print "Total time = %f"%(end - start) 
```

**Detailed Explanation**:

Line 1: `import time`

Line 2: `start = time.time()`
  - Variable assignment or computation

Line 3: `rise_ratio_bid_16 = rise_bid(Bid1_16,timestamp_time_second)`
  - Variable assignment or computation

Line 4: `end = time.time()`
  - Variable assignment or computation

Line 5: `print "Total time = %f"%(end - start)`
  - Variable assignment or computation

**Cell Outputs**:
- Output type: stream

---

### Cell 14

**Type**: Markdown Cell

**Content**:

### Limit Bid123 Order Quantities

---

### Cell 15

**Type**: Code Cell

**Purpose**: 
This cell imports necessary libraries and dependencies for the notebook.

**Imported Modules**:
- `matplotlib`: Plotting and visualization library

**Source Code**:
```python
import matplotlib.pyplot as plt
plt.figure(figsize = (16,7))
plt.grid()
plot(Bid1_Quantity_16_,label = 'Bid1 Quantity',color = 'r')
plot(Bid2_Quantity_16_,label = 'Bid2 Quantity',color = 'g')
plot(Bid3_Quantity_16_,label = 'Bid3 Quantity',color = 'b')
plt.xlim(0.0,25200)
plt.axvline(x = 900 ,color = 'y',linestyle = '-',label = '09:15', linewidth = 2)
plt.axvline(x = 9000 ,color = 'y',linestyle = '-',label = '11:30', linewidth = 2)
plt.axvline(x = 14400 ,color = 'y',linestyle = '-',label = '13:00', linewidth = 2)

plt.legend(loc = 1)
```

**Detailed Explanation**:

Line 1: `import matplotlib.pyplot as plt`

Line 2: `plt.figure(figsize = (16,7))`
  - Variable assignment or computation

Line 3: `plt.grid()`

Line 4: `plot(Bid1_Quantity_16_,label = 'Bid1 Quantity',color = 'r')`
  - Variable assignment or computation

Line 5: `plot(Bid2_Quantity_16_,label = 'Bid2 Quantity',color = 'g')`
  - Variable assignment or computation

Line 6: `plot(Bid3_Quantity_16_,label = 'Bid3 Quantity',color = 'b')`
  - Variable assignment or computation

Line 7: `plt.xlim(0.0,25200)`

Line 8: `plt.axvline(x = 900 ,color = 'y',linestyle = '-',label = '09...`
  - Variable assignment or computation

Line 9: `plt.axvline(x = 9000 ,color = 'y',linestyle = '-',label = '1...`
  - Variable assignment or computation

Line 10: `plt.axvline(x = 14400 ,color = 'y',linestyle = '-',label = '...`
  - Variable assignment or computation

Line 12: `plt.legend(loc = 1)`
  - Variable assignment or computation

**Cell Outputs**:
- Output type: execute_result
- Output type: display_data

---

### Cell 16

**Type**: Code Cell

**Purpose**: 
This cell imports necessary libraries and dependencies for the notebook.

**Imported Modules**:
- `matplotlib`: Plotting and visualization library

**Source Code**:
```python
import matplotlib.pyplot as plt
plt.figure(figsize = (16,9))
plt.subplot(221)
plt.grid()
plot(Bid1_Quantity_16_,label = 'Bid1 Quantity',color = 'r')
plot(Bid2_Quantity_16_,label = 'Bid2 Quantity',color = 'g')
plot(Bid3_Quantity_16_,label = 'Bid3 Quantity',color = 'b')
plt.xlim(0.0,25200)
plt.xlabel("Second")
plt.ylabel("Quantity")
#plt.axvline(x = 900 ,color = 'y',linestyle = '-',label = '09:15', linewidth = 2)
#plt.axvline(x = 9000 ,color = 'y',linestyle = '-',label = '11:30', linewidth = 2)
#plt.axvline(x = 14400 ,color = 'y',linestyle = '-',label = '13:00', linewidth = 2)
plt.legend(loc = 1,borderpad = 0.08,labelspacing = 0.08)

plt.subplot(222)
plt.grid()
plot(Ask1_Quantity_16_,label = 'Ask1 Quantity',color = 'r')
plot(Ask2_Quantity_16_,label = 'Ask2 Quantity',color = 'g')
plot(Ask3_Quantity_16_,label = 'Ask3 Quantity',color = 'b')
plt.xlabel("Second")
#plt.axvline(x = 900 ,color = 'y',linestyle = '-',label = '09:15', linewidth = 2)
#plt.axvline(x = 9000 ,color = 'y',linestyle = '-',label = '11:30', linewidth = 2)
#plt.axvline(x = 14400 ,color = 'y',linestyle = '-',label = '13:00', linewidth = 2)
plt.xlim(0.0,25200)
plt.legend(loc = 1,borderpad = 0.08,labelspacing = 0.08)
```

**Detailed Explanation**:

Line 1: `import matplotlib.pyplot as plt`

Line 2: `plt.figure(figsize = (16,9))`
  - Variable assignment or computation

Line 3: `plt.subplot(221)`

Line 4: `plt.grid()`

Line 5: `plot(Bid1_Quantity_16_,label = 'Bid1 Quantity',color = 'r')`
  - Variable assignment or computation

Line 6: `plot(Bid2_Quantity_16_,label = 'Bid2 Quantity',color = 'g')`
  - Variable assignment or computation

Line 7: `plot(Bid3_Quantity_16_,label = 'Bid3 Quantity',color = 'b')`
  - Variable assignment or computation

Line 8: `plt.xlim(0.0,25200)`

Line 9: `plt.xlabel("Second")`

Line 10: `plt.ylabel("Quantity")`

Line 14: `plt.legend(loc = 1,borderpad = 0.08,labelspacing = 0.08)`
  - Variable assignment or computation

Line 16: `plt.subplot(222)`

Line 17: `plt.grid()`

Line 18: `plot(Ask1_Quantity_16_,label = 'Ask1 Quantity',color = 'r')`
  - Variable assignment or computation

Line 19: `plot(Ask2_Quantity_16_,label = 'Ask2 Quantity',color = 'g')`
  - Variable assignment or computation

Line 20: `plot(Ask3_Quantity_16_,label = 'Ask3 Quantity',color = 'b')`
  - Variable assignment or computation

... and 6 more lines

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
plt.figure(figsize = (15,15))
plt.subplot(321)
plt.grid()
plot(Bid1_Quantity_16_,label = 'Bid1 Quantity',color = 'r')
plt.xlim(0.0,25200)
plt.axvline(x = 900 ,color = 'y',linestyle = '-',label = '09:15', linewidth = 2)
plt.axvline(x = 9000 ,color = 'y',linestyle = '-',label = '11:30', linewidth = 2)
plt.axvline(x = 14400 ,color = 'y',linestyle = '-',label = '13:00', linewidth = 2)
#plt.xlabel("Second")
plt.ylabel("Quantity")
plt.legend(loc = 1,borderpad = 0.08,labelspacing = 0.08)

plt.subplot(323)
plt.grid()
plot(Bid2_Quantity_16_,label = 'Bid2 Quantity',color = 'g')
plt.xlim(0.0,25200)
plt.axvline(x = 900 ,color = 'y',linestyle = '-',label = '09:15', linewidth = 2)
plt.axvline(x = 9000 ,color = 'y',linestyle = '-',label = '11:30', linewidth = 2)
plt.axvline(x = 14400 ,color = 'y',linestyle = '-',label = '13:00', linewidth = 2)
#plt.xlabel("Second")
plt.ylabel("Quantity")
plt.legend(loc = 1,borderpad = 0.08,labelspacing = 0.08)
plt.subplot(325)

plt.grid()
plot(Bid3_Quantity_16_,label = 'Bid3 Quantity',color = 'b')
plt.xlim(0.0,25200)
plt.axvline(x = 900 ,color = 'y',linestyle = '-',label = '09:15', linewidth = 2)
plt.axvline(x = 9000 ,color = 'y',linestyle = '-',label = '11:30', linewidth = 2)
plt.axvline(x = 14400 ,color = 'y',linestyle = '-',label = '13:00', linewidth = 2)
plt.xlabel("Second")
plt.ylabel("Quantity")
plt.legend(loc = 1,borderpad = 0.08,labelspacing = 0.08)
plt.subplot(322)

plt.grid()
plot(Ask1_Quantity_16_,label = 'Ask1 Quantity',color = 'r')
plt.xlim(0.0,25200)
plt.axvline(x = 900 ,color = 'y',linestyle = '-',label = '09:15', linewidth = 2)
plt.axvline(x = 9000 ,color = 'y',linestyle = '-',label = '11:30', linewidth = 2)
plt.axvline(x = 14400 ,color = 'y',linestyle = '-',label = '13:00', linewidth = 2)
#plt.xlabel("Second")
plt.ylabel("Quantity")
plt.legend(loc = 1,borderpad = 0.08,labelspacing = 0.08)

plt.subplot(324)
plt.grid()
plot(Ask2_Quantity_16_,label = 'Ask2 Quantity',color = 'g')
plt.xlim(0.0,25200)
plt.axvline(x = 900 ,color = 'y',linestyle = '-',label = '09:15', linewidth = 2)
plt.axvline(x = 9000 ,color = 'y',linestyle = '-',label = '11:30', linewidth = 2)
plt.axvline(x = 14400 ,color = 'y',linestyle = '-',label = '13:00', linewidth = 2)
#plt.xlabel("Second")
plt.ylabel("Quantity")
plt.legend(loc = 1,borderpad = 0.08,labelspacing = 0.08)

plt.subplot(326)
plt.grid()
plot(Ask3_Quantity_16_,label = 'Ask3 Quantity',color = 'b')
plt.xlim(0.0,25200)
plt.axvline(x = 900 ,color = 'y',linestyle = '-',label = '09:15', linewidth = 2)
plt.axvline(x = 9000 ,color = 'y',linestyle = '-',label = '11:30', linewidth = 2)
plt.axvline(x = 14400 ,color = 'y',linestyle = '-',label = '13:00', linewidth = 2)
plt.xlabel("Second")
plt.ylabel("Quantity")
plt.legend(loc = 1,borderpad = 0.08,labelspacing = 0.08)

```

**Detailed Explanation**:

Line 1: `plt.figure(figsize = (15,15))`
  - Variable assignment or computation

Line 2: `plt.subplot(321)`

Line 3: `plt.grid()`

Line 4: `plot(Bid1_Quantity_16_,label = 'Bid1 Quantity',color = 'r')`
  - Variable assignment or computation

Line 5: `plt.xlim(0.0,25200)`

Line 6: `plt.axvline(x = 900 ,color = 'y',linestyle = '-',label = '09...`
  - Variable assignment or computation

Line 7: `plt.axvline(x = 9000 ,color = 'y',linestyle = '-',label = '1...`
  - Variable assignment or computation

Line 8: `plt.axvline(x = 14400 ,color = 'y',linestyle = '-',label = '...`
  - Variable assignment or computation

Line 10: `plt.ylabel("Quantity")`

Line 11: `plt.legend(loc = 1,borderpad = 0.08,labelspacing = 0.08)`
  - Variable assignment or computation

Line 13: `plt.subplot(323)`

Line 14: `plt.grid()`

Line 15: `plot(Bid2_Quantity_16_,label = 'Bid2 Quantity',color = 'g')`
  - Variable assignment or computation

Line 16: `plt.xlim(0.0,25200)`

Line 17: `plt.axvline(x = 900 ,color = 'y',linestyle = '-',label = '09...`
  - Variable assignment or computation

Line 18: `plt.axvline(x = 9000 ,color = 'y',linestyle = '-',label = '1...`
  - Variable assignment or computation

Line 19: `plt.axvline(x = 14400 ,color = 'y',linestyle = '-',label = '...`
  - Variable assignment or computation

... and 47 more lines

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
Bid1_Quantity_16_ = []
for i in range(0,25200,1):
    index = np.where(array(timestamp_time_second) <= i)[0][-1]
    Bid1_Quantity_16_.append(Bid1_Quantity_16[index])
```

**Detailed Explanation**:

Line 1: `Bid1_Quantity_16_ = []`
  - Variable assignment or computation

Line 2: `for i in range(0,25200,1):`
  - Loop iteration begins

Line 3: `index = np.where(array(timestamp_time_second) <= i)[0][-1]`
  - Variable assignment or computation

Line 4: `Bid1_Quantity_16_.append(Bid1_Quantity_16[index])`

---

### Cell 19

**Type**: Code Cell

**Purpose**: 
This cell imports necessary libraries and dependencies for the notebook.

**Imported Modules**:
- `matplotlib`: Plotting and visualization library

**Source Code**:
```python
import matplotlib.pyplot as plt
plt.figure(figsize = (16,7))
plt.grid()
plot(Bid1_Quantity_16_,label = 'Bid1 Quantity')
plt.xlabel("Second")
plt.ylabel("Quantity")
plt.axvline(x = 900 ,color = 'y',linestyle = '-',label = '09:15', linewidth = 2)
plt.axvline(x = 9000 ,color = 'y',linestyle = '-',label = '11:30', linewidth = 2)
plt.axvline(x = 14400 ,color = 'y',linestyle = '-',label = '13:00', linewidth = 2)
plt.xlim(0.0,25200)
plt.legend(loc = 1)
```

**Detailed Explanation**:

Line 1: `import matplotlib.pyplot as plt`

Line 2: `plt.figure(figsize = (16,7))`
  - Variable assignment or computation

Line 3: `plt.grid()`

Line 4: `plot(Bid1_Quantity_16_,label = 'Bid1 Quantity')`
  - Variable assignment or computation

Line 5: `plt.xlabel("Second")`

Line 6: `plt.ylabel("Quantity")`

Line 7: `plt.axvline(x = 900 ,color = 'y',linestyle = '-',label = '09...`
  - Variable assignment or computation

Line 8: `plt.axvline(x = 9000 ,color = 'y',linestyle = '-',label = '1...`
  - Variable assignment or computation

Line 9: `plt.axvline(x = 14400 ,color = 'y',linestyle = '-',label = '...`
  - Variable assignment or computation

Line 10: `plt.xlim(0.0,25200)`

Line 11: `plt.legend(loc = 1)`
  - Variable assignment or computation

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
Bid2_Quantity_16_ = []
for i in range(0,25200,1):
    index = np.where(array(timestamp_time_second) <= i)[0][-1]
    Bid2_Quantity_16_.append(Bid2_Quantity_16[index])
```

**Detailed Explanation**:

Line 1: `Bid2_Quantity_16_ = []`
  - Variable assignment or computation

Line 2: `for i in range(0,25200,1):`
  - Loop iteration begins

Line 3: `index = np.where(array(timestamp_time_second) <= i)[0][-1]`
  - Variable assignment or computation

Line 4: `Bid2_Quantity_16_.append(Bid2_Quantity_16[index])`

---

### Cell 21

**Type**: Code Cell

**Purpose**: 
This cell imports necessary libraries and dependencies for the notebook.

**Imported Modules**:
- `matplotlib`: Plotting and visualization library

**Source Code**:
```python
import matplotlib.pyplot as plt
plt.figure(figsize = (16,7))
plt.grid()
plot(Bid2_Quantity_16_,label = 'Bid2 Quantity')
plt.xlim(0.0,25200)
plt.legend(loc = 1)
```

**Detailed Explanation**:

Line 1: `import matplotlib.pyplot as plt`

Line 2: `plt.figure(figsize = (16,7))`
  - Variable assignment or computation

Line 3: `plt.grid()`

Line 4: `plot(Bid2_Quantity_16_,label = 'Bid2 Quantity')`
  - Variable assignment or computation

Line 5: `plt.xlim(0.0,25200)`

Line 6: `plt.legend(loc = 1)`
  - Variable assignment or computation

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
Bid3_Quantity_16_ = []
for i in range(0,25200,1):
    index = np.where(array(timestamp_time_second) <= i)[0][-1]
    Bid3_Quantity_16_.append(Bid3_Quantity_16[index])
```

**Detailed Explanation**:

Line 1: `Bid3_Quantity_16_ = []`
  - Variable assignment or computation

Line 2: `for i in range(0,25200,1):`
  - Loop iteration begins

Line 3: `index = np.where(array(timestamp_time_second) <= i)[0][-1]`
  - Variable assignment or computation

Line 4: `Bid3_Quantity_16_.append(Bid3_Quantity_16[index])`

---

### Cell 23

**Type**: Code Cell

**Purpose**: 
This cell imports necessary libraries and dependencies for the notebook.

**Imported Modules**:
- `matplotlib`: Plotting and visualization library

**Source Code**:
```python
import matplotlib.pyplot as plt
plt.figure(figsize = (16,7))
plt.grid()
plot(Bid3_Quantity_16_,label = 'Bid3 Quantity')
plt.xlim(0.0,25200)
plt.legend(loc = 1)
```

**Detailed Explanation**:

Line 1: `import matplotlib.pyplot as plt`

Line 2: `plt.figure(figsize = (16,7))`
  - Variable assignment or computation

Line 3: `plt.grid()`

Line 4: `plot(Bid3_Quantity_16_,label = 'Bid3 Quantity')`
  - Variable assignment or computation

Line 5: `plt.xlim(0.0,25200)`

Line 6: `plt.legend(loc = 1)`
  - Variable assignment or computation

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
Ask1_Quantity_16_ = []
for i in range(0,25200,1):
    index = np.where(array(timestamp_time_second) <= i)[0][-1]
    Ask1_Quantity_16_.append(Ask1_Quantity_16[index])
```

**Detailed Explanation**:

Line 1: `Ask1_Quantity_16_ = []`
  - Variable assignment or computation

Line 2: `for i in range(0,25200,1):`
  - Loop iteration begins

Line 3: `index = np.where(array(timestamp_time_second) <= i)[0][-1]`
  - Variable assignment or computation

Line 4: `Ask1_Quantity_16_.append(Ask1_Quantity_16[index])`

---

### Cell 26

**Type**: Code Cell

**Purpose**: 
This cell executes code logic.

**Source Code**:
```python
Ask2_Quantity_16_ = []
for i in range(0,25200,1):
    index = np.where(array(timestamp_time_second) <= i)[0][-1]
    Ask2_Quantity_16_.append(Ask2_Quantity_16[index])
```

**Detailed Explanation**:

Line 1: `Ask2_Quantity_16_ = []`
  - Variable assignment or computation

Line 2: `for i in range(0,25200,1):`
  - Loop iteration begins

Line 3: `index = np.where(array(timestamp_time_second) <= i)[0][-1]`
  - Variable assignment or computation

Line 4: `Ask2_Quantity_16_.append(Ask2_Quantity_16[index])`

---

### Cell 27

**Type**: Code Cell

**Purpose**: 
This cell executes code logic.

**Source Code**:
```python
Ask3_Quantity_16_ = []
for i in range(0,25200,1):
    index = np.where(array(timestamp_time_second) <= i)[0][-1]
    Ask3_Quantity_16_.append(Ask3_Quantity_16[index])
```

**Detailed Explanation**:

Line 1: `Ask3_Quantity_16_ = []`
  - Variable assignment or computation

Line 2: `for i in range(0,25200,1):`
  - Loop iteration begins

Line 3: `index = np.where(array(timestamp_time_second) <= i)[0][-1]`
  - Variable assignment or computation

Line 4: `Ask3_Quantity_16_.append(Ask3_Quantity_16[index])`

---

### Cell 28

**Type**: Code Cell

**Purpose**: 
This cell imports necessary libraries and dependencies for the notebook.

**Imported Modules**:
- `matplotlib`: Plotting and visualization library

**Source Code**:
```python
import matplotlib.pyplot as plt
plt.figure(figsize = (16,7))
plt.grid()
plot(Ask1_Quantity_16_,label = 'Ask1 Quantity')
plt.xlim(0.0,25200)
plt.legend(loc = 1)
```

**Detailed Explanation**:

Line 1: `import matplotlib.pyplot as plt`

Line 2: `plt.figure(figsize = (16,7))`
  - Variable assignment or computation

Line 3: `plt.grid()`

Line 4: `plot(Ask1_Quantity_16_,label = 'Ask1 Quantity')`
  - Variable assignment or computation

Line 5: `plt.xlim(0.0,25200)`

Line 6: `plt.legend(loc = 1)`
  - Variable assignment or computation

**Cell Outputs**:
- Output type: execute_result
- Output type: display_data

---

### Cell 29

**Type**: Code Cell

**Purpose**: 
This cell imports necessary libraries and dependencies for the notebook.

**Imported Modules**:
- `matplotlib`: Plotting and visualization library

**Source Code**:
```python
import matplotlib.pyplot as plt
plt.figure(figsize = (16,7))
plt.grid()
plot(Ask2_Quantity_16_,label = 'Ask2 Quantity')
plt.xlim(0.0,25200)
plt.legend(loc = 1)
```

**Detailed Explanation**:

Line 1: `import matplotlib.pyplot as plt`

Line 2: `plt.figure(figsize = (16,7))`
  - Variable assignment or computation

Line 3: `plt.grid()`

Line 4: `plot(Ask2_Quantity_16_,label = 'Ask2 Quantity')`
  - Variable assignment or computation

Line 5: `plt.xlim(0.0,25200)`

Line 6: `plt.legend(loc = 1)`
  - Variable assignment or computation

**Cell Outputs**:
- Output type: execute_result
- Output type: display_data

---

### Cell 30

**Type**: Code Cell

**Purpose**: 
This cell imports necessary libraries and dependencies for the notebook.

**Imported Modules**:
- `matplotlib`: Plotting and visualization library

**Source Code**:
```python
import matplotlib.pyplot as plt
plt.figure(figsize = (16,7))
plt.grid()
plot(Ask3_Quantity_16_,label = 'Ask3 Quantity')
plt.xlim(0.0,25200)
plt.legend(loc = 1)
```

**Detailed Explanation**:

Line 1: `import matplotlib.pyplot as plt`

Line 2: `plt.figure(figsize = (16,7))`
  - Variable assignment or computation

Line 3: `plt.grid()`

Line 4: `plot(Ask3_Quantity_16_,label = 'Ask3 Quantity')`
  - Variable assignment or computation

Line 5: `plt.xlim(0.0,25200)`

Line 6: `plt.legend(loc = 1)`
  - Variable assignment or computation

**Cell Outputs**:
- Output type: execute_result
- Output type: display_data

---

### Cell 31

**Type**: Code Cell

**Purpose**: 
This cell executes code logic.

**Source Code**:
```python
bas_16 = array(Ask1_16) - array(Bid1_16)
```

**Detailed Explanation**:

Line 1: `bas_16 = array(Ask1_16) - array(Bid1_16)`
  - Variable assignment or computation

---

### Cell 32

**Type**: Code Cell

**Purpose**: 
This cell executes code logic.

**Source Code**:
```python
bas_16_one_second = []
for i in range(0,25200,1):
    
    index = np.where(array(timestamp_time_second) <= i)[0][-1]
    bas_16_one_second.append(bas_16[index])
```

**Detailed Explanation**:

Line 1: `bas_16_one_second = []`
  - Variable assignment or computation

Line 2: `for i in range(0,25200,1):`
  - Loop iteration begins

Line 4: `index = np.where(array(timestamp_time_second) <= i)[0][-1]`
  - Variable assignment or computation

Line 5: `bas_16_one_second.append(bas_16[index])`

---

### Cell 33

**Type**: Markdown Cell

**Content**:

### Spread 

---

### Cell 34

**Type**: Code Cell

**Purpose**: 
This cell executes code logic.

**Source Code**:
```python
hist(array(bas_16_one_second)/5.0,bins = 50)
```

**Detailed Explanation**:

Line 1: `hist(array(bas_16_one_second)/5.0,bins = 50)`
  - Variable assignment or computation

**Cell Outputs**:
- Output type: execute_result
- Output type: display_data

---

### Cell 35

**Type**: Code Cell

**Purpose**: 
This cell executes code logic.

**Source Code**:
```python
min_Ask1_16_time_series = []
min_Ask1_16_time_series.append(0)
for i in range(1,len(Ask1_16),1):
    min_Ask1_16_time_series.append(min(Ask1_16[i:]))
```

**Detailed Explanation**:

Line 1: `min_Ask1_16_time_series = []`
  - Variable assignment or computation

Line 2: `min_Ask1_16_time_series.append(0)`

Line 3: `for i in range(1,len(Ask1_16),1):`
  - Loop iteration begins

Line 4: `min_Ask1_16_time_series.append(min(Ask1_16[i:]))`

---

### Cell 36

**Type**: Code Cell

**Purpose**: 
This cell executes code logic.

**Source Code**:
```python
max_Bid1_16_time_series = []
max_Bid1_16_time_series.append(0)
for i in range(1,len(Bid1_16),1):
    max_Bid1_16_time_series.append(max(Bid1_16[i:]))
```

**Detailed Explanation**:

Line 1: `max_Bid1_16_time_series = []`
  - Variable assignment or computation

Line 2: `max_Bid1_16_time_series.append(0)`

Line 3: `for i in range(1,len(Bid1_16),1):`
  - Loop iteration begins

Line 4: `max_Bid1_16_time_series.append(max(Bid1_16[i:]))`

---

### Cell 37

**Type**: Markdown Cell

**Content**:

### Prices for bid1 & ask1

---

### Cell 38

**Type**: Code Cell

**Purpose**: 
This cell imports necessary libraries and dependencies for the notebook.

**Imported Modules**:
- `matplotlib`: Plotting and visualization library

**Source Code**:
```python
import matplotlib.pyplot as plt
plt.figure(figsize = (16,7))
plt.grid()
plot(Ask1_16[0:len(Ask1_16)],label = 'Ask1',color = 'b')
#plot(Ask2[0:data_trade_time_series_0900_0930],label = 'Ask2')
#plot(Ask3[0:data_trade_time_series_0900_0930],label = 'Ask3')
plot(min_Ask1_16_time_series[0:len(Ask1_16)],label = 'min Ask1 (close)', linewidth = 2,color = 'y')
plot(max_Bid1_16_time_series[0:len(Ask1_16)],label = 'max Bid1 (close)', linewidth = 2,color = 'g')

plot(Bid1_16[0:len(Ask1_16)],label = 'Bid1',color = 'r')
#plot(Bid2[0:data_trade_time_series_0900_0930],label = 'Bid2')
#plot(Bid3[0:data_trade_time_series_0900_0930],label = 'Bid3')
plt.ylim(6710,6810)
plt.legend(loc = 4)
index1 = np.where(np.array(max_Bid1_16_time_series[0:len(Ask1_16)]) == max(max_Bid1_16_time_series[0:len(Ask1_16)]))[0][-1]
plt.axvline(x = index1 ,color = 'g',linestyle = '-',label = 0.4, linewidth = 2)
index2 = np.where(np.array(min_Ask1_16_time_series[0:len(Ask1_16)]) == unique(min_Ask1_16_time_series[0:len(Ask1_16)][1]))[0][-1]
plt.axvline(x = index2 ,color = 'y',linestyle = '-',label = 0.4, linewidth = 2)

```

**Detailed Explanation**:

Line 1: `import matplotlib.pyplot as plt`

Line 2: `plt.figure(figsize = (16,7))`
  - Variable assignment or computation

Line 3: `plt.grid()`

Line 4: `plot(Ask1_16[0:len(Ask1_16)],label = 'Ask1',color = 'b')`
  - Variable assignment or computation

Line 7: `plot(min_Ask1_16_time_series[0:len(Ask1_16)],label = 'min As...`
  - Variable assignment or computation

Line 8: `plot(max_Bid1_16_time_series[0:len(Ask1_16)],label = 'max Bi...`
  - Variable assignment or computation

Line 10: `plot(Bid1_16[0:len(Ask1_16)],label = 'Bid1',color = 'r')`
  - Variable assignment or computation

Line 13: `plt.ylim(6710,6810)`

Line 14: `plt.legend(loc = 4)`
  - Variable assignment or computation

Line 15: `index1 = np.where(np.array(max_Bid1_16_time_series[0:len(Ask...`
  - Variable assignment or computation

Line 16: `plt.axvline(x = index1 ,color = 'g',linestyle = '-',label = ...`
  - Variable assignment or computation

Line 17: `index2 = np.where(np.array(min_Ask1_16_time_series[0:len(Ask...`
  - Variable assignment or computation

Line 18: `plt.axvline(x = index2 ,color = 'y',linestyle = '-',label = ...`
  - Variable assignment or computation

**Cell Outputs**:
- Output type: execute_result
- Output type: display_data

---

### Cell 39

**Type**: Code Cell

**Purpose**: 
This cell imports necessary libraries and dependencies for the notebook.

**Imported Modules**:
- `time`: Used for specialized functionality

**Source Code**:
```python
import time 
start = time.time()
min15_Ask1_time_series = []
min15_Ask1_time_series.append(0)
i = 0
for j in range(1,len(Ask1_16),1):
    
    index = np.where(array(timestamp_time_second) <= i)[0][-1]
    #print 'i = %d'%(i)
    #print 'index = %d'%(index)
    #print 'timestamp = %d'%(timestamp_time_second[index])
    if i < 25200 - 900:
            index_15_min = np.where(np.array(timestamp_time_second[index:]) >= i + 900)[0][0]
    min_15 = min(Ask1_16[(index+1):(index + 1 + index_15_min + 1)])
    min15_Ask1_time_series.append(min_15)
    if timestamp_time_second[j] > i:
        i = i + 1
    
#max_Bid1_time_series = []
#max_Bid1_time_series.append(0)
#for i in range(1,len(Ask1),1):
#    max_Bid1_time_series.append(max(Bid1[i:]))
end = time.time()  
print "Total time = %f"%(end - start) 
```

**Detailed Explanation**:

Line 1: `import time`

Line 2: `start = time.time()`
  - Variable assignment or computation

Line 3: `min15_Ask1_time_series = []`
  - Variable assignment or computation

Line 4: `min15_Ask1_time_series.append(0)`

Line 5: `i = 0`
  - Variable assignment or computation

Line 6: `for j in range(1,len(Ask1_16),1):`
  - Loop iteration begins

Line 8: `index = np.where(array(timestamp_time_second) <= i)[0][-1]`
  - Variable assignment or computation

Line 12: `if i < 25200 - 900:`
  - Conditional check

Line 13: `index_15_min = np.where(np.array(timestamp_time_second[index...`
  - Variable assignment or computation

Line 14: `min_15 = min(Ask1_16[(index+1):(index + 1 + index_15_min + 1...`
  - Variable assignment or computation

Line 15: `min15_Ask1_time_series.append(min_15)`

Line 16: `if timestamp_time_second[j] > i:`
  - Conditional check

Line 17: `i = i + 1`
  - Variable assignment or computation

... and 4 more lines

**Cell Outputs**:
- Output type: stream

---

### Cell 40

**Type**: Code Cell

**Purpose**: 
This cell imports necessary libraries and dependencies for the notebook.

**Imported Modules**:
- `time`: Used for specialized functionality

**Source Code**:
```python
import time 
start = time.time()
max_Bid1_time_series = []
max_Bid1_time_series.append(0)
i = 0
for j in range(1,len(Bid1_16),1):
    
    index = np.where(array(timestamp_time_second) <= i)[0][-1]
    #print 'i = %d'%(i)
    #print 'index = %d'%(index)
    #print 'timestamp = %d'%(timestamp_time_second[index])
    if i < 25200 - 900:
            index_15_max = np.where(np.array(timestamp_time_second[index:]) >= i + 900)[0][0]
    max_15 = max(Bid1_16[(index+1):(index + 1 + index_15_max + 1)])
    max_Bid1_time_series.append(max_15)
    if timestamp_time_second[j] > i:
        i = i + 1

end = time.time()  
print "Total time = %f"%(end - start) 
```

**Detailed Explanation**:

Line 1: `import time`

Line 2: `start = time.time()`
  - Variable assignment or computation

Line 3: `max_Bid1_time_series = []`
  - Variable assignment or computation

Line 4: `max_Bid1_time_series.append(0)`

Line 5: `i = 0`
  - Variable assignment or computation

Line 6: `for j in range(1,len(Bid1_16),1):`
  - Loop iteration begins

Line 8: `index = np.where(array(timestamp_time_second) <= i)[0][-1]`
  - Variable assignment or computation

Line 12: `if i < 25200 - 900:`
  - Conditional check

Line 13: `index_15_max = np.where(np.array(timestamp_time_second[index...`
  - Variable assignment or computation

Line 14: `max_15 = max(Bid1_16[(index+1):(index + 1 + index_15_max + 1...`
  - Variable assignment or computation

Line 15: `max_Bid1_time_series.append(max_15)`

Line 16: `if timestamp_time_second[j] > i:`
  - Conditional check

Line 17: `i = i + 1`
  - Variable assignment or computation

Line 19: `end = time.time()`
  - Variable assignment or computation

Line 20: `print "Total time = %f"%(end - start)`
  - Variable assignment or computation

**Cell Outputs**:
- Output type: stream

---

### Cell 41

**Type**: Code Cell

**Purpose**: 
This cell executes code logic.

**Source Code**:
```python
close_price = 6750
weight1 = 0.50
weight2 = 0.30
weight3 = 0.20
```

**Detailed Explanation**:

Line 1: `close_price = 6750`
  - Variable assignment or computation

Line 2: `weight1 = 0.50`
  - Variable assignment or computation

Line 3: `weight2 = 0.30`
  - Variable assignment or computation

Line 4: `weight3 = 0.20`
  - Variable assignment or computation

---

### Cell 42

**Type**: Markdown Cell

**Content**:

### Draw ask1 min price in the last 15 mins.

---

### Cell 43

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
plot(Ask1_16[0:len(Ask1_16)],label = 'Ask1',color = 'b')
#plot(Ask2[0:len(Ask1)],label = 'Ask2')
#plot(Ask3[0:data_trade_time_series_1530_1600],label = 'Ask3')
plot(min15_Ask1_time_series[0:len(Ask1_16)],label = 'min Ask1(15 min)', linewidth = 1.2,color = 'y')
plot(max_Bid1_time_series[0:len(Ask1_16)],label = 'max Bid1(15 min)', linewidth = 1.2,color = 'g')

plot(Bid1_16[0:len(Bid1_16)],label = 'Bid1',color = 'r')
#plot(Bid2[0:len(Ask1)],label = 'Bid2')
#plot(Bid3[0:data_trade_time_series_1530_1600],label = 'Bid3')
plt.ylim(6710,6805)
plt.xlabel("Microsecond")
plt.ylabel("A50 Price")
plt.legend(loc = 1)
```

**Detailed Explanation**:

Line 1: `import matplotlib.pyplot as plt`

Line 2: `plt.figure(figsize = (16,6))`
  - Variable assignment or computation

Line 3: `plt.grid()`

Line 4: `plot(Ask1_16[0:len(Ask1_16)],label = 'Ask1',color = 'b')`
  - Variable assignment or computation

Line 7: `plot(min15_Ask1_time_series[0:len(Ask1_16)],label = 'min Ask...`
  - Variable assignment or computation

Line 8: `plot(max_Bid1_time_series[0:len(Ask1_16)],label = 'max Bid1(...`
  - Variable assignment or computation

Line 10: `plot(Bid1_16[0:len(Bid1_16)],label = 'Bid1',color = 'r')`
  - Variable assignment or computation

Line 13: `plt.ylim(6710,6805)`

Line 14: `plt.xlabel("Microsecond")`

Line 15: `plt.ylabel("A50 Price")`

Line 16: `plt.legend(loc = 1)`
  - Variable assignment or computation

**Cell Outputs**:
- Output type: execute_result
- Output type: display_data

---

### Cell 44

**Type**: Markdown Cell

**Content**:

### Find some pattern with rise ratio.

---

### Cell 45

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
plot(Ask1_16[0:len(Ask1_16)],label = 'Ask1',color = 'b')
#plot(Ask2[0:len(Ask1)],label = 'Ask2')
#plot(Ask3[0:data_trade_time_series_1530_1600],label = 'Ask3')
plot(min15_Ask1_time_series[0:len(Ask1_16)],label = 'min Ask1(15 min)', linewidth = 1.2,color = 'y')
plot(max_Bid1_time_series[0:len(Ask1_16)],label = 'max Bid1(15 min)', linewidth = 1.2,color = 'g')
plt.axvline(x = index11_16 ,color = 'y',linestyle = '-',label = '11:30', linewidth = 2)
plt.axvline(x = index13_16 ,color = 'y',linestyle = '-',label = '13:00', linewidth = 2)
plot(Bid1_16[0:len(Bid1_16)],label = 'Bid1',color = 'r')
#plot(Bid2[0:len(Ask1)],label = 'Bid2')
#plot(Bid3[0:data_trade_time_series_1530_1600],label = 'Bid3')
plt.ylim(6710,6805)
plt.legend(loc = 1)

plt.figure(figsize = (16,3))
plt.grid()
plot(rise_ratio_ask_16,label = 'Ask1 Rise Ratio', linewidth = 1.2,color = 'b')

plt.axhline(0.4,color = 'g',linestyle = '-',label = 0.4, linewidth = 1.2)
plt.axhline(0.15,color = 'r',linestyle = '-',label = 0.15, linewidth = 1.2)
plt.axhline(-0.15,color = 'g',linestyle = '-',label = -0.15, linewidth = 1.2)
plt.axhline(-0.4,color = 'g',linestyle = '-',label = -0.4, linewidth = 1.2)
plt.ylim(-0.65,0.65)
plt.legend(loc = 1,borderpad = 0.08,labelspacing = 0.08)

plt.figure(figsize = (16,3))
plt.grid()
plot(rise_ratio_bid_16,label = 'Bid1 Rise Ratio', linewidth = 1.2,color = 'b')

plt.axhline(0.4,color = 'g',linestyle = '-',label = 0.4, linewidth = 1.2)
plt.axhline(0.15,color = 'r',linestyle = '-',label = 0.15, linewidth = 1.2)
plt.axhline(-0.15,color = 'g',linestyle = '-',label = -0.15, linewidth = 1.2)
plt.axhline(-0.4,color = 'g',linestyle = '-',label = -0.4, linewidth = 1.2)
plt.ylim(-0.65,0.65)
plt.xlabel("Microsecond")
plt.legend(loc = 1,borderpad = 0.08,labelspacing = 0.08)
```

**Detailed Explanation**:

Line 1: `import matplotlib.pyplot as plt`

Line 2: `plt.figure(figsize = (16,6))`
  - Variable assignment or computation

Line 3: `plt.grid()`

Line 4: `plot(Ask1_16[0:len(Ask1_16)],label = 'Ask1',color = 'b')`
  - Variable assignment or computation

Line 7: `plot(min15_Ask1_time_series[0:len(Ask1_16)],label = 'min Ask...`
  - Variable assignment or computation

Line 8: `plot(max_Bid1_time_series[0:len(Ask1_16)],label = 'max Bid1(...`
  - Variable assignment or computation

Line 9: `plt.axvline(x = index11_16 ,color = 'y',linestyle = '-',labe...`
  - Variable assignment or computation

Line 10: `plt.axvline(x = index13_16 ,color = 'y',linestyle = '-',labe...`
  - Variable assignment or computation

Line 11: `plot(Bid1_16[0:len(Bid1_16)],label = 'Bid1',color = 'r')`
  - Variable assignment or computation

Line 14: `plt.ylim(6710,6805)`

Line 15: `plt.legend(loc = 1)`
  - Variable assignment or computation

Line 17: `plt.figure(figsize = (16,3))`
  - Variable assignment or computation

Line 18: `plt.grid()`

Line 19: `plot(rise_ratio_ask_16,label = 'Ask1 Rise Ratio', linewidth ...`
  - Variable assignment or computation

... and 18 more lines

**Cell Outputs**:
- Output type: execute_result
- Output type: display_data
- Output type: display_data

---

### Cell 46

**Type**: Markdown Cell

**Content**:

### Day 1/17

---

### Cell 47

**Type**: Code Cell

**Purpose**: 
This cell executes code logic.

**Source Code**:
```python
data_book = order_book(1,17)
data_book_open = data_book[968:377687+1] # 9:00 ~ 16:00
data_book_open = data_book_open.reset_index(drop = True)
timestamp_time = day_time(1,17)
timestamp_time_second = time_transform(timestamp_time)
```

**Detailed Explanation**:

Line 1: `data_book = order_book(1,17)`
  - Variable assignment or computation

Line 2: `data_book_open = data_book[968:377687+1] # 9:00 ~ 16:00`
  - Variable assignment or computation

Line 3: `data_book_open = data_book_open.reset_index(drop = True)`
  - Variable assignment or computation

Line 4: `timestamp_time = day_time(1,17)`
  - Variable assignment or computation

Line 5: `timestamp_time_second = time_transform(timestamp_time)`
  - Variable assignment or computation

---

### Cell 48

**Type**: Code Cell

**Purpose**: 
This cell imports necessary libraries and dependencies for the notebook.

**Imported Modules**:
- `time`: Used for specialized functionality

**Source Code**:
```python
import time 
start = time.time()
Bid1_17,Bid1_Quantity_17,Bid2_17,Bid2_Quantity_17,Bid3_17,Bid3_Quantity_17,Ask1_17,Ask1_Quantity_17,Ask2_17,Ask2_Quantity_17,Ask3_17,Ask3_Quantity_17 = bid123_ask123_Q(data_book_open)
end = time.time()  
print "Total time = %f"%(end - start)
```

**Detailed Explanation**:

Line 1: `import time`

Line 2: `start = time.time()`
  - Variable assignment or computation

Line 3: `Bid1_17,Bid1_Quantity_17,Bid2_17,Bid2_Quantity_17,Bid3_17,Bi...`
  - Variable assignment or computation

Line 4: `end = time.time()`
  - Variable assignment or computation

Line 5: `print "Total time = %f"%(end - start)`
  - Variable assignment or computation

**Cell Outputs**:
- Output type: stream

---

### Cell 49

**Type**: Code Cell

**Purpose**: 
This cell imports necessary libraries and dependencies for the notebook.

**Imported Modules**:
- `time`: Used for specialized functionality

**Source Code**:
```python
import time 
start = time.time()
rise_ratio_ask_17 = rise_ask(Ask1_17,timestamp_time_second)
end = time.time()  
print "Total time = %f"%(end - start) 
```

**Detailed Explanation**:

Line 1: `import time`

Line 2: `start = time.time()`
  - Variable assignment or computation

Line 3: `rise_ratio_ask_17 = rise_ask(Ask1_17,timestamp_time_second)`
  - Variable assignment or computation

Line 4: `end = time.time()`
  - Variable assignment or computation

Line 5: `print "Total time = %f"%(end - start)`
  - Variable assignment or computation

**Cell Outputs**:
- Output type: stream

---

### Cell 50

**Type**: Code Cell

**Purpose**: 
This cell imports necessary libraries and dependencies for the notebook.

**Imported Modules**:
- `time`: Used for specialized functionality

**Source Code**:
```python
import time 
start = time.time()
rise_ratio_bid_17 = rise_bid(Bid1_17,timestamp_time_second)
end = time.time()  
print "Total time = %f"%(end - start) 
```

**Detailed Explanation**:

Line 1: `import time`

Line 2: `start = time.time()`
  - Variable assignment or computation

Line 3: `rise_ratio_bid_17 = rise_bid(Bid1_17,timestamp_time_second)`
  - Variable assignment or computation

Line 4: `end = time.time()`
  - Variable assignment or computation

Line 5: `print "Total time = %f"%(end - start)`
  - Variable assignment or computation

**Cell Outputs**:
- Output type: stream

---

### Cell 51

**Type**: Code Cell

**Purpose**: 
This cell executes code logic.

**Source Code**:
```python
close_price = 6680
weight1 = 0.50
weight2 = 0.30
weight3 = 0.20
```

**Detailed Explanation**:

Line 1: `close_price = 6680`
  - Variable assignment or computation

Line 2: `weight1 = 0.50`
  - Variable assignment or computation

Line 3: `weight2 = 0.30`
  - Variable assignment or computation

Line 4: `weight3 = 0.20`
  - Variable assignment or computation

---

### Cell 52

**Type**: Markdown Cell

**Content**:

### Day 1/20

---

### Cell 53

**Type**: Code Cell

**Purpose**: 
This cell executes code logic.

**Source Code**:
```python
data_book = order_book(1,20)
data_book_open = data_book[1300:332255+1] # 9:00 ~ 16:00
data_book_open = data_book_open.reset_index(drop = True)
timestamp_time = day_time(1,20)
timestamp_time_second = time_transform(timestamp_time)
```

**Detailed Explanation**:

Line 1: `data_book = order_book(1,20)`
  - Variable assignment or computation

Line 2: `data_book_open = data_book[1300:332255+1] # 9:00 ~ 16:00`
  - Variable assignment or computation

Line 3: `data_book_open = data_book_open.reset_index(drop = True)`
  - Variable assignment or computation

Line 4: `timestamp_time = day_time(1,20)`
  - Variable assignment or computation

Line 5: `timestamp_time_second = time_transform(timestamp_time)`
  - Variable assignment or computation

---

### Cell 54

**Type**: Code Cell

**Purpose**: 
This cell imports necessary libraries and dependencies for the notebook.

**Imported Modules**:
- `time`: Used for specialized functionality

**Source Code**:
```python
import time 
start = time.time()
Bid1_20,Bid1_Quantity_20,Bid2_20,Bid2_Quantity_20,Bid3_20,Bid3_Quantity_20,Ask1_20,Ask1_Quantity_20,Ask2_20,Ask2_Quantity_20,Ask3_20,Ask3_Quantity_20 = bid123_ask123_Q(data_book_open)
end = time.time()  
print "Total time = %f"%(end - start)
```

**Detailed Explanation**:

Line 1: `import time`

Line 2: `start = time.time()`
  - Variable assignment or computation

Line 3: `Bid1_20,Bid1_Quantity_20,Bid2_20,Bid2_Quantity_20,Bid3_20,Bi...`
  - Variable assignment or computation

Line 4: `end = time.time()`
  - Variable assignment or computation

Line 5: `print "Total time = %f"%(end - start)`
  - Variable assignment or computation

**Cell Outputs**:
- Output type: stream

---

### Cell 55

**Type**: Code Cell

**Purpose**: 
This cell imports necessary libraries and dependencies for the notebook.

**Imported Modules**:
- `time`: Used for specialized functionality

**Source Code**:
```python
import time 
start = time.time()
rise_ratio_ask_20 = rise_ask(Ask1_20,timestamp_time_second)
end = time.time()  
print "Total time = %f"%(end - start) 
```

**Detailed Explanation**:

Line 1: `import time`

Line 2: `start = time.time()`
  - Variable assignment or computation

Line 3: `rise_ratio_ask_20 = rise_ask(Ask1_20,timestamp_time_second)`
  - Variable assignment or computation

Line 4: `end = time.time()`
  - Variable assignment or computation

Line 5: `print "Total time = %f"%(end - start)`
  - Variable assignment or computation

**Cell Outputs**:
- Output type: stream

---

### Cell 56

**Type**: Code Cell

**Purpose**: 
This cell imports necessary libraries and dependencies for the notebook.

**Imported Modules**:
- `time`: Used for specialized functionality

**Source Code**:
```python
import time 
start = time.time()
rise_ratio_bid_20 = rise_bid(Bid1_20,timestamp_time_second)
end = time.time()  
print "Total time = %f"%(end - start) 
```

**Detailed Explanation**:

Line 1: `import time`

Line 2: `start = time.time()`
  - Variable assignment or computation

Line 3: `rise_ratio_bid_20 = rise_bid(Bid1_20,timestamp_time_second)`
  - Variable assignment or computation

Line 4: `end = time.time()`
  - Variable assignment or computation

Line 5: `print "Total time = %f"%(end - start)`
  - Variable assignment or computation

**Cell Outputs**:
- Output type: stream

---

### Cell 57

**Type**: Code Cell

**Purpose**: 
This cell executes code logic.

**Source Code**:
```python
close_price = 6655
weight1 = 0.50
weight2 = 0.30
weight3 = 0.20
```

**Detailed Explanation**:

Line 1: `close_price = 6655`
  - Variable assignment or computation

Line 2: `weight1 = 0.50`
  - Variable assignment or computation

Line 3: `weight2 = 0.30`
  - Variable assignment or computation

Line 4: `weight3 = 0.20`
  - Variable assignment or computation

---

### Cell 58

**Type**: Markdown Cell

**Content**:

### Day 1/21

---

### Cell 59

**Type**: Code Cell

**Purpose**: 
This cell executes code logic.

**Source Code**:
```python
data_book = order_book(1,21)
data_book_open = data_book[1236:351679+1] # 9:00 ~ 16:00
data_book_open = data_book_open.reset_index(drop = True)
timestamp_time = day_time(1,21)
timestamp_time_second = time_transform(timestamp_time)
```

**Detailed Explanation**:

Line 1: `data_book = order_book(1,21)`
  - Variable assignment or computation

Line 2: `data_book_open = data_book[1236:351679+1] # 9:00 ~ 16:00`
  - Variable assignment or computation

Line 3: `data_book_open = data_book_open.reset_index(drop = True)`
  - Variable assignment or computation

Line 4: `timestamp_time = day_time(1,21)`
  - Variable assignment or computation

Line 5: `timestamp_time_second = time_transform(timestamp_time)`
  - Variable assignment or computation

---

### Cell 60

**Type**: Code Cell

**Purpose**: 
This cell imports necessary libraries and dependencies for the notebook.

**Imported Modules**:
- `time`: Used for specialized functionality

**Source Code**:
```python
import time 
start = time.time()
Bid1_21,Bid1_Quantity_21,Bid2_21,Bid2_Quantity_21,Bid3_21,Bid3_Quantity_21,Ask1_21,Ask1_Quantity_21,Ask2_21,Ask2_Quantity_21,Ask3_21,Ask3_Quantity_21 = bid123_ask123_Q(data_book_open)
end = time.time()  
print "Total time = %f"%(end - start)
```

**Detailed Explanation**:

Line 1: `import time`

Line 2: `start = time.time()`
  - Variable assignment or computation

Line 3: `Bid1_21,Bid1_Quantity_21,Bid2_21,Bid2_Quantity_21,Bid3_21,Bi...`
  - Variable assignment or computation

Line 4: `end = time.time()`
  - Variable assignment or computation

Line 5: `print "Total time = %f"%(end - start)`
  - Variable assignment or computation

**Cell Outputs**:
- Output type: stream

---

### Cell 61

**Type**: Code Cell

**Purpose**: 
This cell imports necessary libraries and dependencies for the notebook.

**Imported Modules**:
- `time`: Used for specialized functionality

**Source Code**:
```python
import time 
start = time.time()
rise_ratio_ask_21 = rise_ask(Ask1_21,timestamp_time_second)
end = time.time()  
print "Total time = %f"%(end - start) 
```

**Detailed Explanation**:

Line 1: `import time`

Line 2: `start = time.time()`
  - Variable assignment or computation

Line 3: `rise_ratio_ask_21 = rise_ask(Ask1_21,timestamp_time_second)`
  - Variable assignment or computation

Line 4: `end = time.time()`
  - Variable assignment or computation

Line 5: `print "Total time = %f"%(end - start)`
  - Variable assignment or computation

**Cell Outputs**:
- Output type: stream

---

### Cell 62

**Type**: Code Cell

**Purpose**: 
This cell imports necessary libraries and dependencies for the notebook.

**Imported Modules**:
- `time`: Used for specialized functionality

**Source Code**:
```python
import time 
start = time.time()
rise_ratio_bid_21 = rise_bid(Bid1_21,timestamp_time_second)
end = time.time()  
print "Total time = %f"%(end - start) 
```

**Detailed Explanation**:

Line 1: `import time`

Line 2: `start = time.time()`
  - Variable assignment or computation

Line 3: `rise_ratio_bid_21 = rise_bid(Bid1_21,timestamp_time_second)`
  - Variable assignment or computation

Line 4: `end = time.time()`
  - Variable assignment or computation

Line 5: `print "Total time = %f"%(end - start)`
  - Variable assignment or computation

**Cell Outputs**:
- Output type: stream

---

### Cell 63

**Type**: Code Cell

**Purpose**: 
This cell executes code logic.

**Source Code**:
```python
close_price = 6710
weight1 = 0.50
weight2 = 0.30
weight3 = 0.20
```

**Detailed Explanation**:

Line 1: `close_price = 6710`
  - Variable assignment or computation

Line 2: `weight1 = 0.50`
  - Variable assignment or computation

Line 3: `weight2 = 0.30`
  - Variable assignment or computation

Line 4: `weight3 = 0.20`
  - Variable assignment or computation

---

### Cell 64

**Type**: Markdown Cell

**Content**:

### Day 1/22

---

### Cell 65

**Type**: Code Cell

**Purpose**: 
This cell executes code logic.

**Source Code**:
```python
data_book = order_book(1,22)
data_book_open = data_book[1304:368779+1] # 9:00 ~ 16:00
data_book_open = data_book_open.reset_index(drop = True)
timestamp_time = day_time(1,22)
timestamp_time_second = time_transform(timestamp_time)
```

**Detailed Explanation**:

Line 1: `data_book = order_book(1,22)`
  - Variable assignment or computation

Line 2: `data_book_open = data_book[1304:368779+1] # 9:00 ~ 16:00`
  - Variable assignment or computation

Line 3: `data_book_open = data_book_open.reset_index(drop = True)`
  - Variable assignment or computation

Line 4: `timestamp_time = day_time(1,22)`
  - Variable assignment or computation

Line 5: `timestamp_time_second = time_transform(timestamp_time)`
  - Variable assignment or computation

---

### Cell 66

**Type**: Code Cell

**Purpose**: 
This cell imports necessary libraries and dependencies for the notebook.

**Imported Modules**:
- `time`: Used for specialized functionality

**Source Code**:
```python
import time 
start = time.time()
Bid1_22,Bid1_Quantity_22,Bid2_22,Bid2_Quantity_22,Bid3_22,Bid3_Quantity_22,Ask1_22,Ask1_Quantity_22,Ask2_22,Ask2_Quantity_22,Ask3_22,Ask3_Quantity_22 = bid123_ask123_Q(data_book_open)
end = time.time()  
print "Total time = %f"%(end - start)
```

**Detailed Explanation**:

Line 1: `import time`

Line 2: `start = time.time()`
  - Variable assignment or computation

Line 3: `Bid1_22,Bid1_Quantity_22,Bid2_22,Bid2_Quantity_22,Bid3_22,Bi...`
  - Variable assignment or computation

Line 4: `end = time.time()`
  - Variable assignment or computation

Line 5: `print "Total time = %f"%(end - start)`
  - Variable assignment or computation

**Cell Outputs**:
- Output type: stream

---

### Cell 67

**Type**: Code Cell

**Purpose**: 
This cell imports necessary libraries and dependencies for the notebook.

**Imported Modules**:
- `time`: Used for specialized functionality

**Source Code**:
```python
import time 
start = time.time()
rise_ratio_ask_22 = rise_ask(Ask1_22,timestamp_time_second)
end = time.time()  
print "Total time = %f"%(end - start) 
```

**Detailed Explanation**:

Line 1: `import time`

Line 2: `start = time.time()`
  - Variable assignment or computation

Line 3: `rise_ratio_ask_22 = rise_ask(Ask1_22,timestamp_time_second)`
  - Variable assignment or computation

Line 4: `end = time.time()`
  - Variable assignment or computation

Line 5: `print "Total time = %f"%(end - start)`
  - Variable assignment or computation

**Cell Outputs**:
- Output type: stream

---

### Cell 68

**Type**: Code Cell

**Purpose**: 
This cell imports necessary libraries and dependencies for the notebook.

**Imported Modules**:
- `time`: Used for specialized functionality

**Source Code**:
```python
import time 
start = time.time()
rise_ratio_bid_22 = rise_bid(Bid1_22,timestamp_time_second)
end = time.time()  
print "Total time = %f"%(end - start) 
```

**Detailed Explanation**:

Line 1: `import time`

Line 2: `start = time.time()`
  - Variable assignment or computation

Line 3: `rise_ratio_bid_22 = rise_bid(Bid1_22,timestamp_time_second)`
  - Variable assignment or computation

Line 4: `end = time.time()`
  - Variable assignment or computation

Line 5: `print "Total time = %f"%(end - start)`
  - Variable assignment or computation

**Cell Outputs**:
- Output type: stream

---

### Cell 69

**Type**: Code Cell

**Purpose**: 
This cell executes code logic.

**Source Code**:
```python
close_price = 6870
weight1 = 0.50
weight2 = 0.30
weight3 = 0.20
```

**Detailed Explanation**:

Line 1: `close_price = 6870`
  - Variable assignment or computation

Line 2: `weight1 = 0.50`
  - Variable assignment or computation

Line 3: `weight2 = 0.30`
  - Variable assignment or computation

Line 4: `weight3 = 0.20`
  - Variable assignment or computation

---

### Cell 70

**Type**: Code Cell

**Purpose**: 
This cell executes code logic.

**Source Code**:
```python

```

**Detailed Explanation**:

---

### Cell 71

**Type**: Markdown Cell

**Content**:

### Day 1/24

---

### Cell 72

**Type**: Code Cell

**Purpose**: 
This cell executes code logic.

**Source Code**:
```python
data_book = order_book(1,24)
data_book_open = data_book[920:331143 + 1] # 9:00 ~ 16:00
data_book_open = data_book_open.reset_index(drop = True)
timestamp_time = day_time(1,24)
timestamp_time_second = time_transform(timestamp_time)
```

**Detailed Explanation**:

Line 1: `data_book = order_book(1,24)`
  - Variable assignment or computation

Line 2: `data_book_open = data_book[920:331143 + 1] # 9:00 ~ 16:00`
  - Variable assignment or computation

Line 3: `data_book_open = data_book_open.reset_index(drop = True)`
  - Variable assignment or computation

Line 4: `timestamp_time = day_time(1,24)`
  - Variable assignment or computation

Line 5: `timestamp_time_second = time_transform(timestamp_time)`
  - Variable assignment or computation

---

### Cell 73

**Type**: Code Cell

**Purpose**: 
This cell imports necessary libraries and dependencies for the notebook.

**Imported Modules**:
- `time`: Used for specialized functionality

**Source Code**:
```python
import time 
start = time.time()
Bid1_24,Bid1_Quantity_24,Bid2_24,Bid2_Quantity_24,Bid3_24,Bid3_Quantity_24,Ask1_24,Ask1_Quantity_24,Ask2_24,Ask2_Quantity_24,Ask3_24,Ask3_Quantity_24 = bid123_ask123_Q(data_book_open)
end = time.time()  
print "Total time = %f"%(end - start)
```

**Detailed Explanation**:

Line 1: `import time`

Line 2: `start = time.time()`
  - Variable assignment or computation

Line 3: `Bid1_24,Bid1_Quantity_24,Bid2_24,Bid2_Quantity_24,Bid3_24,Bi...`
  - Variable assignment or computation

Line 4: `end = time.time()`
  - Variable assignment or computation

Line 5: `print "Total time = %f"%(end - start)`
  - Variable assignment or computation

**Cell Outputs**:
- Output type: stream

---

### Cell 74

**Type**: Code Cell

**Purpose**: 
This cell imports necessary libraries and dependencies for the notebook.

**Imported Modules**:
- `time`: Used for specialized functionality

**Source Code**:
```python
import time 
start = time.time()
rise_ratio_ask_24 = rise_ask(Ask1_24,timestamp_time_second)
end = time.time()  
print "Total time = %f"%(end - start) 
```

**Detailed Explanation**:

Line 1: `import time`

Line 2: `start = time.time()`
  - Variable assignment or computation

Line 3: `rise_ratio_ask_24 = rise_ask(Ask1_24,timestamp_time_second)`
  - Variable assignment or computation

Line 4: `end = time.time()`
  - Variable assignment or computation

Line 5: `print "Total time = %f"%(end - start)`
  - Variable assignment or computation

**Cell Outputs**:
- Output type: stream

---

### Cell 75

**Type**: Code Cell

**Purpose**: 
This cell imports necessary libraries and dependencies for the notebook.

**Imported Modules**:
- `time`: Used for specialized functionality

**Source Code**:
```python
import time 
start = time.time()
rise_ratio_bid_24 = rise_bid(Bid1_24,timestamp_time_second)
end = time.time()  
print "Total time = %f"%(end - start) 
```

**Detailed Explanation**:

Line 1: `import time`

Line 2: `start = time.time()`
  - Variable assignment or computation

Line 3: `rise_ratio_bid_24 = rise_bid(Bid1_24,timestamp_time_second)`
  - Variable assignment or computation

Line 4: `end = time.time()`
  - Variable assignment or computation

Line 5: `print "Total time = %f"%(end - start)`
  - Variable assignment or computation

**Cell Outputs**:
- Output type: stream

---

### Cell 76

**Type**: Code Cell

**Purpose**: 
This cell executes code logic.

**Source Code**:
```python
close_price = 6815
weight1 = 0.50
weight2 = 0.30
weight3 = 0.20
```

**Detailed Explanation**:

Line 1: `close_price = 6815`
  - Variable assignment or computation

Line 2: `weight1 = 0.50`
  - Variable assignment or computation

Line 3: `weight2 = 0.30`
  - Variable assignment or computation

Line 4: `weight3 = 0.20`
  - Variable assignment or computation

---

### Cell 77

**Type**: Code Cell

**Purpose**: 
This cell executes code logic.

**Source Code**:
```python

```

**Detailed Explanation**:

---

### Cell 78

**Type**: Markdown Cell

**Content**:

### Day 1/27

---

### Cell 79

**Type**: Code Cell

**Purpose**: 
This cell executes code logic.

**Source Code**:
```python
data_book = order_book(1,27)
data_book_open = data_book[1112 : 266575 + 1] # 9:00 ~ 16:00
data_book_open = data_book_open.reset_index(drop = True)
timestamp_time = day_time(1,27)
timestamp_time_second = time_transform(timestamp_time)
```

**Detailed Explanation**:

Line 1: `data_book = order_book(1,27)`
  - Variable assignment or computation

Line 2: `data_book_open = data_book[1112 : 266575 + 1] # 9:00 ~ 16:00`
  - Variable assignment or computation

Line 3: `data_book_open = data_book_open.reset_index(drop = True)`
  - Variable assignment or computation

Line 4: `timestamp_time = day_time(1,27)`
  - Variable assignment or computation

Line 5: `timestamp_time_second = time_transform(timestamp_time)`
  - Variable assignment or computation

---

### Cell 80

**Type**: Code Cell

**Purpose**: 
This cell imports necessary libraries and dependencies for the notebook.

**Imported Modules**:
- `time`: Used for specialized functionality

**Source Code**:
```python
import time 
start = time.time()
Bid1_27,Bid1_Quantity_27,Bid2_27,Bid2_Quantity_27,Bid3_27,Bid3_Quantity_27,Ask1_27,Ask1_Quantity_27,Ask2_27,Ask2_Quantity_27,Ask3_27,Ask3_Quantity_27 = bid123_ask123_Q(data_book_open)
end = time.time()  
print "Total time = %f"%(end - start)
```

**Detailed Explanation**:

Line 1: `import time`

Line 2: `start = time.time()`
  - Variable assignment or computation

Line 3: `Bid1_27,Bid1_Quantity_27,Bid2_27,Bid2_Quantity_27,Bid3_27,Bi...`
  - Variable assignment or computation

Line 4: `end = time.time()`
  - Variable assignment or computation

Line 5: `print "Total time = %f"%(end - start)`
  - Variable assignment or computation

**Cell Outputs**:
- Output type: stream

---

### Cell 81

**Type**: Code Cell

**Purpose**: 
This cell imports necessary libraries and dependencies for the notebook.

**Imported Modules**:
- `time`: Used for specialized functionality

**Source Code**:
```python
import time 
start = time.time()
rise_ratio_ask_27 = rise_ask(Ask1_27,timestamp_time_second)
end = time.time()  
print "Total time = %f"%(end - start) 
```

**Detailed Explanation**:

Line 1: `import time`

Line 2: `start = time.time()`
  - Variable assignment or computation

Line 3: `rise_ratio_ask_27 = rise_ask(Ask1_27,timestamp_time_second)`
  - Variable assignment or computation

Line 4: `end = time.time()`
  - Variable assignment or computation

Line 5: `print "Total time = %f"%(end - start)`
  - Variable assignment or computation

**Cell Outputs**:
- Output type: stream

---

### Cell 82

**Type**: Code Cell

**Purpose**: 
This cell imports necessary libraries and dependencies for the notebook.

**Imported Modules**:
- `time`: Used for specialized functionality

**Source Code**:
```python
import time 
start = time.time()
rise_ratio_bid_27 = rise_bid(Bid1_27,timestamp_time_second)
end = time.time()  
print "Total time = %f"%(end - start) 
```

**Detailed Explanation**:

Line 1: `import time`

Line 2: `start = time.time()`
  - Variable assignment or computation

Line 3: `rise_ratio_bid_27 = rise_bid(Bid1_27,timestamp_time_second)`
  - Variable assignment or computation

Line 4: `end = time.time()`
  - Variable assignment or computation

Line 5: `print "Total time = %f"%(end - start)`
  - Variable assignment or computation

**Cell Outputs**:
- Output type: stream

---

### Cell 83

**Type**: Code Cell

**Purpose**: 
This cell executes code logic.

**Source Code**:
```python
close_price = 6710
weight1 = 0.50
weight2 = 0.30
weight3 = 0.20
```

**Detailed Explanation**:

Line 1: `close_price = 6710`
  - Variable assignment or computation

Line 2: `weight1 = 0.50`
  - Variable assignment or computation

Line 3: `weight2 = 0.30`
  - Variable assignment or computation

Line 4: `weight3 = 0.20`
  - Variable assignment or computation

---

### Cell 84

**Type**: Code Cell

**Purpose**: 
This cell executes code logic.

**Source Code**:
```python

```

**Detailed Explanation**:

---

### Cell 85

**Type**: Markdown Cell

**Content**:

### Day 1/28

---

### Cell 86

**Type**: Code Cell

**Purpose**: 
This cell executes code logic.

**Source Code**:
```python
data_book = order_book(1,28)
data_book_open = data_book[213*4-3 : 67229*4 + 1] # 9:00 ~ 16:00
data_book_open = data_book_open.reset_index(drop = True)
timestamp_time = day_time(1,28)
timestamp_time_second = time_transform(timestamp_time)
```

**Detailed Explanation**:

Line 1: `data_book = order_book(1,28)`
  - Variable assignment or computation

Line 2: `data_book_open = data_book[213*4-3 : 67229*4 + 1] # 9:00 ~ 1...`
  - Variable assignment or computation

Line 3: `data_book_open = data_book_open.reset_index(drop = True)`
  - Variable assignment or computation

Line 4: `timestamp_time = day_time(1,28)`
  - Variable assignment or computation

Line 5: `timestamp_time_second = time_transform(timestamp_time)`
  - Variable assignment or computation

---

### Cell 87

**Type**: Code Cell

**Purpose**: 
This cell imports necessary libraries and dependencies for the notebook.

**Imported Modules**:
- `time`: Used for specialized functionality

**Source Code**:
```python
import time 
start = time.time()
Bid1_28,Bid1_Quantity_28,Bid2_28,Bid2_Quantity_28,Bid3_28,Bid3_Quantity_28,Ask1_28,Ask1_Quantity_28,Ask2_28,Ask2_Quantity_28,Ask3_28,Ask3_Quantity_28 = bid123_ask123_Q(data_book_open)
end = time.time()  
print "Total time = %f"%(end - start)
```

**Detailed Explanation**:

Line 1: `import time`

Line 2: `start = time.time()`
  - Variable assignment or computation

Line 3: `Bid1_28,Bid1_Quantity_28,Bid2_28,Bid2_Quantity_28,Bid3_28,Bi...`
  - Variable assignment or computation

Line 4: `end = time.time()`
  - Variable assignment or computation

Line 5: `print "Total time = %f"%(end - start)`
  - Variable assignment or computation

**Cell Outputs**:
- Output type: stream

---

### Cell 88

**Type**: Code Cell

**Purpose**: 
This cell imports necessary libraries and dependencies for the notebook.

**Imported Modules**:
- `time`: Used for specialized functionality

**Source Code**:
```python
import time 
start = time.time()
rise_ratio_ask_28 = rise_ask(Ask1_28,timestamp_time_second)
end = time.time()  
print "Total time = %f"%(end - start) 
```

**Detailed Explanation**:

Line 1: `import time`

Line 2: `start = time.time()`
  - Variable assignment or computation

Line 3: `rise_ratio_ask_28 = rise_ask(Ask1_28,timestamp_time_second)`
  - Variable assignment or computation

Line 4: `end = time.time()`
  - Variable assignment or computation

Line 5: `print "Total time = %f"%(end - start)`
  - Variable assignment or computation

**Cell Outputs**:
- Output type: stream

---

### Cell 89

**Type**: Code Cell

**Purpose**: 
This cell imports necessary libraries and dependencies for the notebook.

**Imported Modules**:
- `time`: Used for specialized functionality

**Source Code**:
```python
import time 
start = time.time()
rise_ratio_bid_28 = rise_bid(Bid1_28,timestamp_time_second)
end = time.time()  
print "Total time = %f"%(end - start) 
```

**Detailed Explanation**:

Line 1: `import time`

Line 2: `start = time.time()`
  - Variable assignment or computation

Line 3: `rise_ratio_bid_28 = rise_bid(Bid1_28,timestamp_time_second)`
  - Variable assignment or computation

Line 4: `end = time.time()`
  - Variable assignment or computation

Line 5: `print "Total time = %f"%(end - start)`
  - Variable assignment or computation

**Cell Outputs**:
- Output type: stream

---

### Cell 90

**Type**: Code Cell

**Purpose**: 
This cell executes code logic.

**Source Code**:
```python
close_price = 6750
weight1 = 0.50
weight2 = 0.30
weight3 = 0.20
```

**Detailed Explanation**:

Line 1: `close_price = 6750`
  - Variable assignment or computation

Line 2: `weight1 = 0.50`
  - Variable assignment or computation

Line 3: `weight2 = 0.30`
  - Variable assignment or computation

Line 4: `weight3 = 0.20`
  - Variable assignment or computation

---

### Cell 91

**Type**: Code Cell

**Purpose**: 
This cell executes code logic.

**Source Code**:
```python

```

**Detailed Explanation**:

---

### Cell 92

**Type**: Markdown Cell

**Content**:

### Day 1/29

---

### Cell 93

**Type**: Code Cell

**Purpose**: 
This cell executes code logic.

**Source Code**:
```python
data_book = order_book(1,29)
data_book_open = data_book[602:128801 + 1] # 9:00 ~ 16:00
data_book_open = data_book_open.reset_index(drop = True)
timestamp_time = day_time(1,29)
timestamp_time_second = time_transform(timestamp_time)
```

**Detailed Explanation**:

Line 1: `data_book = order_book(1,29)`
  - Variable assignment or computation

Line 2: `data_book_open = data_book[602:128801 + 1] # 9:00 ~ 16:00`
  - Variable assignment or computation

Line 3: `data_book_open = data_book_open.reset_index(drop = True)`
  - Variable assignment or computation

Line 4: `timestamp_time = day_time(1,29)`
  - Variable assignment or computation

Line 5: `timestamp_time_second = time_transform(timestamp_time)`
  - Variable assignment or computation

---

### Cell 94

**Type**: Code Cell

**Purpose**: 
This cell imports necessary libraries and dependencies for the notebook.

**Imported Modules**:
- `time`: Used for specialized functionality

**Source Code**:
```python
import time 
start = time.time()
Bid1_29,Bid1_Quantity_29,Bid2_29,Bid2_Quantity_29,Bid3_29,Bid3_Quantity_29,Ask1_29,Ask1_Quantity_29,Ask2_29,Ask2_Quantity_29,Ask3_29,Ask3_Quantity_29 = bid123_ask123_Q(data_book_open)
end = time.time()  
print "Total time = %f"%(end - start)
```

**Detailed Explanation**:

Line 1: `import time`

Line 2: `start = time.time()`
  - Variable assignment or computation

Line 3: `Bid1_29,Bid1_Quantity_29,Bid2_29,Bid2_Quantity_29,Bid3_29,Bi...`
  - Variable assignment or computation

Line 4: `end = time.time()`
  - Variable assignment or computation

Line 5: `print "Total time = %f"%(end - start)`
  - Variable assignment or computation

**Cell Outputs**:
- Output type: stream

---

### Cell 95

**Type**: Code Cell

**Purpose**: 
This cell imports necessary libraries and dependencies for the notebook.

**Imported Modules**:
- `time`: Used for specialized functionality

**Source Code**:
```python
import time 
start = time.time()
rise_ratio_ask_29 = rise_ask(Ask1_29,timestamp_time_second)
end = time.time()  
print "Total time = %f"%(end - start) 
```

**Detailed Explanation**:

Line 1: `import time`

Line 2: `start = time.time()`
  - Variable assignment or computation

Line 3: `rise_ratio_ask_29 = rise_ask(Ask1_29,timestamp_time_second)`
  - Variable assignment or computation

Line 4: `end = time.time()`
  - Variable assignment or computation

Line 5: `print "Total time = %f"%(end - start)`
  - Variable assignment or computation

**Cell Outputs**:
- Output type: stream

---

### Cell 96

**Type**: Code Cell

**Purpose**: 
This cell imports necessary libraries and dependencies for the notebook.

**Imported Modules**:
- `time`: Used for specialized functionality

**Source Code**:
```python
import time 
start = time.time()
rise_ratio_bid_29 = rise_bid(Bid1_29,timestamp_time_second)
end = time.time()  
print "Total time = %f"%(end - start) 
```

**Detailed Explanation**:

Line 1: `import time`

Line 2: `start = time.time()`
  - Variable assignment or computation

Line 3: `rise_ratio_bid_29 = rise_bid(Bid1_29,timestamp_time_second)`
  - Variable assignment or computation

Line 4: `end = time.time()`
  - Variable assignment or computation

Line 5: `print "Total time = %f"%(end - start)`
  - Variable assignment or computation

**Cell Outputs**:
- Output type: stream

---

### Cell 97

**Type**: Code Cell

**Purpose**: 
This cell executes code logic.

**Source Code**:
```python
close_price = 6775
weight1 = 0.50
weight2 = 0.30
weight3 = 0.20
```

**Detailed Explanation**:

Line 1: `close_price = 6775`
  - Variable assignment or computation

Line 2: `weight1 = 0.50`
  - Variable assignment or computation

Line 3: `weight2 = 0.30`
  - Variable assignment or computation

Line 4: `weight3 = 0.20`
  - Variable assignment or computation

---

### Cell 98

**Type**: Code Cell

**Purpose**: 
This cell executes code logic.

**Source Code**:
```python
Bid1_Quantity = Bid1_Quantity_16 + Bid1_Quantity_17 + Bid1_Quantity_20 \
              + Bid1_Quantity_21 + Bid1_Quantity_22 + Bid1_Quantity_24 + Bid1_Quantity_27\
              + Bid1_Quantity_28 + Bid1_Quantity_29
```

**Detailed Explanation**:

Line 1: `Bid1_Quantity = Bid1_Quantity_16 + Bid1_Quantity_17 + Bid1_Q...`
  - Variable assignment or computation

Line 2: `+ Bid1_Quantity_21 + Bid1_Quantity_22 + Bid1_Quantity_24 + B...`

Line 3: `+ Bid1_Quantity_28 + Bid1_Quantity_29`

---

### Cell 99

**Type**: Code Cell

**Purpose**: 
This cell executes code logic.

**Source Code**:
```python
Bid2_Quantity = Bid2_Quantity_16 + Bid2_Quantity_17 + Bid2_Quantity_20 \
              + Bid2_Quantity_21 + Bid2_Quantity_22 + Bid2_Quantity_24 + Bid2_Quantity_27\
              + Bid2_Quantity_28 + Bid2_Quantity_29
```

**Detailed Explanation**:

Line 1: `Bid2_Quantity = Bid2_Quantity_16 + Bid2_Quantity_17 + Bid2_Q...`
  - Variable assignment or computation

Line 2: `+ Bid2_Quantity_21 + Bid2_Quantity_22 + Bid2_Quantity_24 + B...`

Line 3: `+ Bid2_Quantity_28 + Bid2_Quantity_29`

---

### Cell 100

**Type**: Code Cell

**Purpose**: 
This cell executes code logic.

**Source Code**:
```python
Bid3_Quantity = Bid3_Quantity_16 + Bid3_Quantity_17 + Bid3_Quantity_20 \
              + Bid3_Quantity_21 + Bid3_Quantity_22 + Bid3_Quantity_24 + Bid3_Quantity_27\
              + Bid3_Quantity_28 + Bid3_Quantity_29
```

**Detailed Explanation**:

Line 1: `Bid3_Quantity = Bid3_Quantity_16 + Bid3_Quantity_17 + Bid3_Q...`
  - Variable assignment or computation

Line 2: `+ Bid3_Quantity_21 + Bid3_Quantity_22 + Bid3_Quantity_24 + B...`

Line 3: `+ Bid3_Quantity_28 + Bid3_Quantity_29`

---

### Cell 101

**Type**: Code Cell

**Purpose**: 
This cell executes code logic.

**Source Code**:
```python
#len(Bid3_Quantity)
```

**Detailed Explanation**:

---

### Cell 102

**Type**: Code Cell

**Purpose**: 
This cell executes code logic.

**Source Code**:
```python
Bid_weighted = array(Bid1_Quantity)*0.50 + array(Bid2_Quantity)*0.3 + array(Bid3_Quantity)*0.2
```

**Detailed Explanation**:

Line 1: `Bid_weighted = array(Bid1_Quantity)*0.50 + array(Bid2_Quanti...`
  - Variable assignment or computation

---

### Cell 103

**Type**: Code Cell

**Purpose**: 
This cell executes code logic.

**Source Code**:
```python
len(Bid_weighted)
```

**Detailed Explanation**:

Line 1: `len(Bid_weighted)`

**Cell Outputs**:
- Output type: execute_result

---

### Cell 104

**Type**: Code Cell

**Purpose**: 
This cell executes code logic.

**Source Code**:
```python
Ask1_Quantity = Ask1_Quantity_16 + Ask1_Quantity_17 + Ask1_Quantity_20 \
              + Ask1_Quantity_21 + Ask1_Quantity_22 + Ask1_Quantity_24 + Ask1_Quantity_27\
              + Ask1_Quantity_28 + Ask1_Quantity_29
```

**Detailed Explanation**:

Line 1: `Ask1_Quantity = Ask1_Quantity_16 + Ask1_Quantity_17 + Ask1_Q...`
  - Variable assignment or computation

Line 2: `+ Ask1_Quantity_21 + Ask1_Quantity_22 + Ask1_Quantity_24 + A...`

Line 3: `+ Ask1_Quantity_28 + Ask1_Quantity_29`

---

### Cell 105

**Type**: Code Cell

**Purpose**: 
This cell executes code logic.

**Source Code**:
```python
Ask2_Quantity = Ask2_Quantity_16 + Ask2_Quantity_17 + Ask2_Quantity_20 \
              + Ask2_Quantity_21 + Ask2_Quantity_22 + Ask2_Quantity_24 + Ask2_Quantity_27\
              + Ask2_Quantity_28 + Ask2_Quantity_29
```

**Detailed Explanation**:

Line 1: `Ask2_Quantity = Ask2_Quantity_16 + Ask2_Quantity_17 + Ask2_Q...`
  - Variable assignment or computation

Line 2: `+ Ask2_Quantity_21 + Ask2_Quantity_22 + Ask2_Quantity_24 + A...`

Line 3: `+ Ask2_Quantity_28 + Ask2_Quantity_29`

---

### Cell 106

**Type**: Code Cell

**Purpose**: 
This cell executes code logic.

**Source Code**:
```python
Ask3_Quantity = Ask3_Quantity_16 + Ask3_Quantity_17 + Ask3_Quantity_20 \
              + Ask3_Quantity_21 + Ask3_Quantity_22 + Ask3_Quantity_24 + Ask3_Quantity_27\
              + Ask3_Quantity_28 + Ask3_Quantity_29
```

**Detailed Explanation**:

Line 1: `Ask3_Quantity = Ask3_Quantity_16 + Ask3_Quantity_17 + Ask3_Q...`
  - Variable assignment or computation

Line 2: `+ Ask3_Quantity_21 + Ask3_Quantity_22 + Ask3_Quantity_24 + A...`

Line 3: `+ Ask3_Quantity_28 + Ask3_Quantity_29`

---

### Cell 107

**Type**: Code Cell

**Purpose**: 
This cell executes code logic.

**Source Code**:
```python
Ask_weighted = array(Ask1_Quantity)*0.50 + array(Ask2_Quantity)*0.3 + array(Ask3_Quantity)*0.2
```

**Detailed Explanation**:

Line 1: `Ask_weighted = array(Ask1_Quantity)*0.50 + array(Ask2_Quanti...`
  - Variable assignment or computation

---

### Cell 108

**Type**: Markdown Cell

**Content**:

### Draw the depth's distributions.

---

### Cell 109

**Type**: Code Cell

**Purpose**: 
This cell executes code logic.

**Source Code**:
```python
plt.figure(figsize = (15,15))
plt.subplot(321)
plt.grid()
plt.hist(Bid1_Quantity,bins = 700,label = 'Bid1 Quantity')
plt.xlabel("Quantity")
plt.ylabel("frequency")
plt.xlim(0,1000)
plt.legend(loc = 1)

plt.subplot(322)
plt.grid()
plt.hist(Bid2_Quantity,bins = 200,label = 'Bid2 Quantity')
plt.xlabel("Quantity")
plt.ylabel("frequency")
plt.xlim(0,1500)
plt.legend(loc = 1)

plt.subplot(323)
plt.grid()
plt.hist(Bid3_Quantity,bins = 200,label = 'Bid3 Quantity')
plt.xlabel("Quantity")
plt.ylabel("frequency")
plt.xlim(0,1500)
plt.legend(loc = 1)

plt.subplot(324)
plt.grid()
plt.hist(Bid_weighted,bins = 300,label = 'Bid weighted (50% 30% 20%) Quantity')
plt.xlabel("Quantity")
plt.ylabel("frequency")
plt.xlim(0,1500)
plt.legend(loc = 1)

```

**Detailed Explanation**:

Line 1: `plt.figure(figsize = (15,15))`
  - Variable assignment or computation

Line 2: `plt.subplot(321)`

Line 3: `plt.grid()`

Line 4: `plt.hist(Bid1_Quantity,bins = 700,label = 'Bid1 Quantity')`
  - Variable assignment or computation

Line 5: `plt.xlabel("Quantity")`

Line 6: `plt.ylabel("frequency")`

Line 7: `plt.xlim(0,1000)`

Line 8: `plt.legend(loc = 1)`
  - Variable assignment or computation

Line 10: `plt.subplot(322)`

Line 11: `plt.grid()`

Line 12: `plt.hist(Bid2_Quantity,bins = 200,label = 'Bid2 Quantity')`
  - Variable assignment or computation

Line 13: `plt.xlabel("Quantity")`

Line 14: `plt.ylabel("frequency")`

Line 15: `plt.xlim(0,1500)`

Line 16: `plt.legend(loc = 1)`
  - Variable assignment or computation

Line 18: `plt.subplot(323)`

Line 19: `plt.grid()`

Line 20: `plt.hist(Bid3_Quantity,bins = 200,label = 'Bid3 Quantity')`
  - Variable assignment or computation

... and 13 more lines

**Cell Outputs**:
- Output type: execute_result
- Output type: display_data

---

### Cell 110

**Type**: Code Cell

**Purpose**: 
This cell executes code logic.

**Source Code**:
```python
plt.figure(figsize = (15,15))
plt.subplot(321)
plt.grid()
plt.hist(Ask1_Quantity,bins = 900,label = 'Ask1 Quantity')
plt.xlabel("Quantity")
plt.ylabel("frequency")
plt.xlim(0,1000)
plt.legend(loc = 1)

plt.subplot(322)
plt.grid()
plt.hist(Ask2_Quantity,bins = 700,label = 'Ask2 Quantity')
plt.xlabel("Quantity")
plt.ylabel("frequency")
plt.xlim(0,1500)
plt.legend(loc = 1)

plt.subplot(323)
plt.grid()
plt.hist(Ask3_Quantity,bins = 150,label = 'Ask3 Quantity')
plt.xlabel("Quantity")
plt.ylabel("frequency")
plt.xlim(0,1500)
plt.legend(loc = 1)

plt.subplot(324)
plt.grid()
plt.hist(Ask_weighted,bins = 500,label = 'Ask weighted (50% 30% 20%) Quantity')
plt.xlabel("Quantity")
plt.ylabel("frequency")
plt.xlim(0,1500)
plt.legend(loc = 1)

```

**Detailed Explanation**:

Line 1: `plt.figure(figsize = (15,15))`
  - Variable assignment or computation

Line 2: `plt.subplot(321)`

Line 3: `plt.grid()`

Line 4: `plt.hist(Ask1_Quantity,bins = 900,label = 'Ask1 Quantity')`
  - Variable assignment or computation

Line 5: `plt.xlabel("Quantity")`

Line 6: `plt.ylabel("frequency")`

Line 7: `plt.xlim(0,1000)`

Line 8: `plt.legend(loc = 1)`
  - Variable assignment or computation

Line 10: `plt.subplot(322)`

Line 11: `plt.grid()`

Line 12: `plt.hist(Ask2_Quantity,bins = 700,label = 'Ask2 Quantity')`
  - Variable assignment or computation

Line 13: `plt.xlabel("Quantity")`

Line 14: `plt.ylabel("frequency")`

Line 15: `plt.xlim(0,1500)`

Line 16: `plt.legend(loc = 1)`
  - Variable assignment or computation

Line 18: `plt.subplot(323)`

Line 19: `plt.grid()`

Line 20: `plt.hist(Ask3_Quantity,bins = 150,label = 'Ask3 Quantity')`
  - Variable assignment or computation

... and 13 more lines

**Cell Outputs**:
- Output type: execute_result
- Output type: display_data

---

### Cell 111

**Type**: Code Cell

**Purpose**: 
This cell executes code logic.

**Source Code**:
```python

```

**Detailed Explanation**:

---

### Cell 112

**Type**: Code Cell

**Purpose**: 
This cell executes code logic.

**Source Code**:
```python
divid_weighted = array(Bid_weighted) / array(Ask_weighted)
```

**Detailed Explanation**:

Line 1: `divid_weighted = array(Bid_weighted) / array(Ask_weighted)`
  - Variable assignment or computation

---

### Cell 113

**Type**: Code Cell

**Purpose**: 
This cell executes code logic.

**Source Code**:
```python
len(divid_weighted)
```

**Detailed Explanation**:

Line 1: `len(divid_weighted)`

**Cell Outputs**:
- Output type: execute_result

---

### Cell 114

**Type**: Code Cell

**Purpose**: 
This cell executes code logic.

**Source Code**:
```python
plt.figure(figsize = (7.5,5))
plt.grid()
plt.hist(divid_weighted,bins = 2000,label = 'Bid Quantity/Ask Quantity')
plt.xlabel("divid")
plt.ylabel("frequency")
plt.xlim(0,4)
plt.axvline(x = 0.7 , color = 'r',linestyle = '-',label = 0.7, linewidth = 2)
plt.axvline(x = 0.9 , color = 'm',linestyle = '-',label = 0.9, linewidth = 2)
plt.axvline(x = 1.1 , color = 'y',linestyle = '-',label = 1.1, linewidth = 2)
plt.axvline(x = 1.3 , color = 'g',linestyle = '-',label = 1.3, linewidth = 2)
plt.legend(loc = 1)
```

**Detailed Explanation**:

Line 1: `plt.figure(figsize = (7.5,5))`
  - Variable assignment or computation

Line 2: `plt.grid()`

Line 3: `plt.hist(divid_weighted,bins = 2000,label = 'Bid Quantity/As...`
  - Variable assignment or computation

Line 4: `plt.xlabel("divid")`

Line 5: `plt.ylabel("frequency")`

Line 6: `plt.xlim(0,4)`

Line 7: `plt.axvline(x = 0.7 , color = 'r',linestyle = '-',label = 0....`
  - Variable assignment or computation

Line 8: `plt.axvline(x = 0.9 , color = 'm',linestyle = '-',label = 0....`
  - Variable assignment or computation

Line 9: `plt.axvline(x = 1.1 , color = 'y',linestyle = '-',label = 1....`
  - Variable assignment or computation

Line 10: `plt.axvline(x = 1.3 , color = 'g',linestyle = '-',label = 1....`
  - Variable assignment or computation

Line 11: `plt.legend(loc = 1)`
  - Variable assignment or computation

**Cell Outputs**:
- Output type: execute_result
- Output type: display_data

---

### Cell 115

**Type**: Code Cell

**Purpose**: 
This cell executes code logic.

**Source Code**:
```python
Ask1 = Ask1_16 + Ask1_17 + Ask1_20 + Ask1_21 + Ask1_22 + Ask1_24 + Ask1_27 + Ask1_28 + Ask1_29
Bid1 = Bid1_16 + Bid1_17 + Bid1_20 + Bid1_21 + Bid1_22 + Bid1_24 + Bid1_27 + Bid1_28 + Bid1_29
```

**Detailed Explanation**:

Line 1: `Ask1 = Ask1_16 + Ask1_17 + Ask1_20 + Ask1_21 + Ask1_22 + Ask...`
  - Variable assignment or computation

Line 2: `Bid1 = Bid1_16 + Bid1_17 + Bid1_20 + Bid1_21 + Bid1_22 + Bid...`
  - Variable assignment or computation

---

### Cell 116

**Type**: Code Cell

**Purpose**: 
This cell executes code logic.

**Source Code**:
```python
Bas = array(Ask1)/5.0 - array(Bid1)/5.0
```

**Detailed Explanation**:

Line 1: `Bas = array(Ask1)/5.0 - array(Bid1)/5.0`
  - Variable assignment or computation

---

### Cell 117

**Type**: Code Cell

**Purpose**: 
This cell executes code logic.

**Source Code**:
```python
plt.figure(figsize = (7.5,5))
plt.grid()
hist(Bas,label = 'Bid Ask Spread')
plt.xlabel("spread")
plt.ylabel("frequency")
plt.xlim(0,4)
plt.legend(loc = 1)
```

**Detailed Explanation**:

Line 1: `plt.figure(figsize = (7.5,5))`
  - Variable assignment or computation

Line 2: `plt.grid()`

Line 3: `hist(Bas,label = 'Bid Ask Spread')`
  - Variable assignment or computation

Line 4: `plt.xlabel("spread")`

Line 5: `plt.ylabel("frequency")`

Line 6: `plt.xlim(0,4)`

Line 7: `plt.legend(loc = 1)`
  - Variable assignment or computation

**Cell Outputs**:
- Output type: execute_result
- Output type: display_data

---

### Cell 118

**Type**: Markdown Cell

**Content**:

### Draw the rise ratio distributions.

---

### Cell 119

**Type**: Code Cell

**Purpose**: 
This cell executes code logic.

**Source Code**:
```python
rise_ratio_ask = rise_ratio_ask_16 + rise_ratio_ask_17 + rise_ratio_ask_20 + rise_ratio_ask_21 + rise_ratio_ask_22 + rise_ratio_ask_24 + rise_ratio_ask_27 + rise_ratio_ask_28 + rise_ratio_ask_29
```

**Detailed Explanation**:

Line 1: `rise_ratio_ask = rise_ratio_ask_16 + rise_ratio_ask_17 + ris...`
  - Variable assignment or computation

---

### Cell 120

**Type**: Code Cell

**Purpose**: 
This cell executes code logic.

**Source Code**:
```python
plt.figure(figsize = (7.5,5))
plt.grid()
hist(rise_ratio_ask,bins = 90)
plt.title("Ask1 Rise Ratio")
plt.xlabel("Rise Ratio")
plt.ylabel("frequency")
plt.axvline(x = -0.4 , color = 'r',linestyle = '-',label = -0.4, linewidth = 2)
plt.axvline(x = -0.15 , color = 'm',linestyle = '-',label = -0.15, linewidth = 2)
plt.axvline(x = 0.15 , color = 'y',linestyle = '-',label = 0.15, linewidth = 2)
plt.axvline(x = 0.4 , color = 'g',linestyle = '-',label = 0.4, linewidth = 2)
plt.legend(loc = 1)
```

**Detailed Explanation**:

Line 1: `plt.figure(figsize = (7.5,5))`
  - Variable assignment or computation

Line 2: `plt.grid()`

Line 3: `hist(rise_ratio_ask,bins = 90)`
  - Variable assignment or computation

Line 4: `plt.title("Ask1 Rise Ratio")`

Line 5: `plt.xlabel("Rise Ratio")`

Line 6: `plt.ylabel("frequency")`

Line 7: `plt.axvline(x = -0.4 , color = 'r',linestyle = '-',label = -...`
  - Variable assignment or computation

Line 8: `plt.axvline(x = -0.15 , color = 'm',linestyle = '-',label = ...`
  - Variable assignment or computation

Line 9: `plt.axvline(x = 0.15 , color = 'y',linestyle = '-',label = 0...`
  - Variable assignment or computation

Line 10: `plt.axvline(x = 0.4 , color = 'g',linestyle = '-',label = 0....`
  - Variable assignment or computation

Line 11: `plt.legend(loc = 1)`
  - Variable assignment or computation

**Cell Outputs**:
- Output type: execute_result
- Output type: display_data

---

### Cell 121

**Type**: Code Cell

**Purpose**: 
This cell executes code logic.

**Source Code**:
```python
rise_ratio_bid = rise_ratio_bid_16 + rise_ratio_bid_17 + rise_ratio_bid_20 + rise_ratio_bid_21 + rise_ratio_bid_22 + rise_ratio_bid_24 + rise_ratio_bid_27 + rise_ratio_bid_28 + rise_ratio_bid_29
```

**Detailed Explanation**:

Line 1: `rise_ratio_bid = rise_ratio_bid_16 + rise_ratio_bid_17 + ris...`
  - Variable assignment or computation

---

### Cell 122

**Type**: Code Cell

**Purpose**: 
This cell executes code logic.

**Source Code**:
```python
plt.figure(figsize = (7.5,5))
plt.grid()
hist(rise_ratio_bid,bins = 90)
plt.title("Bid1 Rise Ratio")
plt.xlabel("Rise Ratio")
plt.ylabel("frequency")
plt.axvline(x = -0.4 , color = 'r',linestyle = '-',label = -0.4, linewidth = 2)
plt.axvline(x = -0.15 , color = 'm',linestyle = '-',label = -0.15, linewidth = 2)
plt.axvline(x = 0.15 , color = 'y',linestyle = '-',label = 0.15, linewidth = 2)
plt.axvline(x = 0.4 , color = 'g',linestyle = '-',label = 0.4, linewidth = 2)
plt.legend(loc = 1)
```

**Detailed Explanation**:

Line 1: `plt.figure(figsize = (7.5,5))`
  - Variable assignment or computation

Line 2: `plt.grid()`

Line 3: `hist(rise_ratio_bid,bins = 90)`
  - Variable assignment or computation

Line 4: `plt.title("Bid1 Rise Ratio")`

Line 5: `plt.xlabel("Rise Ratio")`

Line 6: `plt.ylabel("frequency")`

Line 7: `plt.axvline(x = -0.4 , color = 'r',linestyle = '-',label = -...`
  - Variable assignment or computation

Line 8: `plt.axvline(x = -0.15 , color = 'm',linestyle = '-',label = ...`
  - Variable assignment or computation

Line 9: `plt.axvline(x = 0.15 , color = 'y',linestyle = '-',label = 0...`
  - Variable assignment or computation

Line 10: `plt.axvline(x = 0.4 , color = 'g',linestyle = '-',label = 0....`
  - Variable assignment or computation

Line 11: `plt.legend(loc = 1)`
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

### `order_book(month,day)`

Function defined in this notebook.

### `day_time(month,day)`

Function defined in this notebook.

### `time_transform(timestamp_time)`

Function defined in this notebook.

### `bid123_ask123_Q(data_book_28_open)`

Function defined in this notebook.

### `rise_ask(Ask1,timestamp_time_second)`

Function defined in this notebook.

### `rise_bid(Bid1,timestamp_time_second)`

Function defined in this notebook.

