#!/usr/bin/env python3
"""
Main pipeline script for the Insulin Calculator project.
"""

import argparse
import sys
from pathlib import Path

# Add src to path
sys.path.append(str(Path(__file__).parent.parent))

from data.data_loader import DataLoader
from utils.config import get_config
from utils.logger import get_logger


def main():
    """Main pipeline execution function."""
    parser = argparse.ArgumentParser(description="Insulin Calculator Data Pipeline")
    parser.add_argument(
        "--config",
        type=str,
        default="config/config.yaml",
        help="Path to configuration file",
    )
    parser.add_argument(
        "--report", type=str, help="Specific MiniMed report file to process"
    )
    parser.add_argument(
        "--output-format",
        type=str,
        default="parquet",
        choices=["parquet", "csv", "pickle"],
        help="Output format for processed data",
    )
    parser.add_argument("--verbose", action="store_true", help="Enable verbose logging")

    args = parser.parse_args()

    # Setup logging
    log_level = "DEBUG" if args.verbose else "INFO"
    logger = get_logger("pipeline")

    try:
        logger.info("Starting Insulin Calculator Pipeline")

        # Initialize components
        config = get_config()
        loader = DataLoader()

        # List available reports
        available_reports = loader.list_available_reports()
        logger.info(f"Available reports: {available_reports}")

        if not available_reports:
            logger.error("No MiniMed reports found in data/raw/minimed/reports/")
            return 1

        # Process specific report or all reports
        if args.report:
            if args.report not in available_reports:
                logger.error(f"Report {args.report} not found in available reports")
                return 1
            reports_to_process = [args.report]
        else:
            reports_to_process = available_reports

        # Process each report
        for report in reports_to_process:
            logger.info(f"Processing report: {report}")

            try:
                # Load and process data
                df = loader.load_minimed_report(report)

                # Save processed data
                output_filename = (
                    f"processed_{report.replace('.csv', f'.{args.output_format}')}"
                )
                loader.save_processed_data(
                    df, output_filename, format=args.output_format
                )

                logger.info(f"Successfully processed {report}")

            except Exception as e:
                logger.error(f"Error processing {report}: {e}")
                continue

        logger.info("Pipeline completed successfully")
        return 0

    except Exception as e:
        logger.error(f"Pipeline failed: {e}")
        return 1


if __name__ == "__main__":
    sys.exit(main())
