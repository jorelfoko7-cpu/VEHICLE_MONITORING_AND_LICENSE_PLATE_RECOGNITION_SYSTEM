import cv2
import argparse
import time

from database import (
    initialize_database,
    save_detection,
    get_recent_records,
    search_plate,
    get_statistics
)

from license_recognition import LicensePlateRecognition


def display_records():

    records = get_recent_records(10)

    print("\n========== RECENT DEMO RECORDS ==========")

    if not records:
        print("No records found.")

    for record in records:
        print(
            f"ID: {record[0]} | "
            f"Plate: {record[1]} | "
            f"Type: {record[2]} | "
            f"Time: {record[3]}"
        )

    print("=========================================\n")


def search_records():

    plate = input(
        "Enter a sample plate number to search: "
    ).strip().upper()

    if not plate:
        print("Please enter a search value.")
        return

    records = search_plate(plate)

    print("\n========== SEARCH RESULTS ==========")

    if not records:
        print("No matching records found.")

    for record in records:
        print(
            f"ID: {record[0]} | "
            f"Plate: {record[1]} | "
            f"Type: {record[2]} | "
            f"Time: {record[3]}"
        )

    print("====================================\n")


def display_statistics():

    total, unique = get_statistics()

    print("\n========== SYSTEM STATISTICS ==========")
    print("Total demo detections:", total)
    print("Unique sample plates:", unique)
    print("=======================================\n")


def run_video(video_path):

    recognizer = LicensePlateRecognition()

    capture = cv2.VideoCapture(0, cv2.CAP_DSHOW)

    if not capture.isOpened():
        print("Could not open the demonstration video.")
        return

    print("\nProcessing prerecorded demonstration video.")
    print("Press Q to close the preview.")

    last_saved = {}
    save_interval = 10

    while True:

        success, frame = capture.read()

        if not success:
            break

        detections = recognizer.detect_plates(frame)

        for detection in detections:

            x, y, w, h = detection["box"]
            plate_text = detection["text"]

            cv2.rectangle(
                frame,
                (x, y),
                (x + w, y + h),
                (0, 255, 0),
                2
            )

            label = plate_text if plate_text else "Plate region"

            cv2.putText(
                frame,
                label,
                (x, max(20, y - 10)),
                cv2.FONT_HERSHEY_SIMPLEX,
                0.7,
                (0, 255, 0),
                2
            )

            # Avoid repeatedly saving the same OCR result
            # in consecutive video frames.
            if plate_text:

                current_time = time.time()
                previous_time = last_saved.get(plate_text, 0)

                if current_time - previous_time >= save_interval:

                    save_detection(
                        plate_text,
                        "Unclassified"
                    )

                    last_saved[plate_text] = current_time

                    print(
                        "Demo plate recognized:",
                        plate_text
                    )

        cv2.imshow(
            "Offline Vehicle Plate Demonstration",
            frame
        )

        if cv2.waitKey(30) & 0xFF == ord("q"):
            break

    capture.release()
    cv2.destroyAllWindows()

    print("Video processing completed.")


def main():

    initialize_database()

    while True:

        print("\n====================================")
        print(" VEHICLE MONITORING DEMO SYSTEM")
        print("====================================")
        print("1. Process demonstration video")
        print("2. View recent demo records")
        print("3. Search demo records")
        print("4. View system statistics")
        print("5. Exit")

        choice = input("Select an option: ").strip()

        if choice == "1":

            video_path = input(
                "Enter the path to your sample video: "
            ).strip()

            run_video(video_path)

        elif choice == "2":
            display_records()

        elif choice == "3":
            search_records()

        elif choice == "4":
            display_statistics()

        elif choice == "5":
            print("Exiting the demonstration system.")
            break

        else:
            print("Invalid choice. Try again.")


if __name__ == "_main_":
    parser = argparse.ArgumentParser(
        description="Offline vehicle plate recognition demo"
    )

    args = parser.parse_args()

    main()