import shutil
from datetime import datetime
from pathlib import Path

from src.config import (
    DATA_DIR,
    DESCRIPTION_FILE,
    PROFILE_FILE,
    BILLING_FILE,
    REPORT_FILE
)

def project_exists():
    """
    Check whether a saved project description exists.
    """
    return DESCRIPTION_FILE.exists()

def archive_current_project():
    """
    Archive all existing files belonging to the current project.
    """

    files_to_archive = [
        DESCRIPTION_FILE,
        PROFILE_FILE,
        BILLING_FILE,
        REPORT_FILE
    ]

    existing_files = [
        file for file in files_to_archive if file.exists()
    ]

    if not existing_files:
        print("No previous project files found to archive.")
        return

    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")

    archive_dir = Path(__file__).resolve().parents[2] / "archive"
    project_archive = archive_dir / f"project_{timestamp}"

    project_archive.mkdir(parents=True, exist_ok=False)

    for file in existing_files:
        shutil.copy2(
            file,
            project_archive / file.name
        )

    print(f"Previous project archived successfully: {project_archive}")

def clear_previous_project_data():
    """
    Remove generated files from the previous project.
    The archive remains untouched.
    """

    generated_files = [
        PROFILE_FILE,
        BILLING_FILE,
        REPORT_FILE
    ]

    for file in generated_files:
        if file.exists():
            file.unlink()

    print("Previous project data cleared successfully.")

def create_new_project():
    """
    Accept and save a new project description.
    Archive previous project data before replacing it.
    """

    print("\n========== NEW PROJECT ==========")

    print("Enter your project description.")
    print("Type END on a separate line when finished:\n")

    description_lines = []

    while True:
        line = input()

        if line.strip().upper() == "END":
            break

        description_lines.append(line)

    description = "\n".join(description_lines).strip()

    if not description:
        print("Project description cannot be empty.")
        return False

    if project_exists():
        confirmation = input(
            "\nA previous project exists. "
            "Do you want to start a new project? (yes/no): "
        ).strip().lower()

        if confirmation not in ("yes", "y"):
            print("New project creation cancelled.")
            return False

        archive_current_project()
        clear_previous_project_data()

    DESCRIPTION_FILE.parent.mkdir(
        parents=True,
        exist_ok=True
    )

    DESCRIPTION_FILE.write_text(
        description,
        encoding="utf-8"
    )

    print("\nNew project description saved successfully!")
    print(f"Saved location: {DESCRIPTION_FILE}")

    return True

def validate_project_data(required_files):
    """
    Check whether all required project files exist.
    """

    missing_files = []

    for file in required_files:
        if not file.exists():
            missing_files.append(file.name)

    if missing_files:
        print("\nRequired project files are missing:")

        for file_name in missing_files:
            print(f"- {file_name}")

        return False

    return True

def clear_billing_and_report():
    """
    Remove billing and report files when billing is regenerated.
    Preserve the current project profile.
    """

    files_to_clear = [
        BILLING_FILE,
        REPORT_FILE
    ]

    for file in files_to_clear:
        if file.exists():
            file.unlink()

    print("Old billing data and report cleared.")