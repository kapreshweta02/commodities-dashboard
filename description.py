def generate_description(asset, price, trend, pattern, supports, resistances):

    description = f"""
### Market Analysis for {asset}

Current Price: **{round(price,2)}**

The commodity is currently showing a **{trend} trend** based on moving average indicators.

Recent price action indicates a **{pattern}** formation.

Key Support Levels:
{supports.values}

Key Resistance Levels:
{resistances.values}

If the price breaks above resistance, bullish momentum may continue. 
A drop below support may indicate bearish pressure.
"""

    return description

def generate_description(asset, price, trend, pattern, supports, resistances):

    description = f"""
### Market Analysis for {asset}

Current Price: **{round(price,2)}**

The commodity is currently showing a **{trend} trend** based on moving average indicators.

Recent price action indicates a **{pattern}** formation.

Key Support Levels:
{supports.values}

Key Resistance Levels:
{resistances.values}

If the price breaks above resistance, bullish momentum may continue. 
A drop below support may indicate bearish pressure.
"""

    return description