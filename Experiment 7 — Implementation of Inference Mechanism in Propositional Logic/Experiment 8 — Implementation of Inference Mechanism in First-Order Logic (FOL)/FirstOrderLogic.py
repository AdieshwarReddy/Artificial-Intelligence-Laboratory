"""
Experiment 8: Inference Mechanism in First-Order Logic

Supports:
- Predicates and constants
- Variables and substitutions
- Function-free unification
- Definite Horn rules
- Generalized Modus Ponens
- Knowledge base inference
- Variable-based queries
- CSV output
"""

import csv
from dataclasses import dataclass
from pathlib import Path


OUTPUT_DIR = Path(__file__).resolve().parent / "outputs"


# Predicate representation

@dataclass(frozen=True)
class Predicate:
    name: str
    arguments: tuple

    def __str__(self):
        arguments = ", ".join(self.arguments)
        return f"{self.name}({arguments})"


# Rule representation

@dataclass(frozen=True)
class Rule:
    name: str
    premises: tuple
    conclusion: Predicate

    def __str__(self):
        premises = " AND ".join(
            str(premise) for premise in self.premises
        )
        return f"{premises} -> {self.conclusion}"


# Create a predicate

def atom(name, *arguments):
    return Predicate(name, tuple(arguments))


# Identify variables

def is_variable(term):
    return isinstance(term, str) and term.startswith("?")


# Resolve chained variable substitutions

def resolve(term, substitution):
    while is_variable(term) and term in substitution:
        replacement = substitution[term]

        if replacement == term:
            break

        term = replacement

    return term


# Unify two individual terms

def unify_terms(first, second, substitution):
    first = resolve(first, substitution)
    second = resolve(second, substitution)

    if first == second:
        return substitution

    if is_variable(first):
        substitution[first] = second
        return substitution

    if is_variable(second):
        substitution[second] = first
        return substitution

    return None


# Unify two predicates

def unify(first, second, substitution=None):
    if first.name != second.name:
        return None

    if len(first.arguments) != len(second.arguments):
        return None

    current = (
        {}
        if substitution is None
        else substitution.copy()
    )

    for first_term, second_term in zip(
        first.arguments,
        second.arguments
    ):
        current = unify_terms(
            first_term,
            second_term,
            current
        )

        if current is None:
            return None

    return {
        variable: resolve(value, current)
        for variable, value in current.items()
    }


# Apply substitution to a predicate

def substitute(predicate, substitution):
    return Predicate(
        predicate.name,
        tuple(
            resolve(argument, substitution)
            for argument in predicate.arguments
        )
    )


# Check whether a predicate contains only constants

def is_ground(predicate):
    return all(
        not is_variable(argument)
        for argument in predicate.arguments
    )


# Validate rules

def validate_rule(rule):
    premise_variables = {
        argument
        for premise in rule.premises
        for argument in premise.arguments
        if is_variable(argument)
    }

    conclusion_variables = {
        argument
        for argument in rule.conclusion.arguments
        if is_variable(argument)
    }

    if not conclusion_variables.issubset(
        premise_variables
    ):
        raise ValueError(
            "Every conclusion variable must "
            "appear in a rule premise."
        )


# Match multiple premises against known facts

def match_premises(
    premises,
    facts,
    substitution=None,
    index=0,
    matched_facts=()
):
    if substitution is None:
        substitution = {}

    if index == len(premises):
        yield substitution, matched_facts
        return

    current_premise = substitute(
        premises[index],
        substitution
    )

    for fact in facts:
        result = unify(
            current_premise,
            fact,
            substitution
        )

        if result is not None:
            yield from match_premises(
                premises,
                facts,
                result,
                index + 1,
                matched_facts + (fact,)
            )


# Derive new facts using generalized Modus Ponens

def infer_facts(initial_facts, rules):
    facts = set(initial_facts)

    if not all(is_ground(fact) for fact in facts):
        raise ValueError(
            "Initial facts must contain only constants."
        )

    for rule in rules:
        validate_rule(rule)

    trace = []
    round_number = 0

    while True:
        round_number += 1

        snapshot = sorted(facts, key=str)
        new_facts = set()

        for rule in rules:
            for substitution, supporting_facts in (
                match_premises(
                    rule.premises,
                    snapshot
                )
            ):
                conclusion = substitute(
                    rule.conclusion,
                    substitution
                )

                if not is_ground(conclusion):
                    continue

                if (
                    conclusion not in facts
                    and conclusion not in new_facts
                ):
                    new_facts.add(conclusion)

                    trace.append({
                        "round": round_number,
                        "rule": rule.name,
                        "supporting_facts": supporting_facts,
                        "substitution": substitution.copy(),
                        "conclusion": conclusion
                    })

        if not new_facts:
            break

        facts.update(new_facts)

    return facts, trace


# Query the inferred knowledge base

