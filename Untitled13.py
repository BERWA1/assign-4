#!/usr/bin/env python
# coding: utf-8

# In[1]:


# File Read & Write Challenge
# This program reads content from one file,
# modifies it, and writes the changes to a new file.

import os

# --- Part 1: Setup - Create a sample file to read from ---
# This part is for demonstration. In a real-world scenario, the file would already exist.
print("Setting up the original file for the challenge...")
original_filename = "original_file.txt"
with open(original_filename, "w") as file:
    file.write("This is a test file for the Python challenge.\n")
    file.write("It contains multiple lines of text.\n")
    file.write("Let's see if the program can make this text uppercase!")
print(f"Sample file '{original_filename}' created.")

# --- Part 2: Main Logic - Read, Modify, and Write ---
# Define the name of the output file.
modified_filename = "modified_file.txt"
print("\nStarting the file modification process...")

try:
    # Open the original file in read mode ('r').
    with open(original_filename, "r") as original_file:
        # Read the entire content of the file.
        content = original_file.read()

    # Modify the content (e.g., convert to uppercase).
    modified_content = content.upper()

    # Open a new file in write mode ('w'). This will create the file if it doesn't exist.
    with open(modified_filename, "w") as modified_file:
        # Write the modified content to the new file.
        modified_file.write(modified_content)

    print(f"Success! The content from '{original_filename}' has been converted to uppercase.")
    print(f"The modified text has been written to '{modified_filename}'.")

    # --- Part 3: Verification (Optional) ---
    # Read the new file to show the result.
    with open(modified_filename, "r") as check_file:
        print("\nHere is the content of the new file:")
        print("--- Start of file content ---")
        print(check_file.read())
        print("--- End of file content ---")

except FileNotFoundError:
    print(f"Error: The file '{original_filename}' was not found.")
except Exception as e:
    print(f"An unexpected error occurred: {e}")

# --- Part 4: Cleanup (Optional) ---
# This removes the files after the program runs, so it's clean for the next run.
# print("\nCleaning up temporary files...")
# os.remove(original_filename)
# os.remove(modified_filename)
# print("Cleanup complete.")



# In[ ]:




