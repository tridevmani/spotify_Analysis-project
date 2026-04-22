from src.data_loader import load_data
from src.preprocessing import clean_data
from src.feature_engineering import add_features
from src.analysis import generate_insights
from src.visualization import save_plots

def main():
    df = load_data()
    df = clean_data(df)
    df = add_features(df)

    generate_insights(df)
    save_plots(df)

if __name__ == "__main__":
    main()