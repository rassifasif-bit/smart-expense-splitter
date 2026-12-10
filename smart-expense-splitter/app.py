from flask import Flask, jsonify, render_template, request

app = Flask(__name__)


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/calculate", methods=["POST"])
def calculate():
    data = request.get_json()

    try:
        # --- PART 1: User Inputs (Member 1's Section) ---
        event_name = (
            str(data.get("event_name", "")).strip() or "Group Outing"
        )
        total_bill = max(0.0, float(data.get("total_bill", 0)))
        tax_percent = max(0.0, float(data.get("tax_percent", 0)))
        tip_percent = max(0.0, float(data.get("tip_percent", 0)))
        num_people = int(data.get("num_people", 1))
        budget_limit = max(0.0, float(data.get("budget_limit", 50)))

        # --- PART 2: Calculations (Member 2's Section) ---
        tax_amount = total_bill * (tax_percent / 100)
        tip_amount = total_bill * (tip_percent / 100)
        grand_total = total_bill + tax_amount + tip_amount

        # Avoid division by zero error
        if num_people > 0:
            cost_per_person = grand_total / num_people
        else:
            num_people = 1
            cost_per_person = grand_total

        # --- PART 3: Output & Budget Check (Member 3's Section) ---
        budget_diff = budget_limit - cost_per_person
        if budget_diff >= 0:
            is_within_budget = True
            budget_note = f"Great job! Under budget by ${budget_diff:.2f} per person."
        else:
            is_within_budget = False
            budget_note = f"Over budget by ${abs(budget_diff):.2f} per person!"

        return jsonify({
            "success": True,
            "event_name": event_name.upper(),
            "total_bill": round(total_bill, 2),
            "tax_percent": tax_percent,
            "tax_amount": round(tax_amount, 2),
            "tip_percent": tip_percent,
            "tip_amount": round(tip_amount, 2),
            "grand_total": round(grand_total, 2),
            "num_people": num_people,
            "cost_per_person": round(cost_per_person, 2),
            "is_within_budget": is_within_budget,
            "budget_note": budget_note,
        })

    except (ValueError, TypeError):
        return (
            jsonify(
                {"success": False, "error": "Please enter valid numeric values."}
            ),
            400,
        )


if __name__ == "__main__":
    app.run()
