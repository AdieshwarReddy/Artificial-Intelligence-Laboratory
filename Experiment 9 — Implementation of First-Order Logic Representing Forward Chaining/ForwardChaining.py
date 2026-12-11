"""
Experiment 9: First-Order Logic Representing
Forward Chaining

Features:
- Predicate-based knowledge representation
- Variable substitution
- Rule matching
- Forward chaining
- Fixed-point detection
- Inference trace
- Query processing
- Recursive rule verification
- CSV output
"""

import csv
from pathlib import Path
from dataclasses import dataclass


OUTPUT_DIR = Path(__file__).resolve().parent / "outputs"


# Predicate representation

@dataclass(frozen=True)
class Predicate:
    name: str
    arguments: tuple

    def __str__(self):
        return (
            f"{self.name}"
            f"({', '.join(self.arguments)})"
        )


# Rule representation

@dataclass(frozen=True)
class Rule:
    name: str
    premises: tuple
    conclusion: Predicate

    def __str__(self):
        body = " AND ".join(
            str(premise) for premise in self.premises
        )
        return f"{body} -> {self.conclusion}"


# Create predicate

def atom(name, *arguments):
    return Predicate(name, tuple(arguments))


# Identify variable

def is_variable(term):
    return term.startswith("?")


# Check whether a fact is ground

def is_ground(predicate):
    return all(
        not is_variable(term)
        for term in predicate.arguments
    )


# Match a predicate pattern with a ground fact

def match_atom(pattern, fact, substitution=None):
    if pattern.name != fact.name:
        return None

    if len(pattern.arguments) != len(fact.arguments):
        return None

    if not is_ground(fact):
        raise ValueError("Facts must be ground.")

    bindings = (
        {} if substitution is None
        else substitution.copy()
    )

    for pattern_term, fact_term in zip(
        pattern.arguments,
        fact.arguments
    ):
        if is_variable(pattern_term):
            if pattern_term in bindings:
                if bindings[pattern_term] != fact_term:
                    return None
            else:
                bindings[pattern_term] = fact_term

        elif pattern_term != fact_term:
            return None

    return bindings


# Apply variable substitutions

def substitute(predicate, bindings):
    return Predicate(
        predicate.name,
        tuple(
            bindings.get(term, term)
            for term in predicate.arguments
        )
    )


# Validate rule safety

def validate_rule(rule):
    body_variables = {
        term
        for premise in rule.premises
        for term in premise.arguments
        if is_variable(term)
    }

    head_variables = {
        term
        for term in rule.conclusion.arguments
        if is_variable(term)
    }

    if not head_variables.issubset(body_variables):
        raise ValueError(
            f"Unsafe rule: {rule.name}"
        )


# Index facts by predicate name and arity

def build_fact_index(facts):
    index = {}

    for fact in sorted(facts, key=str):
        key = (
            fact.name,
            len(fact.arguments)
        )

        index.setdefault(key, []).append(fact)

    return index


# Match all premises of an inference rule

def match_premises(
    premises,
    fact_index,
    position=0,
    bindings=None,
    supporting_facts=()
):
    if bindings is None:
        bindings = {}

    if position == len(premises):
        yield bindings, supporting_facts
        return

    premise = premises[position]

    key = (
        premise.name,
        len(premise.arguments)
    )

    candidates = fact_index.get(key, [])

    for fact in candidates:
        result = match_atom(
            premise,
            fact,
            bindings
        )

        if result is not None:
            yield from match_premises(
                premises,
                fact_index,
                position + 1,
                result,
                supporting_facts + (fact,)
            )


# Forward chaining inference engine

def forward_chaining(initial_facts, rules):
    facts = set(initial_facts)

    if not all(is_ground(fact) for fact in facts):
        raise ValueError(
            "Initial facts must be ground."
        )

    for rule in rules:
        validate_rule(rule)

    trace = []

    round_summary = [{
        "round": 0,
        "new_facts": 0,
        "total_facts": len(facts)
    }]

    round_number = 0

    while True:
        round_number += 1

        # Rules use the facts available
        # at the beginning of this round.

        fact_index = build_fact_index(facts)
        new_facts = set()

        for rule in rules:
            for bindings, supporting_facts in (
                match_premises(
                    rule.premises,
                    fact_index
                )
            ):
                conclusion = substitute(
                    rule.conclusion,
                    bindings
                )

                if not is_ground(conclusion):
                    raise ValueError(
                        "Conclusion must be ground."
                    )

                if (
                    conclusion not in facts
                    and conclusion not in new_facts
                ):
                    new_facts.add(conclusion)

                    trace.append({
                        "round": round_number,
                        "rule": rule.name,
                        "premises": supporting_facts,
                        "bindings": bindings.copy(),
                        "conclusion": conclusion
                    })

        facts.update(new_facts)

        round_summary.append({
            "round": round_number,
            "new_facts": len(new_facts),
            "total_facts": len(facts)
        })

        # Fixed-point detection

        if not new_facts:
            break

    return {
        "facts": facts,
        "trace": trace,
        "round_summary": round_summary
    }


