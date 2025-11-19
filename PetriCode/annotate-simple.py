#!/usr/bin/env python3
"""
Simple CPN Model Annotator - Minimal annotations to get code generation working
"""

import re
import sys

def annotate_cpn_model_simple(input_file, output_file):
    """Add minimal pragmatic annotations"""

    print(f"Reading model from: {input_file}")

    with open(input_file, 'r', encoding='iso-8859-1') as f:
        content = f.read()

    # Minimal annotation set - just mark principals
    # Protocol level: Coordinator and Workers substitution transitions
    # These represent the top-level entities that will become classes

    annotations = {
        # Protocol Page - Mark substitution transitions as principals only
        'ID1429909264': ('Coordinator', 'Coordinator\n&lt;&lt;principal()&gt;&gt;'),
        'ID1429913968': ('Workers', 'Workers\n&lt;&lt;principal()&gt;&gt;'),
    }

    modifications = 0

    for element_id, (original_text, annotated_text) in annotations.items():
        element_pattern = rf'(<(?:trans|place)[^>]*\bid="{re.escape(element_id)}"[^>]*>.*?<text>)({re.escape(original_text)})(</text>)'

        matches = re.findall(element_pattern, content, flags=re.DOTALL)

        if matches:
            def replace_func(match):
                nonlocal modifications
                modifications += 1
                print(f"  Annotating {element_id}: {original_text}")
                return match.group(1) + annotated_text + match.group(3)

            content = re.sub(element_pattern, replace_func, content, flags=re.DOTALL)
        else:
            print(f"  WARNING: Could not find element {element_id} with text '{original_text}'")

    print(f"\nApplied {modifications} annotations")

    print(f"Writing annotated model to: {output_file}")
    with open(output_file, 'w', encoding='iso-8859-1') as f:
        f.write(content)

    print("\n[SUCCESS] Minimally annotated model created!")
    print(f"\nNext steps:")
    print(f"1. Test: ./generate-java.bat {output_file}")
    print(f"2. Check output in: ./output/")
    print(f"\nNote: This uses MINIMAL annotations. The model may need more annotations")
    print(f"for full functionality, but this tests if the basic structure works.")

    return modifications

if __name__ == '__main__':
    input_file = 'lecture4-cpnmodules.cpn'
    output_file = 'lecture4-cpnmodules-simple.cpn'

    if len(sys.argv) > 1:
        input_file = sys.argv[1]
    if len(sys.argv) > 2:
        output_file = sys.argv[2]

    try:
        count = annotate_cpn_model_simple(input_file, output_file)
        if count == 0:
            print("\n[WARNING] No annotations were applied!")
            sys.exit(1)
    except Exception as e:
        print(f"Error: {e}")
        import traceback
        traceback.print_exc()
        sys.exit(1)
