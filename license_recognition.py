
import cv2
import pytesseract
import re
import os


class LicensePlateRecognition:

    def _init_(self):

        cascade_path = os.path.join(
            cv2.data.haarcascades,
            "haarcascade_russian_plate_number.xml"
        )

        if not os.path.exists(cascade_path):
            raise FileNotFoundError(
                "License plate cascade file was not found."
            )

        self.plate_cascade = cv2.CascadeClassifier(
            cascade_path
        )

        if self.plate_cascade.empty():
            raise RuntimeError(
                "Could not load the plate detection model."
            )

    def detect_plates(self, frame):

        gray = cv2.cvtColor(
            frame,
            cv2.COLOR_BGR2GRAY
        )

        plates = self.plate_cascade.detectMultiScale(
            gray,
            scaleFactor=1.1,
            minNeighbors=4,
            minSize=(60, 20)
        )

        results = []

        for (x, y, w, h) in plates:

            plate_image = gray[
                y:y + h,
                x:x + w
            ]

            # Improve contrast for OCR.
            plate_image = cv2.resize(
                plate_image,
                None,
                fx=2,
                fy=2,
                interpolation=cv2.INTER_CUBIC
            )

            plate_image = cv2.GaussianBlur(
                plate_image,
                (3, 3),
                0
            )

            _, threshold_image = cv2.threshold(
                plate_image,
                0,
                255,
                cv2.THRESH_BINARY + cv2.THRESH_OTSU
            )

            text = pytesseract.image_to_string(
                threshold_image,
                config="--psm 7 -c tessedit_char_whitelist=ABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789"
            )

            text = self.clean_plate_text(text)

            results.append({
                "box": (x, y, w, h),
                "text": text
            })

        return results

    @staticmethod
    def clean_plate_text(text):

        text = text.upper()
        text = re.sub(r"[^A-Z0-9]", "", text)

        if len(text) < 4:
            return ""

        return text
