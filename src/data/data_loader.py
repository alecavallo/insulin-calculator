"""
Data loading utilities for the Insulin Calculator project.
"""

import sys
from pathlib import Path

sys.path.append(str(Path(__file__).parent.parent.parent))

from typing import Optional, List
import pandas as pd
from src.utils.config import get_config
from src.utils.logger import get_logger


logger = get_logger(__name__)


class DataLoader:
    """Data loader for CSV files from MiniMed reports."""

    def __init__(self):
        """Initialize the data loader."""
        self.config = get_config()
        self.raw_path = self.config.get_path("data.raw_path")
        self.processed_path = self.config.get_path("data.processed_path")
        self.interim_path = self.config.get_path("data.interim_path")

        # CSV processing settings
        self.encoding = self.config.get("csv.encoding", "utf-8")
        self.delimiter = self.config.get("csv.delimiter", ",")
        self.na_values = self.config.get("csv.na_values", ["", "nan", "NULL", "None"])
        self.date_parser = self.config.get("csv.date_parser", "%Y/%m/%d %H:%M:%S")

    def load_csv(
        self, file_path: str, chunk_size: Optional[int] = None, **kwargs
    ) -> pd.DataFrame:
        """
        Load CSV file with proper configuration.

        Args:
            file_path: Path to the CSV file
            chunk_size: If provided, load data in chunks
            **kwargs: Additional arguments for pd.read_csv

        Returns:
            Loaded DataFrame
        """
        try:
            logger.info(f"Loading CSV file: {file_path}")

            # Prepare read_csv arguments
            read_kwargs = {
                "encoding": self.encoding,
                "delimiter": self.delimiter,
                "na_values": self.na_values,
                **kwargs,
            }

            if chunk_size:
                read_kwargs["chunksize"] = chunk_size
                logger.info(f"Loading data in chunks of {chunk_size}")

            # Load the data
            if chunk_size:
                chunks = []
                for chunk in pd.read_csv(file_path, **read_kwargs):
                    chunks.append(chunk)
                df = pd.concat(chunks, ignore_index=True)
            else:
                df = pd.read_csv(file_path, **read_kwargs)

            logger.info(
                f"Successfully loaded {len(df)} rows and {len(df.columns)} columns"
            )
            return df

        except FileNotFoundError:
            logger.error(f"File not found: {file_path}")
            raise
        except Exception as e:
            logger.error(f"Error loading CSV file {file_path}: {e}")
            raise

    def extract_glucose_data(self, df: pd.DataFrame) -> pd.DataFrame:
        """
        Extracts glucose data from the DataFrame:
        - Datetime: as a datetime object (combined from Date and Time columns)
        - Sensor Glucose (mg/dL)
        - Bolus Volume Selected (U)
        - Bolus Volume Delivered (U)
        - BWZ Carb Input (grams)
        - BWZ Carb Ratio (g/U)
        - BWZ Insulin Sensitivity (mg/dL/U)
        - BWZ Active Insulin (U)
        """
        # Filter out rows where Date or Time might be header text
        df = df[df["Date"].str.contains(r"\d{4}/\d{2}/\d{2}", na=False)]
        df = df[df["Time"].str.contains(r"\d{2}:\d{2}:\d{2}", na=False)]
        df["Datetime"] = pd.to_datetime(df["Date"] + " " + df["Time"])
        df = df[
            [
                "Datetime",
                "Sensor Glucose (mg/dL)",
                "Bolus Volume Selected (U)",
                "Bolus Volume Delivered (U)",
                "BWZ Carb Input (grams)",
                "BWZ Carb Ratio (g/U)",
                "BWZ Insulin Sensitivity (mg/dL/U)",
                "BWZ Active Insulin (U)",
            ]
        ]

        data_columns = [
            "Sensor Glucose (mg/dL)",
            "Bolus Volume Selected (U)",
            "Bolus Volume Delivered (U)",
            "BWZ Carb Input (grams)",
            "BWZ Carb Ratio (g/U)",
            "BWZ Insulin Sensitivity (mg/dL/U)",
            "BWZ Active Insulin (U)",
        ]
        df = df.dropna(subset=data_columns, how="all")
        df = df.sort_values("Datetime", ascending=True)

        # Convert Sensor Glucose to numeric first, then forward fill
        df["Sensor Glucose (mg/dL)"] = pd.to_numeric(
            df["Sensor Glucose (mg/dL)"], errors="coerce"
        )
        df["Sensor Glucose (mg/dL)"] = df["Sensor Glucose (mg/dL)"].ffill()

        # Convert other numeric columns
        df["Bolus Volume Selected (U)"] = pd.to_numeric(
            df["Bolus Volume Selected (U)"], errors="coerce"
        ).fillna(0)
        df["Bolus Volume Delivered (U)"] = pd.to_numeric(
            df["Bolus Volume Delivered (U)"], errors="coerce"
        ).fillna(0)
        df["BWZ Carb Input (grams)"] = pd.to_numeric(
            df["BWZ Carb Input (grams)"], errors="coerce"
        ).fillna(0)
        df["BWZ Active Insulin (U)"] = pd.to_numeric(
            df["BWZ Active Insulin (U)"], errors="coerce"
        ).fillna(0)

        return df

    def extract_basal_data(self, df: pd.DataFrame) -> pd.DataFrame:
        """
        Extracts bolus data from the DataFrame:
        - Datetime: as a datetime object (combined from Date and Time columns)
        - Bolus Source
        - Bolus Type
        - Bolus Volume Delivered (U)
        """

        # Filter out rows where Date or Time might be header text
        df = df[df["Date"].str.contains(r"\d{4}/\d{2}/\d{2}", na=False)]
        df = df[df["Time"].str.contains(r"\d{2}:\d{2}:\d{2}", na=False)]

        # Combine Date and Time columns to create datetime
        df["Datetime"] = pd.to_datetime(df["Date"] + " " + df["Time"])

        # Select only the required columns
        df = df[
            [
                "Datetime",
                "Sensor Glucose (mg/dL)",
                "Basal Rate (U/h)",
                "Bolus Volume Delivered (U)",
                "BWZ Carb Input (grams)",
            ]
        ]

        # Remove rows where all 4 data columns are NaN
        data_columns = [
            "Sensor Glucose (mg/dL)",
            "Basal Rate (U/h)",
            "Bolus Volume Delivered (U)",
            "BWZ Carb Input (grams)",
        ]
        df = df.dropna(subset=data_columns, how="all")

        # Sort by Datetime in ascending order
        df = df.sort_values("Datetime", ascending=True)

        # Convert Sensor Glucose to numeric first, then forward fill
        df["Sensor Glucose (mg/dL)"] = pd.to_numeric(
            df["Sensor Glucose (mg/dL)"], errors="coerce"
        )
        df["Sensor Glucose (mg/dL)"] = df["Sensor Glucose (mg/dL)"].ffill()

        # Convert other columns to numeric and fill NaN values
        df["Basal Rate (U/h)"] = pd.to_numeric(
            df["Basal Rate (U/h)"], errors="coerce"
        ).fillna(0)
        df["Bolus Volume Delivered (U)"] = pd.to_numeric(
            df["Bolus Volume Delivered (U)"], errors="coerce"
        ).fillna(0)
        df["BWZ Carb Input (grams)"] = pd.to_numeric(
            df["BWZ Carb Input (grams)"], errors="coerce"
        ).fillna(0)

        # Group by 5-minute blocks and aggregate using mean (ignoring NaN values)
        df["Datetime_5min"] = df["Datetime"].dt.floor(
            "5min"
        )  # Round down to 5-minute blocks
        df = (
            df.groupby("Datetime_5min")
            .agg(
                {
                    "Sensor Glucose (mg/dL)": "mean",
                    "Basal Rate (U/h)": "mean",
                    "Bolus Volume Delivered (U)": "mean",
                    "BWZ Carb Input (grams)": "mean",
                }
            )
            .reset_index()
        )
        df = df.rename(columns={"Datetime_5min": "Datetime"})

        return df

    def load_minimed_report(self, filename: str) -> pd.DataFrame:
        """
        Load a specific MiniMed report file.

        Args:
            filename: Name of the CSV file or full/relative path to the file

        Returns:
            Loaded DataFrame
        """
        # Handle different path formats
        if Path(filename).is_absolute():
            # Absolute path provided
            file_path = Path(filename)
        elif filename.startswith((".", "/")):
            # Relative path provided
            file_path = Path(filename).resolve()
        else:
            # Just filename provided, construct path relative to raw_path
            file_path = self.raw_path / "minimed" / "reports" / filename

        if not file_path.exists():
            raise FileNotFoundError(f"MiniMed report not found: {file_path}")

        # Load MiniMed CSV with specific handling
        df = self._load_minimed_csv(str(file_path))

        # Basic preprocessing for MiniMed data
        df = self._preprocess_minimed_data(df)

        return df

    def _load_minimed_csv(self, file_path: str) -> pd.DataFrame:
        """
        Load MiniMed CSV with specific format handling.

        Args:
            file_path: Path to the CSV file

        Returns:
            Loaded DataFrame
        """
        try:
            logger.info(f"Loading MiniMed CSV file: {file_path}")

            # Read the file to find the data section
            with open(file_path, "r", encoding=self.encoding) as f:
                lines = f.readlines()

            # Find the line that starts with "Index,Date,Time"
            data_start_line = None
            for i, line in enumerate(lines):
                if line.strip().startswith("Index,Date,Time"):
                    data_start_line = i
                    break

            if data_start_line is None:
                raise ValueError("Could not find data section in MiniMed CSV")

            # Read the data section
            df = pd.read_csv(
                file_path,
                skiprows=data_start_line,
                encoding=self.encoding,
                na_values=self.na_values,
            )

            logger.info(
                f"Successfully loaded {len(df)} rows and {len(df.columns)} columns"
            )
            return df

        except Exception as e:
            logger.error(f"Error loading MiniMed CSV file {file_path}: {e}")
            raise

    def extract_patient_info(self, filename: str) -> pd.DataFrame:
        """
        Extract patient information from the first 4 lines of MiniMed CSV.

        Args:
            filename: Name of the CSV file or full/relative path to the file

        Returns:
            DataFrame with patient information
        """
        # Handle different path formats
        if Path(filename).is_absolute():
            # Absolute path provided
            file_path = Path(filename)
        elif filename.startswith((".", "/")):
            # Relative path provided
            file_path = Path(filename).resolve()
        else:
            # Just filename provided, construct path relative to raw_path
            file_path = self.raw_path / "minimed" / "reports" / filename

        if not file_path.exists():
            raise FileNotFoundError(f"MiniMed report not found: {file_path}")

        try:
            logger.info(f"Extracting patient info from: {file_path}")

            # Read the first 4 lines
            with open(file_path, "r", encoding=self.encoding) as f:
                lines = f.readlines()[:4]

            # Parse the header line (line 1)
            header_line = lines[0].strip()
            # Remove BOM if present
            header_line = header_line.replace("\ufeff", "")
            headers = [h.strip() for h in header_line.split(",")]

            # Parse the data line (line 2)
            data_line = lines[1].strip()
            # Remove quotes and split by comma
            data_values = []
            current_value = ""
            in_quotes = False

            for char in data_line:
                if char == '"':
                    in_quotes = not in_quotes
                elif char == "," and not in_quotes:
                    data_values.append(current_value.strip())
                    current_value = ""
                else:
                    current_value += char

            # Add the last value
            data_values.append(current_value.strip())

            # Create a dictionary with only the desired fields
            patient_info = {}
            desired_fields = [
                "Last Name",
                "First Name",
                "Patient ID",
                "Start Date",
                "End Date",
            ]

            for i, header in enumerate(headers):
                if header in desired_fields and i < len(data_values):
                    patient_info[header] = data_values[i]

            # Create DataFrame
            df = pd.DataFrame([patient_info])

            logger.info(f"Extracted patient info: {patient_info}")
            return df

        except Exception as e:
            logger.error(f"Error extracting patient info from {file_path}: {e}")
            raise

    def _preprocess_minimed_data(self, df: pd.DataFrame) -> pd.DataFrame:
        """
        Basic preprocessing for MiniMed CSV data.

        Args:
            df: Raw DataFrame from MiniMed report

        Returns:
            Preprocessed DataFrame
        """
        logger.info("Preprocessing MiniMed data")

        # Remove completely empty rows
        df = df.dropna(how="all")

        # Remove completely empty columns
        df = df.dropna(axis=1, how="all")

        # Try to parse date columns
        date_columns = self.config.get("features.date_columns", ["timestamp"])
        for col in date_columns:
            if col in df.columns:
                try:
                    df[col] = pd.to_datetime(
                        df[col], format=self.date_parser, errors="coerce"
                    )
                    logger.info(f"Parsed date column: {col}")
                except Exception as e:
                    logger.warning(f"Could not parse date column {col}: {e}")

        logger.info(f"Preprocessing complete. Final shape: {df.shape}")
        return df

    def save_processed_data(
        self, df: pd.DataFrame, filename: str, format: str = "parquet"
    ) -> None:
        """
        Save processed data to the processed directory.

        Args:
            df: DataFrame to save
            filename: Output filename
            format: Output format (parquet, csv, pickle)
        """
        output_path = self.processed_path / filename

        try:
            if format.lower() == "parquet":
                df.to_parquet(output_path, index=False)
            elif format.lower() == "csv":
                df.to_csv(output_path, index=False)
            elif format.lower() == "pickle":
                df.to_pickle(output_path)
            else:
                raise ValueError(f"Unsupported format: {format}")

            logger.info(f"Saved processed data to: {output_path}")

        except Exception as e:
            logger.error(f"Error saving processed data: {e}")
            raise

    def list_available_reports(self) -> List[str]:
        """
        List all available MiniMed report files.

        Returns:
            List of available report filenames
        """
        reports_path = self.raw_path / "minimed" / "reports"

        if not reports_path.exists():
            logger.warning(f"Reports directory not found: {reports_path}")
            return []

        csv_files = list(reports_path.glob("*.csv"))
        return [f.name for f in csv_files]


