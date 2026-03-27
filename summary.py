import sys
import json
import pandas as pd

def load_data(filepath):
    return pd.read_csv(filepath)

def summarise_numeric(series):
    return {
        'min': float(series.min()),
        'max': float(series.max()),
        'mean': round(float(series.mean()), 2),
        'median': float(series.median()),
        'std': round(float(series.std()), 2)
    }

def summarise_text(series):
    return {
        'unique_count': int(series.nunique()),
        'most_common': str(series.mode()[0])
    }

def generate_report(df):
    report = {
        'shape': {'rows': int(df.shape[0]), 'cols': int(df.shape[1])},
        'columns': {}
    }
    for col in df.columns:
        if pd.api.types.is_numeric_dtype(df[col]):
            report['columns'][col] = summarise_numeric(df[col])
        else:
            report['columns'][col] = summarise_text(df[col])
    return report

def main():
    if len(sys.argv) < 2:
        print('Usage: python summary.py <filename.csv>')
        sys.exit(1)

    filepath = sys.argv[1]
    df = load_data(filepath)
    report = generate_report(df)

    print(json.dumps(report, indent=2))

    with open('summary.json', 'w') as f:
        json.dump(report, f, indent=2)

    print('\nReport saved to summary.json')

if __name__ == '__main__':
    main()