from src.DiamondPricePrediction.pipelines.Prediction_Pipeline import CustomData, PredictPipeline
from flask import Flask, request, render_template

app = Flask(__name__)

@app.route("/measurement")
def measurement_page():
    return render_template("Measurement.html")

@app.route("/", methods=["GET", "POST"])
def predict_datapoint():
    if request.method == "GET":
        return render_template("form.html")
    try:
        data = CustomData(
            carat=float(request.form.get('carat')),
            depth=float(request.form.get('depth')),
            table=float(request.form.get('table')),
            x=float(request.form.get('x')),
            y=float(request.form.get('y')),
            z=float(request.form.get('z')),
            cut=request.form.get('cut'),
            color=request.form.get('color'),
            clarity=request.form.get('clarity')
        )

        final_data = data.get_data_as_dataframe()

        predict_pipeline = PredictPipeline()
        pred = predict_pipeline.predict(final_data)

        result = round(pred[0], 2)

        return render_template(
            "result.html",
            prediction=result,
            color=request.form.get("color")
        )

    except Exception as e:
        return render_template(
            "error.html",
            error_message=str(e)
        )

import os

if __name__ == '__main__':
    # Use environment variables, falling back to 5000/127.0.0.1 if not set
    host = os.getenv('FLASK_HOST', '127.0.0.1')
    port = int(os.getenv('FLASK_PORT', 5000))

    print(f"Server is starting on http://{host}:{port}")
    # use_reloader=False stops the double execution
    app.run(host=host, port=port, debug=True, use_reloader=False)