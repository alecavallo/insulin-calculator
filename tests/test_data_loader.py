"""
Unit tests for the data loader module.
"""

import pytest
import pandas as pd
from pathlib import Path
from unittest.mock import patch, MagicMock

from src.data.data_loader import DataLoader, load_data, load_minimed_report


class TestDataLoader:
    """Test cases for DataLoader class."""

    def setup_method(self):
        """Set up test fixtures."""
        self.loader = DataLoader()

    def test_init(self):
        """Test DataLoader initialization."""
        assert self.loader is not None
        assert hasattr(self.loader, "raw_path")
        assert hasattr(self.loader, "processed_path")
        assert hasattr(self.loader, "interim_path")

    def test_load_csv_basic(self):
        """Test basic CSV loading functionality."""
        # Create a temporary CSV file for testing
        test_data = pd.DataFrame(
            {"col1": [1, 2, 3], "col2": ["a", "b", "c"], "col3": [1.1, 2.2, 3.3]}
        )

        with patch("pandas.read_csv") as mock_read_csv:
            mock_read_csv.return_value = test_data

            result = self.loader.load_csv("test_file.csv")

            assert isinstance(result, pd.DataFrame)
            assert len(result) == 3
            assert list(result.columns) == ["col1", "col2", "col3"]

    def test_load_csv_with_chunks(self):
        """Test CSV loading with chunk processing."""
        # Create test chunks
        chunk1 = pd.DataFrame({"col1": [1, 2], "col2": ["a", "b"]})
        chunk2 = pd.DataFrame({"col1": [3, 4], "col2": ["c", "d"]})

        with patch("pandas.read_csv") as mock_read_csv:
            mock_read_csv.return_value = iter([chunk1, chunk2])

            result = self.loader.load_csv("test_file.csv", chunk_size=2)

            assert isinstance(result, pd.DataFrame)
            assert len(result) == 4
            assert list(result["col1"]) == [1, 2, 3, 4]

    def test_load_csv_file_not_found(self):
        """Test handling of file not found error."""
        with pytest.raises(FileNotFoundError):
            self.loader.load_csv("nonexistent_file.csv")

    def test_preprocess_minimed_data(self):
        """Test MiniMed data preprocessing."""
        # Create test data with empty rows and columns
        test_data = pd.DataFrame(
            {
                "col1": [1, 2, None, 4],
                "col2": ["a", "b", "c", None],
                "empty_col": [None, None, None, None],
                "date_col": [
                    "2025/08/27 09:01:00",
                    "2025/08/27 09:02:00",
                    None,
                    "2025/08/27 09:03:00",
                ],
            }
        )

        # Add a completely empty row
        test_data.loc[4] = [None, None, None, None]

        with patch.object(self.loader, "config") as mock_config:
            mock_config.get.return_value = ["date_col"]

            result = self.loader._preprocess_minimed_data(test_data.copy())

            # Should remove empty row and column
            assert len(result) == 4  # Original 4 rows (empty row removed)
            assert len(result.columns) == 3  # 3 columns (empty column removed)

    def test_save_processed_data_parquet(self):
        """Test saving processed data in parquet format."""
        test_data = pd.DataFrame({"col1": [1, 2, 3], "col2": ["a", "b", "c"]})

        with patch("pandas.DataFrame.to_parquet") as mock_to_parquet:
            self.loader.save_processed_data(test_data, "test.parquet", "parquet")
            mock_to_parquet.assert_called_once()

    def test_save_processed_data_csv(self):
        """Test saving processed data in CSV format."""
        test_data = pd.DataFrame({"col1": [1, 2, 3], "col2": ["a", "b", "c"]})

        with patch("pandas.DataFrame.to_csv") as mock_to_csv:
            self.loader.save_processed_data(test_data, "test.csv", "csv")
            mock_to_csv.assert_called_once()

    def test_save_processed_data_invalid_format(self):
        """Test handling of invalid output format."""
        test_data = pd.DataFrame({"col1": [1, 2, 3]})

        with pytest.raises(ValueError, match="Unsupported format"):
            self.loader.save_processed_data(test_data, "test.txt", "txt")

    def test_list_available_reports(self):
        """Test listing available MiniMed reports."""
        with patch("pathlib.Path.exists") as mock_exists, patch(
            "pathlib.Path.glob"
        ) as mock_glob:

            mock_exists.return_value = True
            mock_glob.return_value = [Path("report1.csv"), Path("report2.csv")]

            reports = self.loader.list_available_reports()

            assert reports == ["report1.csv", "report2.csv"]

    def test_list_available_reports_no_directory(self):
        """Test listing reports when directory doesn't exist."""
        with patch("pathlib.Path.exists") as mock_exists:
            mock_exists.return_value = False

            reports = self.loader.list_available_reports()

            assert reports == []


class TestConvenienceFunctions:
    """Test cases for convenience functions."""

    def test_load_data(self):
        """Test load_data convenience function."""
        test_data = pd.DataFrame({"col1": [1, 2, 3]})

        with patch("src.data.data_loader.DataLoader") as mock_loader_class:
            mock_loader = MagicMock()
            mock_loader.load_csv.return_value = test_data
            mock_loader_class.return_value = mock_loader

            result = load_data("test.csv")

            assert isinstance(result, pd.DataFrame)
            mock_loader.load_csv.assert_called_once_with("test.csv")

    def test_load_minimed_report(self):
        """Test load_minimed_report convenience function."""
        test_data = pd.DataFrame({"col1": [1, 2, 3]})

        with patch("src.data.data_loader.DataLoader") as mock_loader_class:
            mock_loader = MagicMock()
            mock_loader.load_minimed_report.return_value = test_data
            mock_loader_class.return_value = mock_loader

            result = load_minimed_report("test.csv")

            assert isinstance(result, pd.DataFrame)
            mock_loader.load_minimed_report.assert_called_once_with("test.csv")


if __name__ == "__main__":
    pytest.main([__file__])
