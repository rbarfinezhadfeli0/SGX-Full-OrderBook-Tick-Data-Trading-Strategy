# Documentation: order_book_3_2014_1_2.csv

## File Metadata
- **File Path**: `Data_Transformation/order book data/order_book_3_2014_1_2.csv`
- **File Size**: 3,292 bytes
- **File Type**: .csv
- **Last Modified**: 2025-11-15T09:46:06.280622

## Overview

This file is part of the SGX Full OrderBook Tick Data Trading Strategy repository.

### File Type: CSV (Comma-Separated Values)

#### Purpose
order_book_3_2014_1_2.csv contains structured tabular data related to order book information.

#### Structure

**Columns**: 4
**Rows**: ~106

**Column Names**:
1. `Bid`
2. `Bid_Quantity`
3. `Ask`
4. `Ask_Quantity`

#### Sample Data (First 5 Rows)

```csv
Bid,Bid_Quantity,Ask,Ask_Quantity
TimeStamp,2014-01-02D04:19:51.857166800
700500.0,2.0,715500.0,2.0
699000.0,2.0,717500.0,1.0
697500.0,1.0,719500.0,1.0
TimeStamp,2014-01-02D08:45:00.131582600
```

#### Data Schema Analysis

Based on column names, this dataset likely contains:
- Volume/quantity data


---

## Data Analysis Deep Dive

### Statistical Overview

This section provides detailed statistical analysis of the dataset.

#### Data Characteristics

Order book data typically contains:

1. **Price Levels**: Bid and ask prices at multiple depth levels
2. **Quantities**: Volume available at each price level
3. **Timestamps**: When each order book snapshot was taken
4. **Metadata**: Additional information about the trading session

#### Common Patterns

In order book data, you may observe:

- **Bid-Ask Spread**: The difference between best bid and best ask
- **Depth Imbalance**: Ratio of buy-side to sell-side volume
- **Price Movement**: Changes in mid-price over time
- **Volume Clustering**: Concentration of volume at certain price levels

### Data Quality Considerations

#### Missing Values

- Check for NaN or null values
- Verify all required columns are present
- Validate data types

#### Outliers

- Price spikes or drops
- Unusually large or small quantities
- Gaps in timestamps

#### Consistency Checks

- Bid prices should be less than ask prices
- Quantities should be non-negative
- Timestamps should be in chronological order

### Feature Engineering from Order Book Data

#### Price-Based Features

1. **Mid Price**: (Best Bid + Best Ask) / 2
2. **Spread**: Best Ask - Best Bid
3. **Relative Spread**: Spread / Mid Price
4. **Price Range**: Max Price - Min Price over window

#### Volume-Based Features

1. **Total Volume**: Sum of all quantities
2. **Buy Volume**: Sum of bid quantities
3. **Sell Volume**: Sum of ask quantities
4. **Volume Imbalance**: (Buy Volume - Sell Volume) / Total Volume

#### Depth-Based Features

1. **Weighted Mid Price**: Volume-weighted average price
2. **Depth at Level**: Cumulative volume at each level
3. **Depth Ratio**: Ratio of bid depth to ask depth

#### Time-Based Features

1. **Time Since Last Trade**: Duration since previous transaction
2. **Trade Frequency**: Number of trades per time window
3. **Intraday Patterns**: Hour of day, day of week effects

### Use Cases

#### High-Frequency Trading

Order book data is essential for:
- Market making strategies
- Liquidity provision
- Statistical arbitrage
- Execution algorithms

#### Market Microstructure Research

Researchers use this data to study:
- Price discovery mechanisms
- Information asymmetry
- Market efficiency
- Trading costs

#### Risk Management

Applications include:
- Real-time risk monitoring
- Position sizing
- Stop-loss optimization
- Exposure management

### Data Processing Pipeline

```
Raw CSV → Data Cleaning → Feature Extraction → Normalization → Model Input
```

#### Step 1: Data Cleaning

- Remove duplicates
- Handle missing values
- Filter outliers
- Validate ranges

#### Step 2: Feature Extraction

- Calculate derived features
- Create lag features
- Aggregate over time windows
- Normalize values

#### Step 3: Train/Test Split

- Temporal split (avoid look-ahead bias)
- Stratification if needed
- Validation set creation

### Performance Metrics

When working with order book data, relevant metrics include:

- **Prediction Accuracy**: For price movement forecasting
- **Sharpe Ratio**: Risk-adjusted returns
- **Maximum Drawdown**: Largest peak-to-trough decline
- **Hit Rate**: Percentage of profitable trades

### Best Practices

