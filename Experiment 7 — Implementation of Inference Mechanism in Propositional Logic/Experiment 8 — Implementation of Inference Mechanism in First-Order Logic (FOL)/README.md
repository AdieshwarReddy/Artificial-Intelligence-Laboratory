# Experiment 8: Inference Mechanism in First-Order Logic

## Aim

To implement an inference mechanism in First-Order
Logic using Python and demonstrate knowledge
representation, predicates, variables, substitution,
unification and logical inference.

## Software Requirements

- Python 3.x
- Visual Studio Code or any Python IDE
- Python standard library

No external libraries are required.

## Theory

First-Order Logic (FOL), also known as First-Order
Predicate Logic, is a formal knowledge representation
language used in Artificial Intelligence.

Unlike propositional logic, First-Order Logic
represents individual objects, their properties
and relationships between objects.

It supports variables and quantifiers, making it
more expressive than propositional logic.

## Components of First-Order Logic

### 1. Constants

Constants represent specific objects.

Examples:

    Socrates
    Plato
    Ravi
    Sita

### 2. Variables

Variables represent unspecified objects.

Examples:

    x, y, z

In this implementation, variables begin with "?".

    ?x
    ?y
    ?z

### 3. Predicates

Predicates represent properties of objects
or relationships between objects.

Examples:

    Human(Socrates)
    Mortal(Socrates)
    Parent(Ravi, Sita)

### 4. Functions

Functions map objects to other objects.

Example:

    FatherOf(Ravi)

Function symbols are part of general First-Order
Logic but are not supported by this implementation.

### 5. Logical Connectives

- Negation
- Conjunction
- Disjunction
- Implication
- Biconditional

### 6. Quantifiers

First-Order Logic contains two major quantifiers.

#### Universal Quantifier

Represents a statement that applies to every
object in the domain.

Example:

    For all x, Human(x) -> Mortal(x)

Meaning:

    All humans are mortal.

#### Existential Quantifier

Represents a statement that applies to at least
one object in the domain.

Example:

    There exists x such that Human(x)

Meaning:

    At least one human exists.

The implementation supports universally
quantified definite rules and existential
queries through variable bindings.

It does not implement arbitrary quantified formulas.

## Knowledge Representation

A knowledge base consists of facts and rules.

### Facts

Facts represent statements known to be true.

    Human(Socrates)
    Human(Plato)
    Parent(Ravi, Sita)
    Parent(Sita, Arjun)

### Rules

Rules describe relationships between facts.

    Human(x) -> Mortal(x)

    Parent(x, y) AND Parent(y, z)
        -> Grandparent(x, z)

    Parent(x, y) -> Ancestor(x, y)

    Parent(x, y) AND Ancestor(y, z)
        -> Ancestor(x, z)

Variables in these rules are universally quantified.

## Inference

Inference is the process of deriving new
knowledge from existing facts and rules.

Example:

Given:

    Human(Socrates)

Rule:

    Human(x) -> Mortal(x)

Substitution:

    x = Socrates

Conclusion:

    Mortal(Socrates)

## Substitution

Substitution replaces variables with terms.

Example:

    Human(x)

Substitution:

    {x: Socrates}

Result:

    Human(Socrates)

## Unification

Unification is the process of finding a
substitution that makes two logical expressions
identical.

Example:

    Parent(x, Sita)

    Parent(Ravi, Sita)

Unifier:

    {x: Ravi}

After substitution, both expressions become:

    Parent(Ravi, Sita)

## Most General Unifier

A Most General Unifier (MGU) is a unifier
that imposes no unnecessary substitutions.

Example:

    Knows(x, y)

    Knows(Ravi, z)

One MGU is:

    {x: Ravi, y: z}

## Unification Failure

Unification fails when expressions have:

- Different predicate names.
- Different numbers of arguments.
- Incompatible constants.
- Conflicting variable bindings.

Example:

    Human(Socrates)
    Human(Plato)

These expressions cannot be unified because
Socrates and Plato are distinct constants
in this implementation.

## Generalized Modus Ponens

Generalized Modus Ponens extends Modus Ponens
to First-Order Logic.

Given:

    Human(x) -> Mortal(x)

    Human(Socrates)

The substitution x = Socrates allows us
to infer:

    Mortal(Socrates)

For multiple premises:

    Parent(x, y)
    Parent(y, z)

Rule:

    Parent(x, y) AND Parent(y, z)
        -> Grandparent(x, z)

Conclusion:

    Grandparent(Ravi, Arjun)

## Horn Clauses

A Horn clause contains at most one positive literal.

A definite clause contains exactly one
positive literal.

Example:

    Human(x) -> Mortal(x)

This experiment uses function-free definite
Horn rules with positive premises.

## Forward Chaining

Forward chaining is a data-driven inference
technique.

It begins with known facts and repeatedly
applies rules to derive additional facts.

The process continues until no new facts
can be generated.

## Backward Chaining

Backward chaining is a goal-driven inference
technique.

It begins with a query and searches for
facts and rules that can establish the query.

This experiment uses unification and
forward inference to establish a finite
knowledge base.

Backward chaining is discussed theoretically
but is not implemented.

## Knowledge Base Used

