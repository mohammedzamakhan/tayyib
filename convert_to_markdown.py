#!/usr/bin/env python3
"""
Script to convert tech_spec.json to tech_spec.md
Handles hierarchical structure, mermaid diagrams, and preserves formatting.
"""

import json
import re
from pathlib import Path


def escape_markdown(text):
    """Escape special markdown characters if needed."""
    # Don't escape if it's already in a code block
    return text


def process_section(section, level=1, output_lines=None):
    """Recursively process sections and subsections."""
    if output_lines is None:
        output_lines = []
    
    # Get the content to use (prefer editableContent if available, otherwise content)
    content = section.get('editableContent', '') or section.get('content', '')
    
    # Check if content contains subsection headings
    subsections = section.get('subsections', [])
    content_has_subsections = False
    if content and subsections:
        # Check if the content already contains the subsection titles
        for subsection in subsections:
            sub_title = subsection.get('title', '')
            if sub_title:
                # Check if content contains this subsection heading
                # Look for markdown heading patterns like ## 8.1 or # 8.1
                heading_pattern = r'^#+\s+' + re.escape(sub_title) + r'\s*$'
                if re.search(heading_pattern, content, re.MULTILINE):
                    content_has_subsections = True
                    break
    
    # Add title if present
    title = section.get('title', '')
    if title:
        # Determine heading level based on section level
        heading_level = section.get('level', 'H1')
        if heading_level.startswith('H'):
            try:
                level_num = int(heading_level[1:])
            except:
                level_num = level
        else:
            level_num = level
        
        # Add heading
        output_lines.append('#' * level_num + ' ' + title)
        output_lines.append('')
    
    # Add content
    if content:
        # Check if content already has markdown formatting
        output_lines.append(content)
        output_lines.append('')
    
    # Process subsections only if they have their own content
    # If the parent content already contains the subsections, skip adding empty subsection headers
    if not content_has_subsections:
        for subsection in subsections:
            # Get subsection content
            sub_content = subsection.get('editableContent', '')
            sub_title = subsection.get('title', '')
            
            # Only process if subsection has content
            if not sub_content:
                continue
            
            # Determine heading level for subsection
            sub_heading_level = subsection.get('heading_level', level + 1)
            if isinstance(sub_heading_level, int):
                sub_level = sub_heading_level
            else:
                sub_level = level + 1
            
            # Add subsection title
            if sub_title:
                output_lines.append('#' * sub_level + ' ' + sub_title)
                output_lines.append('')
            
            # Add subsection content
            if sub_content:
                output_lines.append(sub_content)
                output_lines.append('')
    
    return output_lines


def convert_json_to_markdown(json_file_path, output_file_path):
    """Convert tech_spec.json to tech_spec.md."""
    
    # Read JSON file
    with open(json_file_path, 'r', encoding='utf-8') as f:
        data = json.load(f)
    
    output_lines = []
    
    # Process all sections
    sections = data.get('sections', [])
    for section in sections:
        process_section(section, level=1, output_lines=output_lines)
    
    # Write to markdown file
    with open(output_file_path, 'w', encoding='utf-8') as f:
        f.write('\n'.join(output_lines))
    
    print(f"Successfully converted {json_file_path} to {output_file_path}")
    print(f"Total sections processed: {len(sections)}")


if __name__ == '__main__':
    json_file = Path(__file__).parent / 'tech_spec.json'
    md_file = Path(__file__).parent / 'tech_spec.md'
    
    convert_json_to_markdown(json_file, md_file)
