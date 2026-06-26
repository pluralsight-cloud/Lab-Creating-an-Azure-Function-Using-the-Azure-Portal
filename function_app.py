import azure.functions as func
import datetime
import json

app = func.FunctionApp(http_auth_level=func.AuthLevel.ANONYMOUS)

# Hardcoded seasonal produce by month
SEASONAL_PRODUCE = {
    1: ["Oranges", "Grapefruit", "Kale"],
    2: ["Oranges", "Broccoli", "Kale"],
    3: ["Asparagus", "Spinach", "Peas"],
    4: ["Asparagus", "Lettuce", "Radishes"],
    5: ["Strawberries", "Lettuce", "Peas"],
    6: ["Strawberries", "Blueberries", "Zucchini"],
    7: ["Blueberries", "Corn", "Tomatoes"],
    8: ["Corn", "Tomatoes", "Peaches"],
    9: ["Apples", "Pumpkins", "Pears"],
    10: ["Apples", "Pumpkins", "Sweet Potatoes"],
    11: ["Sweet Potatoes", "Brussels Sprouts", "Cranberries"],
    12: ["Cranberries", "Oranges", "Brussels Sprouts"]
}


@app.route(route="seasonalproduce")
def seasonal_produce(req: func.HttpRequest) -> func.HttpResponse:
    """
    Example:
    /api/seasonalproduce?date=2025-07-15
    """

    date_string = req.params.get("date")

    if not date_string:
        today = datetime.date.today()
        month = today.month

        return func.HttpResponse(
            json.dumps({
                "message": "No date supplied. Using today's date.",
                "date": str(today),
                "in_season": SEASONAL_PRODUCE[month]
            }),
            mimetype="application/json",
            status_code=200
        )

    try:
        requested_date = datetime.datetime.strptime(
            date_string,
            "%Y-%m-%d"
        ).date()

        month = requested_date.month

        return func.HttpResponse(
            json.dumps({
                "date": str(requested_date),
                "in_season": SEASONAL_PRODUCE[month]
            }),
            mimetype="application/json",
            status_code=200
        )

    except ValueError:
        return func.HttpResponse(
            json.dumps({
                "error": "Invalid date format. Use YYYY-MM-DD."
            }),
            mimetype="application/json",
            status_code=400
        )
