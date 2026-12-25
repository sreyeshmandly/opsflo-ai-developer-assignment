import json

from classifier import classify_complaint
from database import (
    get_all_complaints,
    initialize_database,
    insert_complaint,
)


def main():
    initialize_database()

    print("=" * 55)
    print("       OPSFLO INTELLIGENT MAINTENANCE AGENT")
    print("=" * 55)
    print("Enter a maintenance complaint.")
    print("Commands: history | exit")
    print("-" * 55)

    while True:
        try:
            complaint = input("\nComplaint: ").strip()

            if complaint.lower() in {"exit", "quit"}:
                print("Maintenance agent stopped.")
                break

            if complaint.lower() == "history":
                records = get_all_complaints()
                print(json.dumps(records, indent=2, default=str))
                continue

            if not complaint:
                print("Please enter a complaint.")
                continue

            classification = classify_complaint(complaint)
            record_id = insert_complaint(classification)

            print("\nClassification:")
            print(classification.model_dump_json(indent=2))
            print(f"\nStored successfully. Database ID: {record_id}")

        except (ValueError, RuntimeError) as exc:
            print(f"\nInput or configuration error: {exc}")

        except Exception as exc:
            print(f"\nProcessing failed: {exc}")


if __name__ == "__main__":
    main()
