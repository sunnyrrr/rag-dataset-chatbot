from pathlib import Path
import pandas as pd

def load_dataset(path: str) -> pd.DataFrame:
    """Load CSV or JSON FAQ data and normalize Question/Answer columns."""
    file_path = Path(path)
    if not file_path.exists():
        raise FileNotFoundError(f"Dataset not found: {file_path}")

    suffix = file_path.suffix.lower()
    if suffix == ".csv":
        df = pd.read_csv(file_path)
    elif suffix == ".json":
        df = pd.read_json(file_path)
    else:
        raise ValueError("Dataset must be a .csv or .json file.")

    df.columns = [str(c).strip() for c in df.columns]
    required = {"Question", "Answer"}
    if not required.issubset(set(df.columns)):
        raise ValueError("Dataset must contain columns named 'Question' and 'Answer'.")

    df = df[["Question", "Answer"]].copy()
    df["Question"] = df["Question"].fillna("").astype(str).str.strip()
    df["Answer"] = df["Answer"].fillna("").astype(str).str.strip()
    df = df[(df["Question"] != "") & (df["Answer"] != "")]
    df = df.drop_duplicates(subset=["Question", "Answer"]).reset_index(drop=True)

    if df.empty:
        raise ValueError("No usable question/answer records were found.")
    return df

def records_to_documents(df: pd.DataFrame) -> list[dict]:
    """Represent each FAQ row as one searchable document."""
    docs = []
    for idx, row in df.iterrows():
        docs.append({
            "id": int(idx),
            "question": row["Question"],
            "answer": row["Answer"],
            "text": f"Question: {row['Question']}\nAnswer: {row['Answer']}"
        })
    return docs