### Initial Facts

    Human(Socrates)
    Human(Plato)
    Parent(Ravi, Sita)
    Parent(Sita, Arjun)
    Parent(Arjun, Meera)
    Student(Arjun)
    Studies(Arjun, AI)

### Rules

Rule 1:

    Human(x) -> Mortal(x)

Rule 2:

    Parent(x, y) AND Parent(y, z)
        -> Grandparent(x, z)

Rule 3:

    Parent(x, y) -> Ancestor(x, y)

Rule 4:

    Parent(x, y) AND Ancestor(y, z)
        -> Ancestor(x, z)

Rule 5:

    Student(x) AND Studies(x, AI)
        -> AIStudent(x)

## Algorithm

1. Start.
2. Define predicates, constants and variables.
3. Initialize the knowledge base with facts.
4. Define universally quantified inference rules.
5. Select a rule.
6. Match its premises with known facts.
7. Find consistent variable substitutions.
8. Apply the substitutions to the conclusion.
9. Add newly inferred facts to the knowledge base.
10. Repeat until no new facts are generated.
11. Accept a query.
12. Match the query against the knowledge base.
13. Display matching facts and variable bindings.
14. Stop.

## Pseudocode

    INFER(Facts, Rules):

        repeat:

            NewFacts = empty set

            for Rule in Rules:

                for Substitution in MatchPremises(
                    Rule, Facts
                ):

                    Conclusion = Substitute(
                        Rule.Head,
                        Substitution
                    )

                    if Conclusion not in Facts:

                        Add Conclusion to NewFacts

            if NewFacts is empty:

                return Facts

            Facts = Facts union NewFacts

## Dry Run

### Inference 1

Fact:

    Human(Socrates)

Rule:

    Human(x) -> Mortal(x)

Substitution:

    x = Socrates

Derived Fact:

    Mortal(Socrates)

### Inference 2

Facts:

    Parent(Ravi, Sita)
    Parent(Sita, Arjun)

Rule:

    Parent(x, y) AND Parent(y, z)
        -> Grandparent(x, z)

Substitution:

    x = Ravi
    y = Sita
    z = Arjun

Derived Fact:

    Grandparent(Ravi, Arjun)

### Inference 3

Facts:

    Parent(Ravi, Sita)
    Ancestor(Sita, Meera)

Rule:

    Parent(x, y) AND Ancestor(y, z)
        -> Ancestor(x, z)

Derived Fact:

    Ancestor(Ravi, Meera)

## Query Processing

Ground query:

    Mortal(Socrates)

Expected result:

    Entailed

Variable query:

    Mortal(?x)

Expected substitutions:

    ?x = Plato
    ?x = Socrates

Relationship query:

    Ancestor(Ravi, ?x)

Expected substitutions:

    ?x = Arjun
    ?x = Meera
    ?x = Sita

## Open-World Assumption

Failure to derive a fact does not necessarily
mean that the fact is false.

For example:

    Mortal(Ravi)

If the knowledge base does not contain
Human(Ravi) or another supporting rule,
Mortal(Ravi) cannot be derived.

The result is reported as:

    Not entailed by the knowledge base.

This is different from proving its negation.

## Complexity Analysis

Let:

- F = Number of known ground facts
- R = Number of inference rules
- B = Maximum number of premises per rule
- A = Maximum predicate arity
- I = Number of inference rounds

The naive premise-matching procedure may
explore up to F^B combinations per rule.

A simplified upper bound for matching is:

    O(I * R * B * A * F^B)

This assumes bounded-size terms and
substitutions.

Sorting facts, copying substitutions and
recording derivations introduce additional
implementation overhead.

General First-Order Logic inference is
not decidable in all cases.

However, this function-free finite-domain
implementation terminates because only
finitely many ground facts can be generated.

## Propositional Logic vs First-Order Logic

| Feature | Propositional Logic | First-Order Logic |
|---------|---------------------|-------------------|
| Basic unit | Proposition | Predicate |
| Objects | Not directly represented | Supported |
| Variables | Not supported | Supported |
| Quantifiers | Not supported | Supported |
| Relations | Limited | Explicitly represented |
| Expressiveness | Lower | Higher |
| Inference | Truth tables and resolution | Unification and other methods |

## Applications

- Expert systems
- Knowledge representation
- Automated theorem proving
- Semantic reasoning
- Intelligent agents
- Rule-based systems
- Natural language understanding
- Knowledge graphs
- Family relationship reasoning

## Advantages

- Represents objects and relationships.
- Supports reusable general rules.
- Enables variable-based queries.
- Supports structured logical reasoning.
- More expressive than propositional logic.

## Limitations

- General FOL inference can be computationally costly.
- Knowledge must be represented explicitly.
- Does not naturally represent uncertainty.
- General FOL inference may not terminate.
- This implementation excludes function terms,
  arbitrary quantifiers, equality and negation.

## Generated Output Files

- knowledge_base.csv
- inference_trace.csv
- query_results.csv

## Result

An inference mechanism for a restricted
fragment of First-Order Logic is implemented
using Python.

Predicates, variables, substitution,
unification and generalized Modus Ponens
are demonstrated through a finite
rule-based knowledge base.

## References

1. Stuart Russell and Peter Norvig,
   Artificial Intelligence: A Modern Approach.

2. Python Documentation:
   https://docs.python.org/3/
