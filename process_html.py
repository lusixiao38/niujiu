import os
import re
from bs4 import BeautifulSoup, NavigableString

def replace_text(text):
    text = text.replace('FLAX', 'NIUJIU')
    text = text.replace('Flax', 'Niujjiu')
    text = text.replace('flax', 'niujjiu')
    return text

def process_html_file(file_path):
    with open(file_path, 'r', encoding='utf-8') as f:
        content = f.read()
    
    soup = BeautifulSoup(content, 'html.parser')
    
    for element in soup.descendants:
        if isinstance(element, NavigableString):
            parent_tag = element.parent.name if element.parent else None
            if parent_tag in ['script', 'style']:
                continue
            new_text = replace_text(element.string)
            if new_text != element.string:
                element.string.replace_with(new_text)
    
    modified_content = str(soup)
    
    with open(file_path, 'w', encoding='utf-8') as f:
        f.write(modified_content)

def main():
    base_dir = r'd:\Zz_flaxengine.com'
    html_files = []
    
    for root, dirs, files in os.walk(base_dir):
        for file in files:
            if file.lower().endswith('.html'):
                html_files.append(os.path.join(root, file))
    
    processed_count = 0
    for file_path in html_files:
        process_html_file(file_path)
        processed_count += 1
        print(f"Processed: {file_path}")
    
    print(f"\nTotal processed: {processed_count} files")

if __name__ == '__main__':
    main()