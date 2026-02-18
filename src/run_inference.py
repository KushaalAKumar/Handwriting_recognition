import subprocess

def main():
    # Prompt the user for the image file path
    img_file = input("Please enter the path to the image file: ").strip()  # Use strip to remove any leading/trailing whitespace

    # Construct the command without quotes around img_file
    command = [
        "python",
        "main.py",
        "--mode",
        "infer",
        "--img_file",
        img_file  # Ensure img_file is passed without additional quotes
    ]

    # Run the command
    try:
        subprocess.run(command, check=True)
    except subprocess.CalledProcessError as e:
        print(f"Error occurred: {e}")

if __name__ == "__main__":
    main()
