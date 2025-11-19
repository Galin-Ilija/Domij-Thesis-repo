#!/usr/bin/env python3
"""
CPN Model Annotator for PetriCode
Automatically adds pragmatic annotations to lecture4-cpnmodules.cpn
"""

import re
import sys

def annotate_cpn_model(input_file, output_file):
    """Add pragmatic annotations to CPN model XML"""

    print(f"Reading model from: {input_file}")

    with open(input_file, 'r', encoding='iso-8859-1') as f:
        content = f.read()

    # Define annotation mappings
    # Format: (element_id, current_text, new_text_with_annotation)
    annotations = {
        # Protocol Page - Principals
        'ID1429909264': ('Coordinator', 'Coordinator\n&lt;&lt;principal()&gt;&gt;'),
        'ID1429913968': ('Workers', 'Workers\n&lt;&lt;principal()&gt;&gt;'),

        # Coordinator Page - Services and States
        'ID1429909289': ('SendCanCommit', 'SendCanCommit\n&lt;&lt;service()&gt;&gt;\n&lt;&lt;return()&gt;&gt;'),
        'ID1429909286': ('Idle', 'Idle\n&lt;&lt;Id&gt;&gt;'),
        'ID1429909280': ('Waiting\nVotes', 'Waiting\nVotes\n&lt;&lt;state()&gt;&gt;'),
        'ID1429909283': ('Waiting\nAcknowledgements', 'Waiting\nAcknowledgements\n&lt;&lt;state()&gt;&gt;'),

        # CollectVotes Page - Services and LCV
        'ID1429918629': ('Collect', 'Collect\n&lt;&lt;service()&gt;&gt;'),
        'ID1429940726': ('AllVotes Received', 'AllVotes Received\n&lt;&lt;service()&gt;&gt;\n&lt;&lt;return()&gt;&gt;'),
        'ID1429940509': ('Collected Votes', 'Collected Votes\n&lt;&lt;LCV&gt;&gt;'),
        'ID1429918662': ('Waiting Votes', 'Waiting Votes\n&lt;&lt;Id&gt;&gt;'),  # Port version

        # Workers Page - Services and States
        'ID1429913990': ('Receive CanCommit', 'Receive CanCommit\n&lt;&lt;service()&gt;&gt;'),
        'ID1429913996': ('Receive Decision', 'Receive Decision\n&lt;&lt;service()&gt;&gt;\n&lt;&lt;return()&gt;&gt;'),
        'ID1429913984': ('Idle', 'Idle\n&lt;&lt;Id&gt;&gt;'),  # Workers page Idle
        'ID1429913987': ('Waiting Decision', 'Waiting Decision\n&lt;&lt;state()&gt;&gt;'),
    }

    modifications = 0

    for element_id, (original_text, annotated_text) in annotations.items():
        # Pattern to find text elements within elements with specific IDs
        # Looking for <trans|place id="element_id"...><text>original_text</text>

        # Build regex pattern to find the element and its text content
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

    # Write the annotated model
    print(f"Writing annotated model to: {output_file}")
    with open(output_file, 'w', encoding='iso-8859-1') as f:
        f.write(content)

    print("\n[SUCCESS] Annotated model created!")
    print(f"\nNext steps:")
    print(f"1. Test the model: ./generate-java.bat {output_file}")
    print(f"2. Check output in: ./output/")

    return modifications

if __name__ == '__main__':
    input_file = 'lecture4-cpnmodules.cpn'
    output_file = 'lecture4-cpnmodules-annotated.cpn'

    if len(sys.argv) > 1:
        input_file = sys.argv[1]
    if len(sys.argv) > 2:
        output_file = sys.argv[2]

    try:
        count = annotate_cpn_model(input_file, output_file)
        if count == 0:
            print("\n⚠ WARNING: No annotations were applied!")
            print("This might indicate the pattern matching needs adjustment.")
            sys.exit(1)
    except FileNotFoundError as e:
        print(f"Error: {e}")
        sys.exit(1)
    except Exception as e:
        print(f"Error: {e}")
        import traceback
        traceback.print_exc()
        sys.exit(1)
