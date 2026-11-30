from mlxtend.frequent_patterns import (
    apriori,
    association_rules,
)


def generate_rules(df, min_support=0.02):
    basket = (
        df.groupby(["transaction", "item"])
        .size()
        .unstack(fill_value=0)
        .gt(0)
    )

    frequent_items = apriori(
        basket,
        min_support=min_support,
        use_colnames=True,
        max_len=3,
    )

    if frequent_items.empty:
        return frequent_items

    if frequent_items["itemsets"].map(len).max() < 2:
        return frequent_items.iloc[0:0]

    rules = association_rules(
        frequent_items,
        metric="lift",
        min_threshold=1.0,
    )

    if rules.empty:
        return rules

    rules = rules[
        ["antecedents", "consequents",
         "support", "confidence", "lift"]
    ].copy()

    rules["antecedents"] = rules["antecedents"].apply(
        lambda x: ", ".join(sorted(x))
    )

    rules["consequents"] = rules["consequents"].apply(
        lambda x: ", ".join(sorted(x))
    )

    return rules.sort_values("lift", ascending=False)
