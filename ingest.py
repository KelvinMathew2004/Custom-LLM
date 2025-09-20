import sys
sys.dont_write_bytecode = True
import fitz
import os
import json
import uuid
import re

def pdf_to_jsonl(pdf_files: list, source_dir: str) -> list:
    """
    This function reads PDF files from the source folder, extracts text from each page,
    splits text into smaller chunks and returns it.
    """

    # Process each PDF
    all_text_chunks = []
    if not pdf_files:
        return all_text_chunks
    
    for pdf_filename in pdf_files:
        pdf_path = os.path.join(source_dir, pdf_filename)
        print(f"\nProcessing '{pdf_filename}'")
        
        try:
            # Open the PDF file
            doc = fitz.open(pdf_path)

            # go thru each page
            for page_num in range(doc.page_count):

                # Load the page
                page = doc.load_page(page_num)
                # Extract text from the page
                page_text = page.get_text("text").strip()

                # Basic cleaning of the text
                cleaned_text = re.sub(r'\s+', ' ', page_text).replace('-\n', '')

                # Skip pages with very little text (optional filtering)
                # if len(cleaned_text) < 50:
                #    continue

                # split text by paragraphs
                paragraphs = cleaned_text.split('\n\n')
                for para in paragraphs:
                    # if len(para.strip()) > 20: (optional to skip very short para)
                        chunk = {
                            'id': str(uuid.uuid4()),
                            'source': pdf_filename,
                            'page_number': page_num + 1,
                            'text': para.strip()
                        }
                        all_text_chunks.append(chunk)

            doc.close()
            print(f"Successfully extracted text from '{pdf_filename}'.")

        except Exception as e:
            print(f"Error processing '{pdf_filename}': {e}")

    return all_text_chunks

def md_to_jsonl(md_files: list, source_dir: str) -> list:
    """
    This function reads Markdown files, cleans their content of raw syntax, 
    and splits them into semantically grouped, context-aware chunks.
    """
    
    all_text_chunks = []
    if not md_files:
        return all_text_chunks

    for md_filename in md_files:
        md_path = os.path.join(source_dir, md_filename)
        print(f"\nProcessing '{md_filename}'")

        try:
            with open(md_path, 'r', encoding='utf-8') as f:
                full_text = f.read()

            sections = re.split(r'\n(?=#+\s)', full_text)
            current_headings = {}

            for section in sections:
                if not section.strip():
                    continue

                heading_match = re.match(r'^(#+)\s+(.*)', section)
                section_content = section

                if heading_match and heading_match.group(2):
                    level = len(heading_match.group(1))
                    title = re.sub(r'(\*\*|==)(.*?)\1', r'\2', heading_match.group(2).strip())
                    
                    for l in range(level + 1, 7):
                        current_headings.pop(l, None)
                    current_headings[level] = title
                    section_content = section[len(heading_match.group(0)):].strip()

                if not section_content:
                    continue
                
                heading_context = " > ".join(current_headings.values())

                # Isolate code blocks and process them without cleaning their contents
                code_blocks = re.findall(r'```(.*?)```', section_content, re.DOTALL)
                for code_block in code_blocks:
                    if code_block.strip():
                        contextual_text = f"{heading_context}\n```\n{code_block.strip()}\n```"
                        all_text_chunks.append({'id': str(uuid.uuid4()), 'source': md_filename, 'text': contextual_text})
                
                # Get the remaining prose by removing the code blocks
                prose_content = re.sub(r'```.*?```', '', section_content, flags=re.DOTALL)
                
                # Split the prose into smaller blocks (like lists or paragraphs)
                prose_blocks = prose_content.split('\n\n')
                for block in prose_blocks:
                    cleaned_block = block.strip()
                    if not cleaned_block:
                        continue

                    # --- Start of DEFINITIVELY CORRECTED cleaning logic ---
                    # Remove bold and highlight markers
                    cleaned_block = re.sub(r'\*\*(.*?)\*\*', r'\1', cleaned_block)
                    cleaned_block = re.sub(r'==(.*?)==', r'\1', cleaned_block)
                    
                    # Remove image links
                    cleaned_block = re.sub(r'\[(.*?)\]\(.*?\)', r'\1', cleaned_block)
                    cleaned_block = re.sub(r'!\[.*?\]\(.*?\)', '', cleaned_block)
                    cleaned_block = re.sub(r'[\U00010000-\U0010ffff]', '', cleaned_block)
                    
                    # Tidy up any resulting empty lines and extra whitespace
                    cleaned_block = "\n".join(line.strip() for line in cleaned_block.split('\n') if line.strip())
                    
                    if len(cleaned_block) > 10:
                        contextual_text = f"{heading_context}\n{cleaned_block}"
                        all_text_chunks.append({'id': str(uuid.uuid4()), 'source': md_filename, 'text': contextual_text})

            print(f"  Successfully extracted text from '{md_filename}'.")

        except Exception as e:
            print(f"  Error processing '{md_filename}': {e}")
            
    return all_text_chunks

