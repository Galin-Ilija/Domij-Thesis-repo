# PetriCode Files

This repository contains files and scripts for working with **PetriCode**, a tool for generating Java code from annotated Colored Petri Nets (CPN).

**PetriCode Repository:** https://kentis.github.io/petriCode/

## Directory Contents

- **SimpleBanking.cpn** - A Colored Petri Net model file representing a simple banking system
- **Sender.java** - Generated Java class for the Sender component
- **Receiver.java** - Generated Java class for the Receiver component
- **annotate-simple.py** - Python script for basic annotation (minimal approach)
- **annotate-model.py** - Python script for comprehensive annotation (full approach)

## Why Two Annotation Scripts?

In many cases, CPN files exported from CPN Tools are **not annotated** with PetriCode bindings. Without these annotations, PetriCode cannot generate proper Java code from the Petri net models.

To solve this problem, we provide two Python scripts that programmatically add the necessary annotations to CPN files:

1. **annotate-simple.py** - Adds minimal annotations for testing basic structure
2. **annotate-model.py** - Adds comprehensive annotations for full code generation

## What the Annotations Mean - PetriCode Bindings

PetriCode uses special annotations in CPN files to map Petri net elements to Java code constructs. Here's what each annotation does when generating Java code:

### Core Structure Annotations

#### 1. `<<principal()>>` - Top-level Class
- **Maps to:** Java class generation (uses `mainClass.tmpl`)
- **Applied to:** Substitution transitions (Coordinator, Workers)
- **Generates:** `public class Coordinator { ... }`
- **Purpose:** Creates the main Java class from a Petri net module

#### 2. `<<service()>>` - Public Method
- **Maps to:** Public method generation (uses `externalMethod.tmpl`)
- **Applied to:** Transitions that are entry points
- **Generates:** `public Object SendCanCommit(Object param) throws Exception { ... }`
- **Purpose:** Makes this transition callable from outside as a method

#### 3. `<<return()>>` - Method Exit Point
- **Maps to:** Return statement (uses `return.tmpl`)
- **Applied to:** Transitions that end a service
- **Generates:** `return __TOKEN__;`
- **Purpose:** Marks where the method should return control

### State Management Annotations

#### 4. `<<state()>>` - Boolean State Flag
- **Applied to:** Places that represent states (WaitingVotes, WaitingDecision)
- **Generates:** `public boolean WaitingVotes;`
- **Purpose:** Creates a boolean field to track if the system is in this state

#### 5. `<<Id>>` - Initial/Idle State
- **Maps to:** Special initial state marker (defined in bindings line 22)
- **Applied to:** Places that are initially marked (like Idle)
- **Generates:** `public boolean Idle = true;`
- **Purpose:** Marks the starting state with initial value `true`

#### 6. `<<LCV>>` - Local Control Variable
- **Maps to:** Instance field (line 32 in bindings)
- **Applied to:** Places holding local data (CollectedVotes)
- **Generates:** `Object CollectedVotes;`
- **Purpose:** Creates instance variables to hold state data

### Operation Annotations

These annotations appear in transition code/inscriptions:

- `<<OpenChannel()>>` - Opens a Socket connection
- `<<OpenServerChannel()>>` - Opens a ServerSocket
- `<<SetField(fieldName, value)>>` - Assigns to an instance field
- `<<partition()>>` - Splits data (like splitting messages into chunks)
- `<<Departition()>>` - Reassembles partitioned data
- `<<print(msg)>>` - Adds `System.out.println`
- `<<Stmt(code)>>` - Injects raw Java statement

### Example: How Annotations Work Together

```
Coordinator               <<principal()>>     →  public class Coordinator {
├─ Idle                  <<Id>>              →      public boolean Idle = true;
├─ WaitingVotes          <<state()>>         →      public boolean WaitingVotes;
├─ CollectedVotes        <<LCV>>             →      Object CollectedVotes;
└─ SendCanCommit         <<service()>>       →      public Object SendCanCommit(...) {
   └─ return             <<return()>>        →          return __TOKEN__;
                                             →      }
                                             →  }
```

## Annotation Scripts Explained

### annotate-simple.py
- **Annotations added:** Only marks `<<principal()>>` (approximately 2 annotations)
- **Purpose:** Minimal - just tests if basic class structure generates
- **Use case:** Quick validation that PetriCode can recognize the model
- **Output:** Basic class skeleton without methods or state management

### annotate-model.py
- **Annotations added:** Marks principals, services, states, LCV, return points (12+ annotations)
- **Purpose:** Full - generates working, compilable code with proper methods and state management
- **Use case:** Production-ready code generation
- **Output:** Complete Java classes with:
  - Proper method signatures
  - State variables
  - Control flow logic
  - Return statements

## How Annotations Are Processed

The annotations are essentially **directives** that tell PetriCode's code generator which Java template to use for each Petri net element:

1. **Annotation Detection:** PetriCode parser reads the CPN XML file and identifies elements with `<<...>>` annotations
2. **Binding Resolution:** Each annotation is matched to a binding in the PetriCode bindings configuration
3. **Template Selection:** The binding specifies which Java template file to use (e.g., `mainClass.tmpl`, `externalMethod.tmpl`)
4. **Code Generation:** PetriCode fills the template with data from the Petri net element (names, parameters, connections)
5. **Assembly:** All generated code fragments are assembled into complete Java class files

### Processing Flow

```
CPN File (with annotations)
    ↓
PetriCode Parser
    ↓
Annotation Bindings (maps annotations to templates)
    ↓
Template Engine (fills templates with Petri net data)
    ↓
Generated Java Code
```

## Usage

1. Start with an unannotated CPN file (if annotated, skip to the step 3)
2. Run one of the annotation scripts:
   ```bash
   python annotate-simple.py    # For basic testing
   python annotate-model.py     # For full code generation
   ```
3. Use PetriCode to generate Java code from the annotated CPN file
4. Compile and run the generated Java classes

## Additional Resources

For more information about PetriCode and its code generation capabilities, visit the official repository: https://kentis.github.io/petriCode/
