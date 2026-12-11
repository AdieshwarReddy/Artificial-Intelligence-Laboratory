"""
Experiment 7: Inference Mechanism
in Propositional Logic

Features:
- Logical connectives
- Truth table generation
- Logical entailment checking
- Inference rule verification
- Tautology and contradiction detection
- Knowledge base consistency checking
- Counterexample generation
- CSV output
"""

import csv
from itertools import product
from pathlib import Path


OUTPUT_DIR = Path(__file__).resolve().parent / "outputs"


# Logical expression constructors

def NOT(expression):
    return ("NOT", expression)


def AND(left, right):
    return ("AND", left, right)


def OR(left, right):
    return ("OR", left, right)


def IMPLIES(left, right):
    return ("IMPLIES", left, right)


def IFF(left, right):
    return ("IFF", left, right)


# Evaluate a logical expression

def evaluate(expression, model):

    if isinstance(expression, bool):
        return expression

    if isinstance(expression, str):
        return model[expression]

    operator = expression[0]

    if operator == "NOT":
        return not evaluate(expression[1], model)

    left = evaluate(expression[1], model)
    right = evaluate(expression[2], model)

    if operator == "AND":
        return left and right

    if operator == "OR":
        return left or right

    if operator == "IMPLIES":
        return not left or right

    if operator == "IFF":
        return left == right

    raise ValueError(
        f"Unknown logical operator: {operator}"
    )


# Extract propositional variables

def get_symbols(expression):

    if isinstance(expression, bool):
        return set()

    if isinstance(expression, str):
        return {expression}

    symbols = set()

    for operand in expression[1:]:
        symbols.update(get_symbols(operand))

    return symbols


# Generate every possible truth assignment

def generate_models(symbols):

    symbols = sorted(symbols)

    for values in product(
        [True, False],
        repeat=len(symbols)
    ):
        yield dict(zip(symbols, values))


# Convert Boolean values to T or F

def truth_label(value):
    return "T" if value else "F"


# Convert expression into readable notation

def expression_to_string(expression):

    if isinstance(expression, bool):
        return str(expression)

    if isinstance(expression, str):
        return expression

    operator = expression[0]

    if operator == "NOT":
        return (
            "NOT "
            + expression_to_string(expression[1])
        )

    symbols = {
        "AND": "AND",
        "OR": "OR",
        "IMPLIES": "->",
        "IFF": "<->"
    }

    left = expression_to_string(expression[1])
    right = expression_to_string(expression[2])

    return f"({left} {symbols[operator]} {right})"


# Evaluate the entire knowledge base

def evaluate_knowledge_base(knowledge_base, model):

    return all(
        evaluate(sentence, model)
        for sentence in knowledge_base
    )


# Check logical entailment using truth tables

def check_entailment(knowledge_base, query):

    symbols = get_symbols(query)

    for sentence in knowledge_base:
        symbols.update(get_symbols(sentence))

    total_models = 0
    satisfying_models = 0
    counterexample = None

    for model in generate_models(symbols):

        total_models += 1

        if evaluate_knowledge_base(
            knowledge_base,
            model
        ):

            satisfying_models += 1

            if not evaluate(query, model):

                if counterexample is None:
                    counterexample = model.copy()

    return {
        "entailed": counterexample is None,
        "consistent": satisfying_models > 0,
        "total_models": total_models,
        "satisfying_models": satisfying_models,
        "counterexample": counterexample
    }


# Classify logical expressions

def classify_expression(expression):

    symbols = get_symbols(expression)

    true_count = 0
    false_count = 0

    for model in generate_models(symbols):

        if evaluate(expression, model):
            true_count += 1
        else:
            false_count += 1

    if false_count == 0:
        classification = "Tautology"

    elif true_count == 0:
        classification = "Contradiction"

    else:
        classification = "Contingency"

    return {
        "classification": classification,
        "true_models": true_count,
        "false_models": false_count,
        "satisfiable": true_count > 0
    }


# Display and save logical connectives