# Query the knowledge base

def query_knowledge_base(query, facts):
    matches = []

    for fact in sorted(facts, key=str):
        bindings = match_atom(query, fact)

        if bindings is not None:
            matches.append({
                "fact": fact,
                "bindings": bindings
            })

    return matches


# Create the classical criminal example

def create_knowledge_base():
    facts = {
        atom("American", "West"),
        atom("Missile", "M1"),
        atom("Owns", "Nono", "M1"),
        atom("Enemy", "Nono", "America")
    }

    rules = [
        Rule(
            "Criminal Rule",
            (
                atom("American", "?x"),
                atom("Weapon", "?y"),
                atom("Sells", "?x", "?y", "?z"),
                atom("Hostile", "?z")
            ),
            atom("Criminal", "?x")
        ),

        Rule(
            "Weapon Rule",
            (
                atom("Missile", "?x"),
            ),
            atom("Weapon", "?x")
        ),

        Rule(
            "Hostile Nation Rule",
            (
                atom("Enemy", "?x", "America"),
            ),
            atom("Hostile", "?x")
        ),

        Rule(
            "Missile Sale Rule",
            (
                atom("Missile", "?x"),
                atom("Owns", "Nono", "?x")
            ),
            atom("Sells", "West", "?x", "Nono")
        )
    ]

    return facts, rules


# Display initial facts and rules

def display_knowledge_base(facts, rules):
    print("\nINITIAL FACTS")
    print("-" * 50)

    for fact in sorted(facts, key=str):
        print(fact)

    print("\nINFERENCE RULES")
    print("-" * 50)

    for index, rule in enumerate(rules, start=1):
        print(f"\nRule {index}: {rule.name}")
        print(rule)


# Display forward chaining inference trace

def display_trace(result):
    print("\n" + "=" * 60)
    print("FORWARD CHAINING INFERENCE TRACE")
    print("=" * 60)

    for summary in result["round_summary"][1:]:
        round_number = summary["round"]

        print(f"\nINFERENCE ROUND {round_number}")
        print("-" * 50)

        for step in result["trace"]:
            if step["round"] != round_number:
                continue

            print("\nRule Fired:", step["rule"])

            print(
                "Supporting Facts:",
                ", ".join(
                    str(fact)
                    for fact in step["premises"]
                )
            )

            print("Substitution:", step["bindings"])
            print("New Fact:", step["conclusion"])

        print("\nNew Facts:", summary["new_facts"])
        print("Total Facts:", summary["total_facts"])

        if summary["new_facts"] == 0:
            print("Fixed point reached.")
            print("No additional facts can be derived.")


# Display query results

def display_query(query, facts):
    print("\nQuery:", query)

    matches = query_knowledge_base(query, facts)

    if not matches:
        print("Result: Not entailed.")
        return matches

    print("Result: Entailed")
    print("Number of Matches:", len(matches))

    for match in matches:
        print("Matching Fact:", match["fact"])

        if match["bindings"]:
            print("Bindings:", match["bindings"])

    return matches


# Explain the derivation of a ground fact

def explain_fact(
    fact,
    initial_facts,
    trace,
    depth=0
):
    indent = "    " * depth

    if fact in initial_facts:
        print(f"{indent}{fact} [Initial Fact]")
        return

    for step in trace:
        if step["conclusion"] == fact:
            print(
                f"{indent}{fact} "
                f"[{step['rule']}]"
            )

            for premise in step["premises"]:
                explain_fact(
                    premise,
                    initial_facts,
                    trace,
                    depth + 1
                )

            return

    print(f"{indent}{fact} [Not Derived]")


# Save initial facts

def save_initial_facts(facts):
    with open(
        OUTPUT_DIR / "initial_facts.csv",
        "w",
        newline="",
        encoding="utf-8"
    ) as file:
        writer = csv.writer(file)
        writer.writerow(["Fact"])

        for fact in sorted(facts, key=str):
            writer.writerow([str(fact)])


# Save final knowledge base

def save_final_facts(initial_facts, final_facts):
    with open(
        OUTPUT_DIR / "final_knowledge_base.csv",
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

def save_trace(trace):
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
                    for fact in step["premises"]
                ),
                step["bindings"],
                str(step["conclusion"])
            ])


# Save round summary

def save_round_summary(summary):
    with open(
        OUTPUT_DIR / "round_summary.csv",
        "w",
        newline="",
        encoding="utf-8"
    ) as file:
        writer = csv.DictWriter(
            file,
            fieldnames=[
                "round",
                "new_facts",
                "total_facts"
            ]
        )

        writer.writeheader()
        writer.writerows(summary)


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


