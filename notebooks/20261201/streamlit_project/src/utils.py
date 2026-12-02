def to_title(text: str):
    return text.replace('_', ' ').title()

def create_labels(df, *args):
    labels = {col:to_title(col) for col in df.columns}
    return labels