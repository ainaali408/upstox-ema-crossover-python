# Upstox EMA Crossover Strategy (Python)

## Overview

This task implements a simple EMA (Exponential Moving Average) crossover trading strategy using historical market data fetched from the Upstox API.

The strategy calculates:

* EMA 9 (Fast EMA)
* EMA 21 (Slow EMA)

A BUY signal is generated when EMA 9 crosses above EMA 21.

A SELL signal is generated when EMA 9 crosses below EMA 21.



## Tech Stack

* Python
* Requests
* Pandas
* Python Dotenv
* Upstox Historical Data API



## EMA Crossover Logic

### BUY Signal

```text
Previous EMA9 <= EMA21
Current EMA9  > EMA21
```

### SELL Signal

```text
Previous EMA9 >= EMA21
Current EMA9  < EMA21
```


### Configure Environment Variables

Create a `.env` file:

```env
UPSTOX_ACCESS_TOKEN= access_token
```


## Approach

1. Fetch historical candle data from the Upstox Historical Candle API.
2. Extract closing prices from candle data.
3. Calculate EMA 9 and EMA 21.
4. Compare current and previous EMA values.
5. Detect crossover events.
6. Generate BUY or SELL signals.
7. Print signals to the console.

---

## Sample Output

```text
2025-01-01T10:15:00+05:30 BUY 2450.50

2025-01-01T11:32:00+05:30 SELL 2445.00

2025-01-01T13:10:00+05:30 BUY 2462.50
```