def display_connective_truth_table():

    print("\n" + "=" * 65)
    print("LOGICAL CONNECTIVES TRUTH TABLE")
    print("=" * 65)

    headers = [
        "P",
        "Q",
        "NOT P",
        "P AND Q",
        "P OR Q",
        "P -> Q",
        "P <-> Q"
    ]

    print(
        "".join(
            f"{header:<10}"
            for header in headers
        )
    )

    rows = []

    for model in generate_models({"P", "Q"}):

        p = model["P"]
        q = model["Q"]

        values = [
            p,
            q,
            evaluate(NOT("P"), model),
            evaluate(AND("P", "Q"), model),
            evaluate(OR("P", "Q"), model),
            evaluate(IMPLIES("P", "Q"), model),
            evaluate(IFF("P", "Q"), model)
        ]

        row = [
            truth_label(value)
            for value in values
        ]

        rows.append(row)

        print(
            "".join(
                f"{value:<10}"
                for value in row
            )
        )

    with open(
        OUTPUT_DIR / "logical_connectives.csv",
        "w",
        newline="",
        encoding="utf-8"
    ) as file:

        writer = csv.writer(file)
        writer.writerow(headers)
        writer.writerows(rows)


# Display knowledge base truth table

def display_knowledge_base_table(
    knowledge_base,
    query
):

    symbols = get_symbols(query)

    for sentence in knowledge_base:
        symbols.update(get_symbols(sentence))

    symbols = sorted(symbols)

    headers = (
        symbols
        + ["KB", "Query"]
    )

    print("\nKnowledge Base Truth Table")
    print("-" * 50)

    print(
        "".join(
            f"{header:<10}"
            for header in headers
        )
    )

    with open(
        OUTPUT_DIR / "knowledge_base_truth_table.csv",
        "w",
        newline="",
        encoding="utf-8"
    ) as file:

        writer = csv.writer(file)
        writer.writerow(headers)

        for model in generate_models(symbols):

            values = [
                model[symbol]
                for symbol in symbols
            ]

            values.append(
                evaluate_knowledge_base(
                    knowledge_base,
                    model
                )
            )

            values.append(
                evaluate(query, model)
            )

            row = [
                truth_label(value)
                for value in values
            ]

            writer.writerow(row)

            print(
                "".join(
                    f"{value:<10}"
                    for value in row
                )
            )


# Display inference result

def display_inference_result(
    name,
    knowledge_base,
    query
):

    print("\n" + "=" * 55)
    print(name.upper())
    print("=" * 55)

    print("Premises:")

    for sentence in knowledge_base:
        print(
            " -",
            expression_to_string(sentence)
        )

    print(
        "\nQuery:",
        expression_to_string(query)
    )

    result = check_entailment(
        knowledge_base,
        query
    )

    print(
        "Total Models:",
        result["total_models"]
    )

    print(
        "Satisfying Models:",
        result["satisfying_models"]
    )

    print(
        "Knowledge Base Consistent:",
        result["consistent"]
    )

    if not result["consistent"]:

        print(
            "Result: Inconsistent knowledge base."
        )

        print(
            "Classical entailment is vacuously true."
        )

    elif result["entailed"]:

        print(
            "Result: Query is logically entailed."
        )

    else:

        print(
            "Result: Query is not logically entailed."
        )

        print(
            "Counterexample:",
            result["counterexample"]
        )

    return result


# Demonstrate inference rules

def demonstrate_inference_rules():

    p = "P"
    q = "Q"
    r = "R"

    experiments = [

        (
            "Modus Ponens",
            [p, IMPLIES(p, q)],
            q
        ),

        (
            "Modus Tollens",
            [IMPLIES(p, q), NOT(q)],
            NOT(p)
        ),

        (
            "Hypothetical Syllogism",
            [IMPLIES(p, q), IMPLIES(q, r)],
            IMPLIES(p, r)
        ),

        (
            "Disjunctive Syllogism",
            [OR(p, q), NOT(p)],
            q
        ),

        (
            "Conjunction Introduction",
            [p, q],
            AND(p, q)
        ),

        (
            "Conjunction Elimination",
            [AND(p, q)],
            p
        ),

        (
            "Resolution",
            [OR(p, q), OR(NOT(p), r)],
            OR(q, r)
        ),

        (
            "Affirming the Consequent",
            [IMPLIES(p, q), q],
            p
        ),

        (
            "Denying the Antecedent",
            [IMPLIES(p, q), NOT(p)],
            NOT(q)
        ),

        (
            "Inconsistent Knowledge Base",
            [p, NOT(p)],
            q
        )
    ]

    records = []

    for name, knowledge_base, query in experiments:

        result = display_inference_result(
            name,
            knowledge_base,
            query
        )

        records.append({
            "Rule": name,
            "Query": expression_to_string(query),
            "Entailed": result["entailed"],
            "Consistent": result["consistent"],
            "Total_Models": result["total_models"],
            "Satisfying_Models": (
                result["satisfying_models"]
            ),
            "Counterexample": (
                result["counterexample"]
            )
        })

    return records


