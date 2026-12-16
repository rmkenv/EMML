import pandas as pd


def make_features(df):
    """Model inputs for hourly energy models (Chapters 3, 4 and 9)."""
    X = pd.DataFrame(index=df.index)
    X['hour'] = df.index.hour
    X['dow'] = df.index.dayofweek
    X['how'] = X['dow'] * 24 + X['hour']          # hour of week: the schedule
    X['temp_f'] = df['temp_f']
    X['temp_24h'] = df['temp_f'].rolling(24, min_periods=12).mean()   # thermal mass
    return X