def query_knowledge_base(query, facts):
    matches = []

    variables = sorted({
        argument
        for argument in query.arguments
        if is_variable(argument)
    })

    for fact in sorted(facts, key=str):
        substitution = unify(query, fact)

        if substitution is not None:
            bindings = {
                variable: resolve(
                    variable,
                    substitution
                )
                for variable in variables
            }

            matches.append({
                "fact": fact,
                "bindings": bindings
            })

    return matches


# Create example knowledge base

def create_knowledge_base():
    facts = {
        atom("Human", "Socrates"),
        atom("Human", "Plato"),
        atom("Parent", "Ravi", "Sita"),
        atom("Parent", "Sita", "Arjun"),
        atom("Parent", "Arjun", "Meera"),
        atom("Student", "Arjun"),
        atom("Studies", "Arjun", "AI")
    }

    rules = [
        Rule(
            "Human implies Mortal",
            (
                atom("Human", "?x"),
            ),
            atom("Mortal", "?x")
        ),

        Rule(
            "Grandparent Rule",
            (
                atom("Parent", "?x", "?y"),
                atom("Parent", "?y", "?z")
            ),
            atom("Grandparent", "?x", "?z")
        ),

        Rule(
            "Direct Ancestor Rule",
            (
                atom("Parent", "?x", "?y"),
            ),
            atom("Ancestor", "?x", "?y")
        ),

        Rule(
            "Recursive Ancestor Rule",
            (
                atom("Parent", "?x", "?y"),
                atom("Ancestor", "?y", "?z")
            ),
            atom("Ancestor", "?x", "?z")
        ),

        Rule(
            "AI Student Rule",
            (
                atom("Student", "?x"),
                atom("Studies", "?x", "AI")
            ),
            atom("AIStudent", "?x")
        )
    ]

    return facts, rules


# Demonstrate unification

def demonstrate_unification():
    examples = [
        (
            atom("Human", "?x"),
            atom("Human", "Socrates")
        ),
        (
            atom("Parent", "?x", "Sita"),
            atom("Parent", "Ravi", "?y")
        ),
        (
            atom("Human", "Socrates"),
            atom("Human", "Plato")
        ),
        (
            atom("Parent", "?x", "?x"),
            atom("Parent", "Ravi", "Sita")
        ),
        (
            atom("Human", "?x"),
            atom("Mortal", "?x")
        )
    ]

    print("\n" + "=" * 60)
    print("UNIFICATION DEMONSTRATION")
    print("=" * 60)

    for first, second in examples:
        result = unify(first, second)

        print("\nExpression 1:", first)
        print("Expression 2:", second)

        if result is None:
            print("Unification: Failed")
        else:
            print("Unification: Successful")
            print("Substitution:", result)
            print(
                "Unified Expression:",
                substitute(first, result)
            )


# Display facts and rules

def display_knowledge_base(facts, rules):
    print("\nINITIAL FACTS")
    print("-" * 45)

    for fact in sorted(facts, key=str):
        print(fact)

    print("\nINFERENCE RULES")
    print("-" * 45)

    for index, rule in enumerate(rules, start=1):
        print(f"Rule {index}: {rule}")


# Display inference trace

def display_inference_trace(trace):
    print("\n" + "=" * 60)
    print("INFERENCE TRACE")
    print("=" * 60)

    for step in trace:
        print("\nRound:", step["round"])
        print("Rule:", step["rule"])

        print(
            "Supporting Facts:",
            ", ".join(
                str(fact)
                for fact in step["supporting_facts"]
            )
        )

        print("Substitution:", step["substitution"])
        print("Derived Fact:", step["conclusion"])


# Display query results

def display_query(query, facts):
    print("\nQuery:", query)

    matches = query_knowledge_base(query, facts)

    if not matches:
        print("Result: Not entailed by the knowledge base.")
        return matches

    print("Result: Entailed")
    print("Number of Matches:", len(matches))

    for match in matches:
        print("Matching Fact:", match["fact"])

        if match["bindings"]:
            print("Bindings:", match["bindings"])

    return matches


# Save knowledge base

def save_knowledge_base(initial_facts, final_facts):
    with open(
        OUTPUT_DIR / "knowledge_base.csv",
        "w",
        newline="",
        encoding="utf-8"
    ) as file:
        writer = csv.writer(file)

        writer.writerow([
            "Fact",
            "Predicate",
            "Arguments",
            "Source"
        ])

        for fact in sorted(final_facts, key=str):
            writer.writerow([
                str(fact),
                fact.name,
                ", ".join(fact.arguments),
                (
                    "Initial"
                    if fact in initial_facts
                    else "Inferred"
                )
            ])


# Save inference trace

def save_inference_trace(trace):
    with open(
        OUTPUT_DIR / "inference_trace.csv",
        "w",
        newline="",
        encoding="utf-8"
    ) as file:
        writer = csv.writer(file)

        writer.writerow([
            "Round",
            "Rule",
            "Supporting_Facts",
            "Substitution",
            "Derived_Fact"
        ])

        for step in trace:
            writer.writerow([
                step["round"],
                step["rule"],
                "; ".join(
                    str(fact)
                    for fact in step["supporting_facts"]
                ),
                step["substitution"],
                str(step["conclusion"])
            ])