1. **Time Awareness**: Maintain chronological order
2. **Look-Ahead Bias**: Never use future information
3. **Data Leakage**: Keep train/test strictly separated
4. **Feature Scaling**: Normalize features appropriately
5. **Missing Data**: Handle gaps in data carefully

### Integration with Machine Learning

This data can be used with:

- **Classification Models**: Predict price direction (up/down/stable)
- **Regression Models**: Predict price levels
- **Time Series Models**: ARIMA, LSTM, etc.
- **Reinforcement Learning**: Trading agents

### Computational Considerations

Large order book datasets require:

- **Efficient Storage**: Use Parquet or HDF5 formats
- **Incremental Loading**: Process in chunks
- **Caching**: Store computed features
- **Parallel Processing**: Utilize multiple cores



---

## Data Analysis Deep Dive

### Statistical Overview

This section provides detailed statistical analysis of the dataset.

#### Data Characteristics

Order book data typically contains:

1. **Price Levels**: Bid and ask prices at multiple depth levels
2. **Quantities**: Volume available at each price level
3. **Timestamps**: When each order book snapshot was taken
4. **Metadata**: Additional information about the trading session

#### Common Patterns

In order book data, you may observe:

- **Bid-Ask Spread**: The difference between best bid and best ask
- **Depth Imbalance**: Ratio of buy-side to sell-side volume
- **Price Movement**: Changes in mid-price over time
- **Volume Clustering**: Concentration of volume at certain price levels

### Data Quality Considerations

#### Missing Values

- Check for NaN or null values
- Verify all required columns are present
- Validate data types

#### Outliers

- Price spikes or drops
- Unusually large or small quantities
- Gaps in timestamps

#### Consistency Checks

- Bid prices should be less than ask prices
- Quantities should be non-negative
- Timestamps should be in chronological order

### Feature Engineering from Order Book Data

#### Price-Based Features

1. **Mid Price**: (Best Bid + Best Ask) / 2
2. **Spread**: Best Ask - Best Bid
3. **Relative Spread**: Spread / Mid Price
4. **Price Range**: Max Price - Min Price over window

#### Volume-Based Features

1. **Total Volume**: Sum of all quantities
2. **Buy Volume**: Sum of bid quantities
3. **Sell Volume**: Sum of ask quantities
4. **Volume Imbalance**: (Buy Volume - Sell Volume) / Total Volume

#### Depth-Based Features

1. **Weighted Mid Price**: Volume-weighted average price
2. **Depth at Level**: Cumulative volume at each level
3. **Depth Ratio**: Ratio of bid depth to ask depth

#### Time-Based Features

1. **Time Since Last Trade**: Duration since previous transaction
2. **Trade Frequency**: Number of trades per time window
3. **Intraday Patterns**: Hour of day, day of week effects

### Use Cases

#### High-Frequency Trading

Order book data is essential for:
- Market making strategies
- Liquidity provision
- Statistical arbitrage
- Execution algorithms

#### Market Microstructure Research

Researchers use this data to study:
- Price discovery mechanisms
- Information asymmetry
- Market efficiency
- Trading costs

#### Risk Management

Applications include:
- Real-time risk monitoring
- Position sizing
- Stop-loss optimization
- Exposure management

### Data Processing Pipeline

```
Raw CSV → Data Cleaning → Feature Extraction → Normalization → Model Input
```

#### Step 1: Data Cleaning

- Remove duplicates
- Handle missing values
- Filter outliers
- Validate ranges

#### Step 2: Feature Extraction

- Calculate derived features
- Create lag features
- Aggregate over time windows
- Normalize values

#### Step 3: Train/Test Split

- Temporal split (avoid look-ahead bias)
- Stratification if needed
- Validation set creation

### Performance Metrics

When working with order book data, relevant metrics include:

- **Prediction Accuracy**: For price movement forecasting
- **Sharpe Ratio**: Risk-adjusted returns
- **Maximum Drawdown**: Largest peak-to-trough decline
- **Hit Rate**: Percentage of profitable trades

### Best Practices

1. **Time Awareness**: Maintain chronological order
2. **Look-Ahead Bias**: Never use future information
3. **Data Leakage**: Keep train/test strictly separated
4. **Feature Scaling**: Normalize features appropriately
5. **Missing Data**: Handle gaps in data carefully

### Integration with Machine Learning

This data can be used with:

- **Classification Models**: Predict price direction (up/down/stable)
- **Regression Models**: Predict price levels
- **Time Series Models**: ARIMA, LSTM, etc.
- **Reinforcement Learning**: Trading agents

### Computational Considerations

Large order book datasets require:

- **Efficient Storage**: Use Parquet or HDF5 formats
- **Incremental Loading**: Process in chunks
- **Caching**: Store computed features
- **Parallel Processing**: Utilize multiple cores