# Demonstrate expression classification

def demonstrate_classification():

    expressions = [
        OR("P", NOT("P")),
        AND("P", NOT("P")),
        AND("P", "Q"),
        IMPLIES("P", "P"),
        IFF("P", "Q")
    ]

    print("\n" + "=" * 55)
    print("LOGICAL EXPRESSION CLASSIFICATION")
    print("=" * 55)

    for expression in expressions:

        result = classify_expression(expression)

        print(
            "\nExpression:",
            expression_to_string(expression)
        )

        print(
            "Classification:",
            result["classification"]
        )

        print(
            "True Models:",
            result["true_models"]
        )

        print(
            "False Models:",
            result["false_models"]
        )

        print(
            "Satisfiable:",
            result["satisfiable"]
        )


# Demonstrate knowledge-based reasoning

def demonstrate_knowledge_base():

    print("\n" + "=" * 55)
    print("KNOWLEDGE-BASED REASONING")
    print("=" * 55)

    print("P: It is raining.")
    print("Q: The ground is wet.")
    print("R: The ground is slippery.")

    knowledge_base = [
        "P",
        IMPLIES("P", "Q"),
        IMPLIES("Q", "R")
    ]

    query = "R"

    display_knowledge_base_table(
        knowledge_base,
        query
    )

    result = display_inference_result(
        "Rain and Ground Conditions",
        knowledge_base,
        query
    )

    if result["consistent"] and result["entailed"]:
        print(
            "\nConclusion: "
            "The ground is slippery."
        )

    return {
        "Rule": "Knowledge-Based Reasoning",
        "Query": query,
        "Entailed": result["entailed"],
        "Consistent": result["consistent"],
        "Total_Models": result["total_models"],
        "Satisfying_Models": (
            result["satisfying_models"]
        ),
        "Counterexample": (
            result["counterexample"]
        )
    }


# Save inference results

def save_inference_results(records):

    fields = [
        "Rule",
        "Query",
        "Entailed",
        "Consistent",
        "Total_Models",
        "Satisfying_Models",
        "Counterexample"
    ]

    with open(
        OUTPUT_DIR / "inference_results.csv",
        "w",
        newline="",
        encoding="utf-8"
    ) as file:

        writer = csv.DictWriter(
            file,
            fieldnames=fields
        )

        writer.writeheader()
        writer.writerows(records)


# Verify core logical operations

def run_tests():

    assert evaluate(
        IMPLIES("P", "Q"),
        {"P": True, "Q": False}
    ) is False

    assert evaluate(
        IMPLIES("P", "Q"),
        {"P": False, "Q": False}
    ) is True

    assert check_entailment(
        ["P", IMPLIES("P", "Q")],
        "Q"
    )["entailed"] is True

    assert check_entailment(
        [IMPLIES("P", "Q"), "Q"],
        "P"
    )["entailed"] is False

    assert check_entailment(
        ["P", NOT("P")],
        "Q"
    )["consistent"] is False

    assert classify_expression(
        OR("P", NOT("P"))
    )["classification"] == "Tautology"

    assert classify_expression(
        AND("P", NOT("P"))
    )["classification"] == "Contradiction"

    assert classify_expression(
        AND("P", "Q")
    )["classification"] == "Contingency"

    print("\nAll 8 built-in assertions passed.")


# Main program

def main():

    OUTPUT_DIR.mkdir(
        parents=True,
        exist_ok=True
    )

    print("=" * 65)
    print("PROPOSITIONAL LOGIC INFERENCE MECHANISM")
    print("=" * 65)

    run_tests()

    display_connective_truth_table()

    records = demonstrate_inference_rules()

    demonstrate_classification()

    knowledge_result = demonstrate_knowledge_base()

    records.append(knowledge_result)

    save_inference_results(records)

    print("\n" + "=" * 55)
    print("EXPERIMENT SUMMARY")
    print("=" * 55)

    print("Logical connectives demonstrated.")
    print("Inference rules verified.")
    print("Invalid inference patterns identified.")
    print("Logical expressions classified.")
    print("Knowledge base entailment checked.")

    print(
        "\nOutput files saved in:",
        OUTPUT_DIR
    )


if __name__ == "__main__":
    main()
