from src.modules.cost_analyzer import analyze_cloud_costs

try:
    report = analyze_cloud_costs()

    print("\nCost analyzer test passed!")

    print(
        "Recommendations:",
        len(report["recommendations"])
    )

    print(
        "Report project:",
        report["project_name"]
    )

except Exception as error:
    print("\nCost analyzer test failed:")
    print(error)