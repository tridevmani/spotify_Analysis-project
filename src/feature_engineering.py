import numpy as np

def add_features(df):
    df['duration_min'] = df['duration_ms'] / 60000

    df['popularity_norm'] = (df['popularity'] - np.min(df['popularity'])) / (np.max(df['popularity']) - np.min(df['popularity']))

    df['song_score'] = (
        0.25 * df['danceability'] +
        0.25 * df['energy'] +
        0.15 * df['valence'] +
        0.15 * df['tempo'] / 200 +
        0.20 * df['popularity_norm']
    )

    return df