def txt_to_jsonl(txt_files: list, source_dir: str) -> list:
    """
    This function reads TXT files from the source folder, extracts text,
    splits text into smaller chunks and returns it.
    """

    # Process each TXT file
    all_text_chunks = []
    if not txt_files:
        return all_text_chunks

    for txt_filename in txt_files:
        txt_path = os.path.join(source_dir, txt_filename)
        print(f"\nProcessing '{txt_filename}'")

        try:
            # Extract text from the file
            with open(txt_path, 'r', encoding='utf-8') as f:
                full_text = f.read()
            
            # Basic cleaning of the text
            cleaned_text = re.sub(r'\s+', ' ', full_text.strip())

            # split text by paragraphs
            paragraphs = cleaned_text.split('\n\n')
            for para in paragraphs:
                # if len(para.strip()) > 20: (optional to skip very short para)
                    chunk = {
                        'id': str(uuid.uuid4()),
                        'source': txt_filename,
                        'text': para.strip()
                    }
                    all_text_chunks.append(chunk)

            print(f"Successfully extracted text from '{txt_filename}'.")

        except Exception as e:
            print(f"Error processing '{txt_filename}': {e}")
            
    return all_text_chunks
    
def main():
    """
    Main function to find files, delegate processing, and write the final output.
    """

    # folder to put the source file in
    source_dir = "source_docs"
    # file where the all chunks will be saved
    output_file = "docs.jsonl"

    # Checks if the source folder exists
    if not os.path.exists(source_dir):
        print(f"The folder '{source_dir}' was not found.")
        print("Please create the folder and place your PDF and TXT files inside.")
        return
    
    # Get a list of all PDF, MD and TXT files in the source directory
    pdf_files, md_files, txt_files = [], [], []
    for filename in os.listdir(source_dir):
        if filename.lower().endswith('.pdf'):
            pdf_files.append(filename)
        elif filename.lower().endswith('.md'):
            md_files.append(filename)
        elif filename.lower().endswith('.txt'):
            txt_files.append(filename)

    # Checks if any compatible files were found
    if not pdf_files and not md_files and not txt_files:
        print(f"No compatible files found in '{source_dir}'.")
        return
    
    # Logs the number of PDFs and TXT files found
    print(f"Found {len(pdf_files)} PDFs, {len(md_files)} Markdown files and {len(txt_files)} TXT files to process")

    pdf_chunks = pdf_to_jsonl(pdf_files, source_dir)
    md_chunks = md_to_jsonl(md_files, source_dir)
    txt_chunks = txt_to_jsonl(txt_files, source_dir)

    all_chunks = pdf_chunks + md_chunks + txt_chunks

    # Write all chunks to the output JSONL file
    if not all_chunks:
        print("\nNo text chunks were extracted. The output file will not be created.")
        return
    try:
        with open(output_file, 'w', encoding='utf-8') as f:
            for chunk in all_chunks:
                f.write(json.dumps(chunk) + '\n')

        print(f"\nSuccessfully wrote {len(all_chunks)} text chunks to '{output_file}'.")

    except Exception as e:
        print(f"\nError writing to output file: {e}")

if __name__ == "__main__":
    main()