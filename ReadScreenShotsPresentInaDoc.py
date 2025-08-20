# pip install easyocr python-docx pillow


import os
from docx import Document
from PIL import Image
from io import BytesIO
import easyocr

def extract_images_from_docx(docx_path):
    """Extract all images from a .docx file."""
    doc = Document(docx_path)
    image_list = []

    for rel in doc.part._rels:
        rel = doc.part._rels[rel]
        if "image" in rel.target_ref:
            image_data = rel.target_part.blob
            image = Image.open(BytesIO(image_data)).convert("RGB")
            image_list.append(image)

    return image_list

def ocr_images_easyocr(images, lang='en'):
    """Perform OCR using EasyOCR on a list of images."""
    reader = easyocr.Reader([lang], gpu=False)
    results = []

    for i, image in enumerate(images):
        with BytesIO() as output:
            image.save(output, format='PNG')
            image_bytes = output.getvalue()

        result = reader.readtext(image_bytes, detail=0)
        combined_text = '\n'.join(result).strip()
        results.append((i + 1, combined_text))

    return results

def process_single_file(file_path):
    """Process a single .docx file."""
    filename = os.path.basename(file_path)
    images = extract_images_from_docx(file_path)
    ocr_results = ocr_images_easyocr(images) if images else []
    return [(filename, ocr_results)]

def process_all_docx_in_folder(folder_path):
    """Process all .docx files in a folder."""
    all_results = []

    for filename in os.listdir(folder_path):
        if filename.lower().endswith('.docx'):
            file_path = os.path.join(folder_path, filename)
            print(f"Processing: {filename}")
            images = extract_images_from_docx(file_path)
            ocr_results = ocr_images_easyocr(images) if images else []
            all_results.append((filename, ocr_results))

    return all_results

def save_to_text_file(results, output_path="output.txt"):
    """Save all OCR results to a single output text file."""
    with open(output_path, 'w', encoding='utf-8') as f:
        for filename, image_texts in results:
            f.write(f"\n====================\nFile: {filename}\n====================\n")
            if not image_texts:
                f.write("No images found.\n")
            else:
                for index, text in image_texts:
                    f.write(f"\n--- Text from Image #{index} ---\n{text}\n")
    print(f"\n✅ All OCR results saved to: {output_path}")

def main():
    choice = input("Do you want to read a single file or a folder? (Enter 'file' or 'folder'): ").strip().lower()

    if choice == 'file':
        file_path = input("Enter the full path to the .docx file: ").strip()
        if not os.path.isfile(file_path) or not file_path.lower().endswith('.docx'):
            print("❌ Invalid file. Please provide a valid .docx file.")
            return
        results = process_single_file(file_path)

    elif choice == 'folder':
        folder_path = input("Enter the path to the folder containing .docx files: ").strip()
        if not os.path.isdir(folder_path):
            print("❌ Invalid folder path.")
            return
        results = process_all_docx_in_folder(folder_path)

    else:
        print("❌ Invalid input. Please enter 'file' or 'folder'.")
        return

    save_to_text_file(results, "output.txt")

if __name__ == "__main__":
    main()


# import os
# from docx import Document
# from PIL import Image
# from io import BytesIO
# import easyocr

# def extract_images_from_docx(docx_path):
#     """Extract all images from the .docx file."""
#     doc = Document(docx_path)
#     image_list = []

#     for rel in doc.part._rels:
#         rel = doc.part._rels[rel]
#         if "image" in rel.target_ref:
#             image_data = rel.target_part.blob
#             image = Image.open(BytesIO(image_data)).convert("RGB")
#             image_list.append(image)

#     return image_list

# def ocr_images_easyocr(images, lang='en'):
#     """Perform OCR using EasyOCR on a list of images."""
#     reader = easyocr.Reader([lang], gpu=False)
#     results = []

#     for i, image in enumerate(images):
#         # Convert PIL image to bytes for EasyOCR
#         with BytesIO() as output:
#             image.save(output, format='PNG')
#             image_bytes = output.getvalue()

#         result = reader.readtext(image_bytes, detail=0)
#         combined_text = '\n'.join(result).strip()
#         results.append((i + 1, combined_text))

#     return results

# def save_to_text_file(results, output_path="output.txt"):
#     """Save extracted OCR results to a text file."""
#     with open(output_path, 'w', encoding='utf-8') as f:
#         for index, text in results:
#             f.write(f"--- Text from Image #{index} ---\n{text}\n\n")
#     print(f"\n✅ OCR results saved to: {output_path}")

# def main(docx_file, output_text_file="output.txt"):
#     images = extract_images_from_docx(docx_file)
#     print(f"Found {len(images)} image(s) in the document.")

#     if not images:
#         return

#     results = ocr_images_easyocr(images)
#     save_to_text_file(results, output_text_file)

# if __name__ == "__main__":
#     docx_path = "t2.docx"         # Replace with your .docx file
#     output_path = "output.txt"               # You can change this path
#     main(docx_path, output_path)