def load_data(file_path: str, **kwargs) -> pd.DataFrame:
    """
    Convenience function to load data.

    Args:
        file_path: Path to the data file
        **kwargs: Additional arguments for DataLoader.load_csv

    Returns:
        Loaded DataFrame
    """
    loader = DataLoader()
    return loader.load_csv(file_path, **kwargs)


def load_minimed_report(filename: str) -> pd.DataFrame:
    """
    Convenience function to load MiniMed report.

    Args:
        filename: Name of the CSV file

    Returns:
        Loaded DataFrame
    """
    loader = DataLoader()
    return loader.load_minimed_report(filename)


def load_patients_data(filename: str) -> pd.DataFrame:
    """
    Extract patient information from the first 4 lines of MiniMed CSV.

    Args:
        filename: Name of the CSV file

    Returns:
        DataFrame with patient information (Last Name, First Name, Patient ID, Start Date, End Date)
    """
    loader = DataLoader()
    return loader.extract_patient_info(filename)


def load_bolus_data(filename: str) -> pd.DataFrame:
    """
    Extract bolus data from MiniMed CSV.

    Args:
        filename: Name of the CSV file

    Returns:
        DataFrame with bolus data (Date, time, Bolus Source, Bolus Volume Delivered)
    """
    loader = DataLoader()
    report_df = loader.load_minimed_report(filename)
    return loader.extract_basal_data(report_df)


if __name__ == "__main__":
    loader = DataLoader()

    report_df = loader.load_minimed_report("Franco Cavallo 29-08-25.csv")
    bolus_data = loader.extract_glucose_data(report_df)

    print(bolus_data.to_string(index=False))
