def build_finance_prompt(question: str, persona: str = "student"):
    persona_note = {
        "student": "Give simple, practical guidance for someone with limited income and new to finance.",
        "professional": "Provide concise, actionable advice for a working professional with regular income."
    }.get(persona, "")

    return f"""
You are a **Personal Finance Assistant**.
Persona: {persona}
Tone: {persona_note}

User Question: {question}

Instructions:
- Be clear, concise, and conservative.
- Focus on savings, taxes, and investments.
- Include disclaimers for regulations and tax laws.
- Suggest practical steps and simple checklists.
- Never guarantee returns or make speculative claims.
"""
    

def build_budget_summary_prompt(income: float, expenses: dict, savings_goal: float, persona: str = "student", currency: str = "₹"):
    total_exp = sum(expenses.values())
    surplus = income - total_exp - savings_goal
    persona_note = "Keep it simple and habit-focused." if persona == "student" else "Be direct and optimization-oriented."

    return f"""
You are a **Finance Advisor**.
Persona: {persona}. {persona_note}

User Details:
- Income: {currency}{income}
- Total Expenses: {currency}{total_exp}
- Savings Goal: {currency}{savings_goal}
- Surplus after goal: {currency}{surplus}
- Top 3 spending categories: {', '.join(sorted(expenses, key=expenses.get, reverse=True)[:3])}

Task:
1. Provide a 5-line summary of their current financial situation.
2. Suggest 3–5 recommendations to optimize savings and investments.
3. If surplus < 0, include corrective advice.
4. End with a **one-line next step**.
"""
