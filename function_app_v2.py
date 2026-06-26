import azure.functions as func
import datetime
import json

app = func.FunctionApp(http_auth_level=func.AuthLevel.ANONYMOUS)

# Seasonal produce by location and month
SEASONAL_PRODUCE = {
    "california": {
        1: ["Oranges", "Avocados", "Lettuce"],
        4: ["Strawberries", "Artichokes", "Asparagus"],
        7: ["Tomatoes", "Peaches", "Corn"],
        10: ["Grapes", "Pumpkins", "Pears"]
    },
    "florida": {
        1: ["Oranges", "Grapefruit", "Strawberries"],
        4: ["Blueberries", "Tomatoes", "Cucumbers"],
        7: ["Watermelon", "Mangoes", "Okra"],
        10: ["Avocados", "Sweet Corn", "Peppers"]
    },
    "washington": {
        1: ["Potatoes", "Kale", "Apples"],
        4: ["Asparagus", "Spinach", "Radishes"],
        7: ["Cherries", "Blueberries", "Peas"],
        10: ["Apples", "Pears", "Pumpkins"]
    }
}


@app.route(route="seasonalproduce")
def seasonal_produce(req: func.HttpRequest) -> func.HttpResponse:

    date_string = req.params.get("date")
    location = req.params.get("location", "california").lower()

    if location not in SEASONAL_PRODUCE:
        return func.HttpResponse(
            json.dumps({
                "error": "Unsupported location.",
                "supported_locations": list(SEASONAL_PRODUCE.keys())
            }),
            mimetype="application/json",
            status_code=400
        )

    if not date_string:
        requested_date = datetime.date.today()
    else:
        try:
            requested_date = datetime.datetime.strptime(
                date_string,
                "%Y-%m-%d"
            ).date()
        except ValueError:
            return func.HttpResponse(
                json.dumps({
                    "error": "Invalid date format. Use YYYY-MM-DD."
                }),
                mimetype="application/json",
                status_code=400
            )

    month = requested_date.month

    location_data = SEASONAL_PRODUCE[location]

    # Use nearest seasonal data if exact month not present
    produce = location_data.get(month)

    if not produce:
        quarter_month = ((month - 1) // 3) * 3 + 1
        produce = location_data.get(
            quarter_month,
            ["No produce data available"]
        )

    return func.HttpResponse(
        json.dumps({
            "date": str(requested_date),
            "location": location,
            "in_season": produce
        }),
        mimetype="application/json",
        status_code=200
    )
