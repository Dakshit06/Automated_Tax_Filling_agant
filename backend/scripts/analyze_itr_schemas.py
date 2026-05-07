#!/usr/bin/env python3
"""
Advanced ITR Schema Parser - Extracts and analyzes JSON Schema files
"""

import json
import os
from pathlib import Path
from typing import Dict, List, Any, Set
from collections import defaultdict

def parse_json_schema(schema: Dict[str, Any]) -> Dict[str, Any]:
    """Parse JSON Schema draft-04 format"""
    
    definitions = schema.get('definitions', {})
    properties = {}
    
    def extract_properties(definition_name: str, definition: Dict, depth: int = 0, parent_path: str = "") -> None:
        """Recursively extract properties from definition"""
        if depth > 10:  # Prevent infinite recursion
            return
        
        if 'properties' in definition:
            for prop_name, prop_schema in definition['properties'].items():
                full_path = f"{parent_path}/{prop_name}" if parent_path else prop_name
                
                properties[full_path] = {
                    'type': prop_schema.get('type', 'unknown'),
                    'description': prop_schema.get('description', ''),
                    'required': definition.get('required', []),
                    'parent_definition': definition_name,
                    'enum': prop_schema.get('enum', None),
                    'default': prop_schema.get('default', None),
                }
                
                # Handle nested objects
                if '$ref' in prop_schema:
                    ref_path = prop_schema['$ref']
                    ref_name = ref_path.split('/')[-1]
                    if ref_name in definitions:
                        extract_properties(ref_name, definitions[ref_name], depth + 1, full_path)
    
    # Start extracting from root definitions
    for def_name, def_schema in definitions.items():
        extract_properties(def_name, def_schema)
    
    return properties

def analyze_schema_file(filepath: str) -> Dict[str, Any]:
    """Analyze a single schema file"""
    with open(filepath, 'r', encoding='utf-8') as f:
        schema = json.load(f)
    
    # Extract basic info
    definitions = schema.get('definitions', {})
    
    # Find main form definition (ITR1, ITR2, etc.)
    main_def = None
    for key in definitions.keys():
        if key.startswith('ITR') and not key.startswith('ITR_'):
            main_def = key
            break
    
    # Extract properties
    properties = parse_json_schema(schema)
    
    # Find sections
    sections = set()
    for prop_name in properties.keys():
        if '/' in prop_name:
            section = prop_name.split('/')[0]
            sections.add(section)
    
    return {
        'main_definition': main_def,
        'total_definitions': len(definitions),
        'total_properties': len(properties),
        'sections': sorted(list(sections)),
        'properties': properties,
        'definitions': {k: list(definitions[k].get('properties', {}).keys()) for k in definitions}
    }

