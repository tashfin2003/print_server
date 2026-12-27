#!/usr/bin/env python3

from pathlib import Path
import shutil
import time

SOURCE = Path("/var/spool/cups-pdf/Shared")
DESTINATION = Path("/home/tashfin/Lab_Project")


def copy_new_pdfs():

    if not SOURCE.exists():
        print("Source folder does not exist.")
        return

    for pdf in SOURCE.glob("*.pdf"):

        try:

            first_size = pdf.stat().st_size
            time.sleep(2)
            second_size = pdf.stat().st_size

            if first_size == 0 or first_size != second_size:
                continue

            target = DESTINATION / pdf.name


            if target.exists():
                continue

            shutil.copy2(pdf, target)
            print(f"Copied: {pdf.name} -> {target}")

        except OSError as error:
            print(f"Could not copy {pdf.name}: {error}")


if __name__ == "__main__":
    copy_new_pdfs()
#!/usr/bin/env python3

from pathlib import Path
import shutil
import time
from watchdog.observers import Observer
from watchdog.events import FileSystemEventHandler

SOURCE = Path("/var/spool/cups-pdf/Shared")
DESTINATION = Path("/home/tashfin/Lab_Project")


class PDFHandler(FileSystemEventHandler):

    def on_created(self, event):

        if event.is_directory:
            return

        pdf = Path(event.src_path)

        if pdf.suffix.lower() != ".pdf":
            return


        previous_size = -1

        for _ in range(30):
            try:
                current_size = pdf.stat().st_size

                if current_size > 0 and current_size == previous_size:
                    break

                previous_size = current_size
                time.sleep(1)

            except OSError:
                time.sleep(1)

        else:
            print(f"PDF not ready: {pdf.name}")
            return

        target = DESTINATION / pdf.name

        if target.exists():
            print(f"Already exists: {pdf.name}")
            return

        try:
            shutil.copy2(pdf, target)
            print(f"Automatically copied: {pdf.name}")

        except OSError as error:
            print(f"Copy failed: {error}")


if __name__ == "__main__":

    DESTINATION.mkdir(parents=True, exist_ok=True)

    observer = Observer()
    observer.schedule(
        PDFHandler(),
        str(SOURCE),
        recursive=False
    )

    observer.start()

    print("PDF monitoring started...")

    try:
        while True:
            time.sleep(1)

    except KeyboardInterrupt:
        observer.stop()

    observer.join()
