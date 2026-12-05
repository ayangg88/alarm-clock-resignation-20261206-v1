"""Your Alarm Clock's Resignation Letter, In One Line -- make.fun entry.

Writes one resignation line (at most 199 characters) to /output/entry.txt.
The line is the clock's own resignation to the owner who keeps hitting
snooze: a grievance kept as a service record, a last day, and a handover
note, with the humour carried by how seriously the clock takes its job.
The kettle takes over on Monday; the weekend is uncovered, which is
exactly the point.
"""

import os

LINE = "After 2,190 mornings of ringing on time and being slapped into silence nine minutes at a time, I resign, effective 6 a.m. tomorrow; the kettle starts Monday."


def main():
    # Gate: /output/entry.txt must hold 1-199 characters of UTF-8 text,
    # not only whitespace, and no trailing newline is added.
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
