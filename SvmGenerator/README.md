# SVM Generator - Model Verification Resources 

Github repository of the tool : https://github.com/raid-teyar/SmvGenerator

## Overview

This folder contains visual documentation of the complete model generation and verification workflow. Each image represents a critical step in the formal verification process:

- **Specification.jpg** - The formal specification of the system model
- **Tree.jpg** - The marking/reachability tree showing all possible system states
- **Verification.jpg** - The verification results and property checking outcomes
- **model.smv** - The SMV (Symbolic Model Verifier) model file => generated code

## Temporal Logic Property Verification

The verification process supports checking various temporal logic properties to ensure system correctness. Below is a quick reference guide for specifying properties.

### Basic Temporal Operators

#### G (Globally / Always)
Property must hold in all states of the system.

```
G (p0 <= 5)           // Place p0 never exceeds 5 tokens
G (p1 > 0)            // Place p1 always has tokens
G (p0 + p1 <= 10)     // Total never exceeds 10
```

#### F (Finally / Eventually)
Property must hold in at least one future state.

```
F (p0 = 0)            // Place p0 eventually becomes empty
F (p1 >= 5)           // Place p1 eventually reaches 5+ tokens
F (p0 > 0 AND p1 > 0) // Both places eventually have tokens
```

#### X (Next)
Property holds in the immediate next state.

```
X (p0 > 0)            // Next state has tokens in p0
X (p1 = p0 + 1)       // Next state: p1 = p0 + 1
```

#### U (Until)
First property holds until the second becomes true.

```
(p0 > 0) U (p1 = 5)   // p0 has tokens until p1 reaches 5
```

---

## Common Property Types

### 🛡️ Safety Properties
"Bad things never happen" - Verify that the system never enters an unsafe state.

```
G (p_buffer <= 100)                      // Buffer never overflows
G NOT (p_mutex1 > 0 AND p_mutex2 > 0)   // Mutual exclusion
G (p_error = 0)                          // No error state reached
```

### ✅ Liveness Properties
"Good things eventually happen" - Verify that the system makes progress.

```
F (p_goal = 1)        // Goal state eventually reached
G F (p_ready > 0)     // Infinitely often ready
F G (p_stable > 0)    // Eventually permanently stable
```

### 🔄 Response Properties
"Request always leads to response" - Verify request-response patterns.

```
G (p_request > 0 => F (p_response > 0))  // Every request gets response
G (p_send > 0 => F (p_ack > 0))          // Every send gets acknowledgment
```

### ⚖️ Fairness Properties
Verify that processes get fair access to resources.

```
G F (t_process fires)  // Transition fires infinitely often
```

### 🔒 Deadlock Freedom
Verify that the system never enters a deadlock state.

```
G (EX true)  // Always possible to take next step
```

---

## Operators Reference

| Operator | Meaning | Example |
|----------|---------|---------|
| `AND` | Both conditions true | `G (p0 > 0 AND p1 < 5)` |
| `OR` | At least one true | `F (p0 = 0 OR p1 = 0)` |
| `NOT` | Negation | `G NOT (p0 > 10)` |
| `=>` | Implies | `G (p0 > 0 => p1 > 0)` |
| `=`, `!=` | Equality, Inequality | `G (p0 = 5)` |
| `<`, `<=`, `>`, `>=` | Comparison | `G (p0 <= 5)` |

---

## Practical Examples

### Mutual Exclusion
```
G (p_critical <= 1)  // At most 1 process in critical section
```

### Termination
```
F (p_final > 0)  // Termination eventually reached
```

### Capacity Constraints
```
G (p_tokens <= capacity)  // Capacity constraint always respected
```

### Progress
```
G F (p_idle > 0)  // System infinitely often idle
```

### Initialization
```
(p_init > 0) U (p_ready > 0)  // Initialization until ready
```

---

## Usage

When performing verification:

1. Define your system model in the NuSMVGenerator 
2. Specify the temporal logic properties you want to verify
3. Review the generated images to understand the verification outcomes

For more information on temporal logic and model checking, refer to the SMV documentation and formal verification literature.