# Parse custom queries

def parse_query(text):
    text = text.strip()

    if "(" not in text or not text.endswith(")"):
        raise ValueError(
            "Use syntax such as Criminal(West)."
        )

    name, arguments = text.split("(", 1)
    name = name.strip()

    if not name.isidentifier():
        raise ValueError("Invalid predicate name.")

    arguments = arguments[:-1].strip()

    terms = (
        tuple(
            term.strip()
            for term in arguments.split(",")
        )
        if arguments
        else ()
    )

    for term in terms:
        identifier = (
            term[1:]
            if is_variable(term)
            else term
        )

        if not identifier.isidentifier():
            raise ValueError(
                "Invalid constant or variable."
            )

    return atom(name, *terms)


# Verify the inference engine

def run_tests():
    initial_facts, rules = create_knowledge_base()

    result = forward_chaining(
        initial_facts,
        rules
    )

    facts = result["facts"]

    assert atom("Weapon", "M1") in facts

    assert atom("Hostile", "Nono") in facts

    assert atom(
        "Sells", "West", "M1", "Nono"
    ) in facts

    assert atom("Criminal", "West") in facts

    assert atom("Criminal", "Nono") not in facts

    assert len(facts) == 8

    assert len(result["trace"]) == 4

    assert [
        row["new_facts"]
        for row in result["round_summary"]
    ] == [0, 3, 1, 0]

    assert match_atom(
        atom("Parent", "?x", "?x"),
        atom("Parent", "Ravi", "Sita")
    ) is None

    assert len(
        query_knowledge_base(
            atom("Criminal", "?x"),
            facts
        )
    ) == 1

    # Verify recursive inference

    recursive_facts = {
        atom("Parent", "A", "B"),
        atom("Parent", "B", "C"),
        atom("Parent", "C", "D")
    }

    recursive_rules = [
        Rule(
            "Direct Ancestor",
            (atom("Parent", "?x", "?y"),),
            atom("Ancestor", "?x", "?y")
        ),

        Rule(
            "Indirect Ancestor",
            (
                atom("Parent", "?x", "?y"),
                atom("Ancestor", "?y", "?z")
            ),
            atom("Ancestor", "?x", "?z")
        )
    ]

    recursive_result = forward_chaining(
        recursive_facts,
        recursive_rules
    )

    assert atom(
        "Ancestor", "A", "D"
    ) in recursive_result["facts"]

    # Verify termination with a cyclic rule

    cyclic_result = forward_chaining(
        {atom("Known", "A")},
        [
            Rule(
                "Self Rule",
                (atom("Known", "?x"),),
                atom("Known", "?x")
            )
        ]
    )

    assert len(cyclic_result["facts"]) == 1

    print("All 12 built-in assertions passed.")


# Main program

def main():
    OUTPUT_DIR.mkdir(
        parents=True,
        exist_ok=True
    )

    print("=" * 60)
    print("FIRST-ORDER LOGIC USING FORWARD CHAINING")
    print("=" * 60)

    run_tests()

    initial_facts, rules = create_knowledge_base()

    display_knowledge_base(
        initial_facts,
        rules
    )

    result = forward_chaining(
        initial_facts,
        rules
    )

    final_facts = result["facts"]

    display_trace(result)

    print("\n" + "=" * 60)
    print("FINAL KNOWLEDGE BASE")
    print("=" * 60)

    for fact in sorted(final_facts, key=str):
        print(fact)

    queries = [
        atom("Criminal", "West"),
        atom("Criminal", "?x"),
        atom("Criminal", "Nono"),
        atom("Weapon", "M1"),
        atom("Hostile", "?x"),
        atom("Sells", "?x", "?y", "?z")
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

    print("\n" + "=" * 60)
    print("GOAL DERIVATION")
    print("=" * 60)

    goal = atom("Criminal", "West")

    explain_fact(
        goal,
        initial_facts,
        result["trace"]
    )

    save_initial_facts(initial_facts)

    save_final_facts(
        initial_facts,
        final_facts
    )

    save_trace(result["trace"])

    save_round_summary(
        result["round_summary"]
    )

    save_query_results(records)

    print("\n" + "=" * 60)
    print("EXPERIMENT SUMMARY")
    print("=" * 60)

    print("Initial Facts:", len(initial_facts))
    print("Inference Rules:", len(rules))

    print(
        "Derived Facts:",
        len(final_facts - initial_facts)
    )

    print("Final Facts:", len(final_facts))

    print(
        "Productive Rounds:",
        sum(
            row["new_facts"] > 0
            for row in result["round_summary"]
        )
    )

    print("Goal Entailed:", goal in final_facts)

    print("\nOutput files saved in:", OUTPUT_DIR)

    print("\nCUSTOM QUERY MODE")
    print("Example: Criminal(?x)")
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
