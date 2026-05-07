#!/usr/bin/env python3
"""
Script to extract and analyze ITR 1-7 schemas from Income Tax Department
"""

import json
import os
from pathlib import Path
from typing import Dict, List, Any

def load_schema(filepath: str) -> Dict[str, Any]:
    """Load JSON schema file"""
    with open(filepath, 'r', encoding='utf-8') as f:
        return json.load(f)

def extract_schema_info(schema: Dict, form_name: str) -> Dict[str, Any]:
    """Extract key information from schema"""
    info = {
        'form': form_name,
        'version': schema.get('version', 'N/A'),
        'description': schema.get('description', 'N/A'),
        'sections': [],
        'field_count': 0,
        'required_fields': [],
        'field_details': {}
    }
    
    # Extract sections and fields
    if 'sections' in schema:
        for section in schema['sections']:
            section_name = section.get('name', 'Unknown')
            info['sections'].append(section_name)
            
            # Extract fields from this section
            if 'fields' in section:
                for field in section['fields']:
                    info['field_count'] += 1
                    field_name = field.get('name', 'Unknown')
                    
                    # Track required fields
                    if field.get('required', False):
                        info['required_fields'].append(field_name)
                    
                    # Store field details
                    info['field_details'][field_name] = {
                        'type': field.get('type', 'string'),
                        'description': field.get('description', ''),
                        'required': field.get('required', False),
                        'section': section_name,
                        'validation': field.get('validation', {}),
                        'default': field.get('default', None)
                    }
    
    return info

def generate_comprehensive_schema_doc() -> str:
    """Generate comprehensive schema documentation"""
    
    schemas_dir = Path('/workspaces/Automated_Tax_Filling_agant/backend/data/itr_schemas')
    schema_files = {
        'ITR-1': 'itr1_schema.json',
        'ITR-2': 'itr2_schema.json',
        'ITR-3': 'itr3_schema.json',
        'ITR-4': 'itr4_schema.json',
        'ITR-5': 'itr5_schema.json',
        'ITR-6': 'itr6_schema.json',
        'ITR-7': 'itr7_schema.json'
    }
    
    all_schemas_info = {}
    doc_content = """# ITR 1-7 Schema Documentation (AY 2025-26)

This document contains comprehensive schema information for Income Tax Returns (ITR) Forms 1 through 7 
as downloaded from the Income Tax Department's official portal.

**Downloaded**: May 5, 2026
**For Assessment Year**: AY 2025-26

---

## Table of Contents

"""
    
    # Load all schemas
    for form_name, filename in schema_files.items():
        filepath = schemas_dir / filename
        print(f"Processing {form_name}...")
        try:
            schema = load_schema(str(filepath))
            info = extract_schema_info(schema, form_name)
            all_schemas_info[form_name] = {
                'info': info,
                'raw_schema': schema
            }
            doc_content += f"- [{form_name}](#{form_name.replace('-', '').lower()})\n"
        except Exception as e:
            print(f"Error processing {form_name}: {e}")
    
    doc_content += "\n---\n\n"
    
    # Generate detailed documentation for each form
    for form_name in sorted(all_schemas_info.keys()):
        schema_data = all_schemas_info[form_name]
        info = schema_data['info']
        raw = schema_data['raw_schema']
        
        doc_content += f"\n## {form_name}\n\n"
        doc_content += f"**Version**: {info['version']}\n\n"
        doc_content += f"**Description**: {info['description']}\n\n"
        doc_content += f"**Total Fields**: {info['field_count']}\n\n"
        doc_content += f"**Required Fields**: {len(info['required_fields'])}\n\n"
        
        if info['sections']:
            doc_content += "### Sections\n\n"
            for section in info['sections']:
                doc_content += f"- {section}\n"
            doc_content += "\n"
        
        if info['required_fields']:
            doc_content += "### Required Fields\n\n"
            for field in sorted(info['required_fields'])[:20]:  # Show first 20
                doc_content += f"- {field}\n"
            if len(info['required_fields']) > 20:
                doc_content += f"- ... and {len(info['required_fields']) - 20} more\n"
            doc_content += "\n"
        
        # Field details excerpt
        if info['field_details']:
            doc_content += "### Sample Fields\n\n"
            for i, (field_name, details) in enumerate(list(info['field_details'].items())[:10]):
                doc_content += f"**{field_name}**\n"
                doc_content += f"- Type: {details['type']}\n"
                doc_content += f"- Required: {details['required']}\n"
                if details.get('description'):
                    doc_content += f"- Description: {details['description']}\n"
                doc_content += "\n"
        
        doc_content += "---\n"
    
    return doc_content, all_schemas_info