# Save query results

def save_query_results(records):
    with open(
        OUTPUT_DIR / "query_results.csv",
        "w",
        newline="",
        encoding="utf-8"
    ) as file:
        writer = csv.writer(file)

        writer.writerow([
            "Query",
            "Entailed",
            "Matching_Fact",
            "Bindings"
        ])

        for query, matches in records:
            if not matches:
                writer.writerow([
                    str(query),
                    False,
                    "",
                    ""
                ])
                continue

            for match in matches:
                writer.writerow([
                    str(query),
                    True,
                    str(match["fact"]),
                    match["bindings"]
                ])


# Parse a simple custom predicate query

def parse_query(text):
    text = text.strip()

    if "(" not in text or not text.endswith(")"):
        raise ValueError(
            "Use predicate syntax such as Human(Socrates)."
        )

    name, arguments = text.split("(", 1)
    name = name.strip()

    if not name.isidentifier():
        raise ValueError("Invalid predicate name.")

    arguments = arguments[:-1].strip()

    terms = (
        tuple(
            argument.strip()
            for argument in arguments.split(",")
        )
        if arguments
        else ()
    )

    for term in terms:
        identifier = (
            term[1:]
            if term.startswith("?")
            else term
        )

        if not identifier.isidentifier():
            raise ValueError(
                "Only simple constants and variables "
                "are supported."
            )

    return atom(name, *terms)


# Built-in verification tests

def run_tests():
    assert unify(
        atom("Human", "?x"),
        atom("Human", "Socrates")
    ) == {"?x": "Socrates"}

    assert unify(
        atom("Human", "Socrates"),
        atom("Human", "Plato")
    ) is None

    assert unify(
        atom("Parent", "?x", "?x"),
        atom("Parent", "Ravi", "Sita")
    ) is None

    assert unify(
        atom("Human", "?x"),
        atom("Mortal", "?x")
    ) is None

    assert unify(
        atom("Human", "?x"),
        atom("Human", "Ravi", "Sita")
    ) is None

    initial_facts, rules = create_knowledge_base()
    facts, trace = infer_facts(initial_facts, rules)

    assert atom("Mortal", "Socrates") in facts

    assert atom(
        "Grandparent", "Ravi", "Arjun"
    ) in facts

    assert atom(
        "Ancestor", "Ravi", "Meera"
    ) in facts

    assert atom("Mortal", "Ravi") not in facts

    assert len(facts) == 18

    assert len(trace) == 11

    assert len(
        query_knowledge_base(
            atom("Mortal", "?x"),
            facts
        )
    ) == 2

    print("All 12 built-in assertions passed.")


# Main program

def main():
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

    print("=" * 60)
    print("FIRST-ORDER LOGIC INFERENCE MECHANISM")
    print("=" * 60)

    run_tests()

    demonstrate_unification()

    initial_facts, rules = create_knowledge_base()

    display_knowledge_base(initial_facts, rules)

    final_facts, trace = infer_facts(
        initial_facts,
        rules
    )

    display_inference_trace(trace)

    print("\n" + "=" * 60)
    print("FINAL KNOWLEDGE BASE")
    print("=" * 60)

    for fact in sorted(final_facts, key=str):
        print(fact)

    queries = [
        atom("Mortal", "Socrates"),
        atom("Mortal", "?x"),
        atom("Grandparent", "Ravi", "Arjun"),
        atom("Grandparent", "?x", "?y"),
        atom("Ancestor", "Ravi", "Meera"),
        atom("Ancestor", "Ravi", "?x"),
        atom("AIStudent", "Arjun"),
        atom("Mortal", "Ravi")
    ]

    records = []

    print("\n" + "=" * 60)
    print("QUERY RESULTS")
    print("=" * 60)

    for query in queries:
        matches = display_query(
            query,
            final_facts
        )

        records.append((query, matches))

    save_knowledge_base(
        initial_facts,
        final_facts
    )

    save_inference_trace(trace)
    save_query_results(records)

    print("\n" + "=" * 60)
    print("EXPERIMENT SUMMARY")
    print("=" * 60)

    print("Initial Facts:", len(initial_facts))
    print("Inference Rules:", len(rules))

    print(
        "Newly Derived Facts:",
        len(final_facts - initial_facts)
    )

    print("Final Facts:", len(final_facts))

    print(
        "Productive Inference Rounds:",
        max(
            (step["round"] for step in trace),
            default=0
        )
    )

    print("\nOutput files saved in:", OUTPUT_DIR)

    # Interactive query processing

    print("\nCUSTOM QUERY MODE")
    print("Example: Ancestor(Ravi, ?x)")
    print("Type exit to terminate.")

    while True:
        text = input("\nEnter query: ").strip()

        if text.lower() == "exit":
            print("Program terminated.")
            break

        try:
            query = parse_query(text)

            matches = display_query(
                query,
                final_facts
            )

            records.append((query, matches))
            save_query_results(records)

        except ValueError as error:
            print("Error:", error)


if __name__ == "__main__":
    main()
