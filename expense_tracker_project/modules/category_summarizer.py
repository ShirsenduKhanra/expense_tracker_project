def summarize_by_category(expenses):
    summary = {}
    for exp in expenses:
        if exp.category not in summary:
            summary[exp.category] = 0
        summary[exp.category] += exp.amount
    return summary
