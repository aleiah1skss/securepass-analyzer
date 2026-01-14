import argparse
import getpass
from src.analyzer import analyze_password

def main():
    parser = argparse.ArgumentParser(description="SecurePass Analyzer")
    parser.add_argument("--password", help="Password to analyze (NOT recommended)")
    args = parser.parse_args()

    if args.password:
        password = args.password
    else:
        password = getpass.getpass("Enter password securely: ")

    report = analyze_password(password)
    print(report)

if __name__ == "__main__":
    main()