def generate_json_summary() -> Dict[str, Any]:
    """Generate structured JSON summary of all schemas"""
    
    schemas_dir = Path('/workspaces/Automated_Tax_Filling_agant/backend/data/itr_schemas')
    schema_files = {
        'ITR-1': 'itr1_schema.json',
        'ITR-2': 'itr2_schema.json',
        'ITR-3': 'itr3_schema.json',
        'ITR-4': 'itr4_schema.json',
        'ITR-5': 'itr5_schema.json',
        'ITR-6': 'itr6_schema.json',
        'ITR-7': 'itr7_schema.json'
    }
    
    summary = {
        'metadata': {
            'source': 'https://www.incometax.gov.in/iec/foportal/downloads/income-tax-returns',
            'assessment_year': 'AY 2025-26',
            'download_date': 'May 5, 2026',
            'forms': ['ITR-1', 'ITR-2', 'ITR-3', 'ITR-4', 'ITR-5', 'ITR-6', 'ITR-7']
        },
        'forms': {}
    }
    
    for form_name, filename in schema_files.items():
        filepath = schemas_dir / filename
        try:
            schema = load_schema(str(filepath))
            info = extract_schema_info(schema, form_name)
            
            summary['forms'][form_name] = {
                'version': info['version'],
                'description': info['description'],
                'sections': info['sections'],
                'total_fields': info['field_count'],
                'required_fields_count': len(info['required_fields']),
                'required_fields': info['required_fields'],
                'schema_file': filename
            }
        except Exception as e:
            print(f"Error processing {form_name}: {e}")
            summary['forms'][form_name] = {'error': str(e)}
    
    return summary

if __name__ == '__main__':
    print("=" * 80)
    print("ITR Schema Extraction Tool")
    print("=" * 80)
    print()
    
    # Generate markdown documentation
    print("Generating comprehensive schema documentation...")
    doc_content, all_schemas_info = generate_comprehensive_schema_doc()
    
    # Save markdown documentation
    doc_path = Path('/workspaces/Automated_Tax_Filling_agant/backend/data/ITR_SCHEMA_DOCUMENTATION.md')
    with open(doc_path, 'w', encoding='utf-8') as f:
        f.write(doc_content)
    print(f"✓ Saved documentation to {doc_path}")
    
    # Generate JSON summary
    print("Generating JSON schema summary...")
    json_summary = generate_json_summary()
    
    # Save JSON summary
    json_path = Path('/workspaces/Automated_Tax_Filling_agant/backend/data/itr_schemas_summary.json')
    with open(json_path, 'w', encoding='utf-8') as f:
        json.dump(json_summary, f, indent=2, ensure_ascii=False)
    print(f"✓ Saved JSON summary to {json_path}")
    
    # Print quick summary
    print("\n" + "=" * 80)
    print("SCHEMA SUMMARY")
    print("=" * 80)
    print()
    
    for form_name in sorted(json_summary['forms'].keys()):
        form_info = json_summary['forms'][form_name]
        if 'error' not in form_info:
            print(f"\n{form_name}:")
            print(f"  Version: {form_info['version']}")
            print(f"  Total Fields: {form_info['total_fields']}")
            print(f"  Required Fields: {form_info['required_fields_count']}")
            print(f"  Sections: {len(form_info['sections'])}")
    
    print("\n" + "=" * 80)
    print("All schemas processed successfully!")
    print("=" * 80)
