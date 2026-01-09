import sys

if len(sys.argv) != 2:
    print("Usage: python log_analyzer.py <logfile>")
    sys.exit(1)

logfile = sys.argv[1]

try:
    with open(logfile, "r") as file:
        line_count = 0
        error_count = 0
        warning_count = 0

        for line in file:
                line_count += 1
                if "ERROR" in line:
                    error_count += 1
                if "WARNING" in line:
                    warning_count += 1
        if line_count == 0:
            print("Error: File is empty.")
            sys.exit(1)
except FileNotFoundError:
    print("Error: File not found.")
    sys.exit(1)
except IOError:
    print("Error: Could not read file.")
    sys.exit(1)

print(f"Total number of lines: {line_count}")
print(f"Total number of errors: {error_count}")
print(f"Total number of warnings: {warning_count}")
