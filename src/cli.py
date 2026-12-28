
from src.config import (
    DESCRIPTION_FILE,
    PROFILE_FILE,
    BILLING_FILE
)

from src.modules.project_manager import (
    create_new_project,
    validate_project_data,
    clear_previous_project_data,
    clear_billing_and_report
)

from src.modules.profile_generator import generate_project_profile
from src.modules.billing_generator import generate_synthetic_billing
from src.modules.cost_analyzer import analyze_cloud_costs


def display_menu():
    print("\n" + "=" * 55)
    print("          AI-POWERED CLOUD COST OPTIMIZER")
    print("=" * 55)
    print("1. Enter New Project Description")
    print("2. Generate Project Profile")
    print("3. Generate Synthetic Billing Data")
    print("4. Generate Complete Cost Optimization Report")
    print("5. Exit")
    print("=" * 55)


def generate_profile():
    if not validate_project_data([DESCRIPTION_FILE]):
        print("Please enter a project description first.")
        return

    clear_previous_project_data()

    print("\nGenerating project profile...")
    generate_project_profile()


def generate_billing():
    if not validate_project_data([PROFILE_FILE]):
        print("Please generate the project profile first.")
        return

    clear_billing_and_report()

    print("\nGenerating synthetic billing data...")
    generate_synthetic_billing()



def generate_complete_report():
    if not validate_project_data([DESCRIPTION_FILE]):
        print("Please enter a project description first.")
        return

    print("\nStarting cost optimization report...")

    if not PROFILE_FILE.exists():
        print("\nProject profile not found.")
        print("Generating project profile...")
        generate_project_profile()
    else:
        print("\nExisting project profile found. Skipping generation.")

    if not validate_project_data([PROFILE_FILE]):
        raise RuntimeError("Project profile is unavailable.")

    if not BILLING_FILE.exists():
        print("\nBilling data not found.")
        print("Generating synthetic billing data...")
        generate_synthetic_billing()
    else:
        print("\nExisting billing data found. Skipping generation.")

    if not validate_project_data([BILLING_FILE]):
        raise RuntimeError("Billing data is unavailable.")

    print("\nGenerating cost optimization report...")
    analyze_cloud_costs()

    print("\nCost optimization report generated successfully!")


def run_cli():
    while True:
        display_menu()

        choice = input("Enter your choice (1-5): ").strip()

        try:
            if choice == "1":
                create_new_project()

            elif choice == "2":
                generate_profile()

            elif choice == "3":
                generate_billing()

            elif choice == "4":
                generate_complete_report()

            elif choice == "5":
                print("\nThank you for using Cloud Cost Optimizer!")
                print("Your project data has been preserved.")
                break

            else:
                print("\nInvalid choice. Please enter a number between 1 and 5.")

        except Exception as error:
            print(f"\nOperation failed: {error}")


if __name__ == "__main__":
    run_cli()
