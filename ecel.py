import cv2
import pytesseract
import pandas as pd

# Path to the Tesseract executable (update this based on your installation)
pytesseract.pytesseract.tesseract_cmd = r'C:\Program Files\Tesseract-OCR\tesseract.exe'

def image_to_dataframe(image_path):
    # Read the image using OpenCV
    image = cv2.imread(image_path)

    # Convert the image to grayscale
    gray_image = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)

    # Use pytesseract to perform OCR and extract text
    extracted_text = pytesseract.image_to_string(gray_image)

    # Split the extracted text into rows
    rows = [line.split() for line in extracted_text.split('\n')]

    # Create a Pandas DataFrame
    df = pd.DataFrame(rows, columns=None)

    return df

def save_to_excel(dataframe, excel_path='output.xlsx', sheet_name='Sheet1'):
    # Save the DataFrame to an Excel file
    dataframe.to_excel(excel_path, sheet_name=sheet_name, index=False)

if __name__ == "__main__":
    # Specify the path to your input image
    input_image_path = r'C:\Users\mohit\OneDrive\Pictures\Documents\WhatsApp Image 2023-12-14 at 22.38.10_c5e09397.jpg'

    # Convert the image to a Pandas DataFrame
    table_data = image_to_dataframe(input_image_path)

    # Specify the output Excel file path
    output_excel_path = 'output.xlsx'

    # Save the DataFrame to an Excel file
    save_to_excel(table_data, excel_path=output_excel_path)

    print(f"Excel file saved at: {output_excel_path}")