def create_comprehensive_analysis():
    """Create comprehensive analysis of all ITR schemas"""
    
    schemas_dir = Path('/workspaces/Automated_Tax_Filling_agant/backend/data/itr_schemas')
    
    forms = ['ITR-1', 'ITR-2', 'ITR-3', 'ITR-4', 'ITR-5', 'ITR-6', 'ITR-7']
    form_numbers = ['1', '2', '3', '4', '5', '6', '7']
    form_descriptions = {
        '1': 'Individuals with total income up to Rs. 50 lakh, salaried, one house property, other sources, LTCG up to Rs. 1.25 lakh',
        '2': 'Individuals and HUFs without business/profession income',
        '3': 'Individuals and HUFs having business or profession income',
        '4': 'Individuals, HUFs and Firms with total income up to Rs. 50 lakh using presumptive income scheme',
        '5': 'Persons other than individual, HUF, company or ITR-7 filers',
        '6': 'Companies that don\'t claim exemption under section 11',
        '7': 'Persons required to file under sections 139(4A), (4B), (4C), (4D)'
    }
    
    all_analysis = {}
    
    markdown_content = """# ITR 1-7 Complete Schema Analysis (AY 2025-26)

**Source**: Income Tax Department Portal  
**Downloaded**: May 5, 2026  
**Assessment Year**: AY 2025-26

---

## Summary Overview

| Form | Type | Total Sections | Total Fields |
|------|------|----------------|--------------|
"""
    
    # Analyze each form
    for form_name, form_num in zip(forms, form_numbers):
        filename = f'itr{form_num}_schema.json'
        filepath = schemas_dir / filename
        
        print(f"Analyzing {form_name}...")
        analysis = analyze_schema_file(str(filepath))
        all_analysis[form_name] = analysis
        
        markdown_content += f"| {form_name} | Form | {len(analysis['sections'])} | {analysis['total_properties']} |\n"
    
    markdown_content += "\n---\n\n"
    
    # Detailed breakdown for each form
    markdown_content += "## Detailed Schema Breakdown\n\n"
    
    for form_name, form_num in zip(forms, form_numbers):
        analysis = all_analysis[form_name]
        description = form_descriptions[form_num]
        
        markdown_content += f"\n### {form_name}\n\n"
        markdown_content += f"**Purpose**: {description}\n\n"
        markdown_content += f"**Statistics**:\n"
        markdown_content += f"- Total Sections: {len(analysis['sections'])}\n"
        markdown_content += f"- Total Fields: {analysis['total_properties']}\n"
        markdown_content += f"- Total Definition Types: {analysis['total_definitions']}\n\n"
        
        markdown_content += f"**Main Definition**: `{analysis['main_definition']}`\n\n"
        
        if analysis['sections']:
            markdown_content += f"**Form Sections**:\n\n"
            for section in analysis['sections'][:30]:  # Show first 30 sections
                # Count fields in this section
                section_fields = [p for p in analysis['properties'].keys() if p.startswith(section + '/')
]
                markdown_content += f"- {section} ({len(section_fields)} fields)\n"
            if len(analysis['sections']) > 30:
                markdown_content += f"- ... and {len(analysis['sections']) - 30} more sections\n"
            markdown_content += "\n"
        
        # Sample fields
        markdown_content += f"**Sample Fields**:\n\n"
        sample_count = 0
        for prop_path, prop_info in sorted(analysis['properties'].items())[:15]:
            if '/' in prop_path:
                markdown_content += f"- `{prop_path}`\n"
                if prop_info['description']:
                    markdown_content += f"  - {prop_info['description']}\n"
                markdown_content += f"  - Type: {prop_info['type']}\n"
                sample_count += 1
                if sample_count >= 10:
                    break
        
        remaining = len(analysis['properties']) - sample_count
        if remaining > 0:
            markdown_content += f"\n... and {remaining} more fields\n"
        
        markdown_content += "\n---\n"
    
    # Save markdown
    md_path = Path('/workspaces/Automated_Tax_Filling_agant/backend/data/ITR_SCHEMAS_DETAILED.md')
    with open(md_path, 'w', encoding='utf-8') as f:
        f.write(markdown_content)
    print(f"✓ Saved detailed analysis to {md_path}")
    
    # Export JSON summary with key information
    json_export = {
        'metadata': {
            'source': 'https://www.incometax.gov.in/iec/foportal/downloads/income-tax-returns',
            'assessment_year': 'AY 2025-26',
            'download_date': 'May 5, 2026',
            'forms_analyzed': forms
        },
        'forms': {}
    }
    
    for form_name, form_num in zip(forms, form_numbers):
        analysis = all_analysis[form_name]
        json_export['forms'][form_name] = {
            'description': form_descriptions[form_num],
            'sections': analysis['sections'],
            'total_sections': len(analysis['sections']),
            'total_fields': analysis['total_properties'],
            'total_definitions': analysis['total_definitions'],
            'main_definition': analysis['main_definition'],
            'field_sample': {k: {
                'type': v['type'],
                'description': v['description'][:100] if v['description'] else ''
            } for k, v in list(analysis['properties'].items())[:10]}
        }
    
    json_path = Path('/workspaces/Automated_Tax_Filling_agant/backend/data/itr_schemas_summary.json')
    with open(json_path, 'w', encoding='utf-8') as f:
        json.dump(json_export, f, indent=2, ensure_ascii=False)
    print(f"✓ Saved JSON export to {json_path}")
    
    # Print summary
    print("\n" + "=" * 80)
    print("ITR SCHEMA ANALYSIS SUMMARY")
    print("=" * 80)
    print()
    
    for form_name in forms:
        analysis = all_analysis[form_name]
        print(f"{form_name}:")
        print(f"  - Sections: {len(analysis['sections'])}")
        print(f"  - Total Fields: {analysis['total_properties']}")
        print(f"  - Definitions: {analysis['total_definitions']}")
        print()

if __name__ == '__main__':
    create_comprehensive_analysis()
    print("✓ All schema analysis completed!")
