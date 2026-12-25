import pandas as pd

def load_logs(file_path: str) -> pd.DataFrame:
	"""Load authentication logs from a CSV file."""
	df = pd.read_csv(file_path)
	return df

