def generate_insights(df):
    top_songs = df.sort_values(by='song_score', ascending=False).head(10)
    print("\nTop Songs:\n", top_songs[['track_name','artists','song_score']])